"""Sidecar -> edge journal converter (tools/vnext_switch.py). Isolated temp git repo; the memory files are not opened."""
import contextlib
import datetime
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_events as ve
import vnext_switch as sw
from migrate_vnext import digest

SA, SB, SM = "s-" + "a" * 64, "s-" + "b" * 64, "s-" + "c" * 64
SHA = "d" * 40
TODAY = datetime.date(2026, 12, 22)
REC = "2026-12-22"


def stmt(sid="e.one", claim="One claim.", rev="r1", source=SA, also=()):
    return {"id": sid, "revision": rev, "assertion": {"claim": claim},
            "evidence": {"source": {"source_id": source}, "also": [{"source_id": s} for s in also]}}


def row(statement="e.one", slot="source", pos=0, rev="r1", sid=SA, support="supports", av="available", **kw):
    r = {"statement": statement, "slot": slot, "position": pos, "revision": rev, "source_id": sid, "support": support,
         "availability": av, "inferred": False, "judged_by": "fable:judge", "judged_at": "2026-12-01", "thesis": None}
    r.update(kw)
    return r


def put(root, entity, statements, rows=None):
    (root / "brain/vnext").mkdir(parents=True, exist_ok=True)
    (root / "brain/vnext" / f"{entity}.yaml").write_text(yaml.safe_dump({"statements": statements}), encoding="utf-8")
    if rows is not None:
        (root / "brain/vnext-support").mkdir(parents=True, exist_ok=True)
        (root / "brain/vnext-support" / f"{entity}.yaml").write_text(sw.dump_sidecar(entity, rows), encoding="utf-8")


GIT_ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}  # not the user's git config


def git(root, *a):
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=noreply", *a],
                   check=True, capture_output=True, env=GIT_ENV)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        git(self.root, "init", "-q")

    def tearDown(self):
        self.tmp.cleanup()

    def conv(self):
        return sw.convert(self.root, SHA, REC)


class Mapping(Base):
    def test_repeated_locator_and_source_slot(self):
        put(self.root, "e", [stmt(also=(SB, SA, SB))],
            [row(), row(slot="also", pos=0, sid=SB), row(slot="also", pos=1, sid=SA), row(slot="also", pos=2, sid=SB)])
        c = self.conv()
        self.assertEqual(c["failures"], [])
        ev = {(e["slot"], e["position"]): e for e in c["events"]}
        self.assertEqual((ev["source", 0]["occurrence"], ev["source", 0]["occurrences"]), (1, 1))
        self.assertEqual((ev["also", 0]["occurrence"], ev["also", 0]["occurrences"]), (1, 2))
        self.assertEqual((ev["also", 1]["occurrence"], ev["also", 1]["occurrences"]), (1, 1))
        self.assertEqual((ev["also", 2]["occurrence"], ev["also", 2]["occurrences"]), (2, 2))
        for e in c["events"]:
            self.assertEqual(e["claim_sha"], digest("One claim."))
            self.assertEqual(e["recorded"], REC)
            self.assertEqual(e["date"], "2026-12-01")
            self.assertIsNone(e["thesis"])
            self.assertEqual(e["by"], "fable:judge")
        self.assertEqual(ve.validate(list(enumerate(c["events"], 1)), TODAY), [])
        self.assertEqual(sw.round_trip_errors(self.root, c), [])

    def test_two_masked_edges(self):
        put(self.root, "e", [stmt(source=SM, also=(SM, SM))],
            [row(sid=SM, av="pointer_off", support="unknown", note="closed ASRP materials"),
             row(slot="also", pos=0, sid=SM, av="pointer_off", support="unknown"),
             row(slot="also", pos=1, sid=SM, av="pointer_off", support="unknown")])
        c = self.conv()
        also = [e for e in c["events"] if e["slot"] == "also"]
        self.assertEqual([(e["occurrence"], e["occurrences"]) for e in also], [(1, 2), (2, 2)])
        self.assertEqual(c["events"][0]["note"], "closed ASRP materials")
        state, orphans = ve.replay(c["events"], ve.load_index(self.root))
        self.assertEqual((len(state), orphans), (3, []))

    def test_reordering_keeps_verdict(self):
        put(self.root, "e", [stmt(also=(SB, SA))], [row(slot="also", pos=1, sid=SA)])
        c = self.conv()
        # the copy later inserts another edge in front: the verdict follows the occurrence, not the position
        put(self.root, "e", [stmt(also=(SM, SB, SA))])
        state, orphans = ve.replay(c["events"], ve.load_index(self.root))
        self.assertEqual(orphans, [])
        self.assertEqual(list(state), [("e.one", "also", 2, None)])

    def test_link_and_source_point_at_sidecar_line(self):
        put(self.root, "e", [stmt(also=(SB,))], [row(), row(slot="also", pos=0, sid=SB)])
        c = self.conv()
        lines = [e["source"] for e in c["events"]]
        text = (self.root / "brain/vnext-support/e.yaml").read_text().split("\n")
        for e in c["events"]:
            n = int(e["source"].rsplit(":", 1)[1])
            self.assertTrue(text[n - 1].startswith("- statement:"))
            self.assertTrue(e["link"].endswith(f"/blob/{SHA}/brain/vnext-support/e.yaml#L{n}"))
        self.assertNotEqual(lines[0], lines[1])


def put_theses(root, entity, statement, revision, texts):
    d = root / "brain/vnext-theses"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{entity}.yaml").write_text(yaml.safe_dump({
        "format": "asrp.memory/vnext-theses-1", "entity": entity,
        "statements": [{"statement": statement, "revision": revision,
                        "theses": [{"id": f"{statement}#t{n}", "text_en": t} for n, t in texts]}]}, sort_keys=False),
        encoding="utf-8")


class Theses(Base):
    def commit(self, msg="c"):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", msg)

    def _two(self):
        put(self.root, "e", [stmt(also=(SB,))],
            [row(slot="also", pos=0, sid=SB, thesis="e.one#t1"), row(slot="also", pos=0, sid=SB, thesis="e.one#t2", support="partial"),
             row("e.one", "source", 0, thesis="e.one#t2")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "First."), (2, "Second.")])
        self.commit()

    def test_several_thesis_rows_on_one_edge_are_unique_and_valid(self):
        self._two()
        c = self.conv()
        self.assertEqual((c["failures"], c["thesis_rows"], len(c["events"])), ([], 3, 3))
        self.assertEqual(len({e["id"] for e in c["events"]}), 3)
        by = {(e["slot"], e["thesis"]): e for e in c["events"]}
        self.assertEqual(by["also", "e.one#t1"]["thesis_sha"], digest("First."))
        self.assertEqual(by["also", "e.one#t2"]["thesis_sha"], digest("Second."))
        self.assertEqual(ve.validate(list(enumerate(c["events"], 1)), TODAY), [])
        self.assertEqual(c["rows"], len(c["events"]))
        state, orphans = ve.replay(c["events"], ve.load_index(self.root), ve.load_aliases(self.root))
        self.assertEqual(orphans, [])
        self.assertEqual(len(state), 3)

    def test_round_trip_with_theses_and_format(self):
        self._two()
        c = self.conv()
        self.assertEqual(sw.round_trip_errors(self.root, c), [])
        back = sw.to_sidecars(c["events"])
        self.assertEqual([r["thesis"] for r in back["e"]], ["e.one#t1", "e.one#t2", "e.one#t2"])
        self.assertIn("vnext-support-2", sw.dump_sidecar("e", back["e"]))
        self.assertIn("vnext-support-1", sw.dump_sidecar("e", [row()]))

    def test_id_not_in_theses_file_at_verdict_commit_fails(self):
        put(self.root, "e", [stmt(also=(SA,))], [row(thesis="e.one#t1"), row("e.one", "also", 0, sid=SA, thesis="e.one#t9")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "A."), (2, "B.")])
        self.commit()
        c = self.conv()
        self.assertEqual([f[-1] for f in c["failures"]], ["thesis not in theses file at verdict commit"])
        self.assertEqual(len(c["events"]), 1)

    def test_split_for_another_revision_without_copy_statement_fails(self):
        put(self.root, "e", [stmt(also=(SA,))], [row(rev="r1", thesis="e.one#t1")])
        put_theses(self.root, "e", "e.one", "r-other", [(1, "A."), (2, "B.")])  # no copy statement at r-other
        self.commit()
        self.assertEqual([f[-1] for f in self.conv()["failures"]], ["split made for a different claim text"])

    def test_uncommitted_row_fails(self):
        put(self.root, "e", [stmt()], [])
        put_theses(self.root, "e", "e.one", "r1", [(1, "A."), (2, "B.")])
        self.commit()
        put(self.root, "e", [stmt()], [row(thesis="e.one#t1")])
        self.assertEqual(self.conv()["failures"][0][-1], "row not committed (no blame commit)")

    def test_split_at_older_revision_with_same_claim_is_accepted(self):
        put(self.root, "e", [stmt(rev="r1")], [])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two.")])
        self.commit("split")
        put(self.root, "e", [stmt(rev="r2")], [row(rev="r2", thesis="e.one#t1")])  # same claim, other revision
        self.commit("copy r2")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual((c["thesis_rows"], c["thesis_by_claim_sha"]), (1, 1))
        self.assertEqual(c["events"][0]["thesis_sha"], digest("One."))

    def test_split_at_older_revision_with_changed_claim_fails(self):
        put(self.root, "e", [stmt(rev="r1")], [])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two.")])
        self.commit("split")
        put(self.root, "e", [stmt(claim="Changed claim.", rev="r2")], [row(rev="r2", thesis="e.one#t1")])
        self.commit("copy r2")
        self.assertEqual([f[-1] for f in self.conv()["failures"]], ["split made for a different claim text"])

    def test_text_changed_before_the_verdict_is_accepted(self):
        put(self.root, "e", [stmt(rev="r1")], [])
        put_theses(self.root, "e", "e.one", "r1", [(1, "Old one."), (2, "Two.")])
        self.commit("t1")
        put_theses(self.root, "e", "e.one", "r1", [(1, "Corrected one."), (2, "Two.")])  # the id is reused: forbidden but historical
        self.commit("t2")
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1")])
        self.commit("verdict")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual(c["events"][0]["thesis_sha"], digest("Corrected one."))
        self.assertEqual(c["thesis_text_corrected_before"], 1)

    def test_text_changed_after_the_verdict_fails_until_rejudged(self):
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two.")])
        self.commit("verdict")
        put_theses(self.root, "e", "e.one", "r1", [(1, "One, edited."), (2, "Two.")])
        self.commit("edit")
        c = self.conv()
        self.assertEqual([f[-1] for f in c["failures"]], ["thesis text changed after the verdict (re-judge)"])
        self.assertEqual(c["events"], [])
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1", support="partial")])  # a new verdict commit on the row
        self.commit("rejudge")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual(c["events"][0]["thesis_sha"], digest("One, edited."))

    def test_note_only_edit_does_not_hide_a_text_change(self):
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1", note="first note")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two.")])
        self.commit("verdict")
        put_theses(self.root, "e", "e.one", "r1", [(1, "One, edited."), (2, "Two.")])
        self.commit("edit")
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1", note="a long reworded note " * 10)])  # note-only, multi-line
        self.commit("note")
        self.assertEqual([f[-1] for f in self.conv()["failures"]], ["thesis text changed after the verdict (re-judge)"])

    def test_verdict_lines_exclude_the_note(self):
        text = sw.dump_sidecar("e", [row(note="x " * 100), row("e.two", note="short")])
        lines = text.split("\n")
        for rows in sw.verdict_lines(text):
            self.assertTrue(rows)
            self.assertFalse(any(lines[n - 1].lstrip().startswith("note") or lines[n - 1].startswith("    ") for n in rows))
            self.assertIn("thesis:", " ".join(lines[n - 1] for n in rows))

    def test_branch_and_merge_path_and_same_second_commits(self):
        env = {"GIT_AUTHOR_DATE": "2026-12-20T10:00:00", "GIT_COMMITTER_DATE": "2026-12-20T10:00:00"}
        import os
        old = {k: os.environ.get(k) for k in env}
        os.environ.update(env)
        self.addCleanup(lambda: [os.environ.pop(k) if v is None else os.environ.__setitem__(k, v) for k, v in old.items()])
        put(self.root, "e", [stmt(rev="r1")], [])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two.")])
        self.commit("base")
        git(self.root, "checkout", "-q", "-b", "side")
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1")])
        self.commit("verdict on a branch")
        git(self.root, "checkout", "-q", "-")
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two."), (3, "Three.")])
        self.commit("main side, same second")
        git(self.root, "merge", "-q", "--no-ff", "-m", "merge", "side")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual(c["events"][0]["thesis_sha"], digest("One."))
        # same second as the verdict: a later edit of the verdict fields must still win the tie
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1", support="partial")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One, edited."), (2, "Two."), (3, "Three.")])
        self.commit("rejudge with a new text, same second")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual(c["events"][0]["thesis_sha"], digest("One, edited."))

    def test_thesis_removed_after_the_verdict_fails(self):
        put(self.root, "e", [stmt(rev="r1")], [row(thesis="e.one#t1")])
        put_theses(self.root, "e", "e.one", "r1", [(1, "One."), (2, "Two."), (3, "Three.")])
        self.commit("verdict")
        put_theses(self.root, "e", "e.one", "r1", [(2, "Two."), (3, "Three.")])
        self.commit("drop")
        self.assertEqual([f[-1] for f in self.conv()["failures"]], ["thesis text changed after the verdict (re-judge)"])

    def test_edited_thesis_text_orphans_the_event(self):
        self._two()
        c = self.conv()
        put_theses(self.root, "e", "e.one", "r1", [(1, "First."), (2, "Second, edited.")])
        state, orphans = ve.replay(c["events"], ve.load_index(self.root), ve.load_aliases(self.root))
        self.assertEqual({w for _, w in orphans}, {"thesis text changed"})
        self.assertEqual(len(orphans), 2)

    def test_events_equal_rows_gate_counts_thesis_rows(self):
        self._two()
        sha = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(self.root, "update-ref", "refs/remotes/origin/main", sha)
        out = self.root / "out.jsonl"
        a = ["--root", str(self.root), "--write", str(out), "--recorded", REC, "--link-sha", sha]
        self.assertEqual(sw.main(a), 0)
        self.assertEqual(len(out.read_text().splitlines()), 3)


class History(Base):
    def test_stale_revision_found_in_git_history(self):
        put(self.root, "e", [stmt(claim="Old claim.", rev="r1", also=(SB,))], [])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v1")
        put(self.root, "e", [stmt(claim="New claim.", rev="r2", also=(SM, SB))],
            [row(rev="r1"), row(slot="also", pos=0, sid=SB, rev="r1")])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v2")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual([e["revision"] for e in c["events"]], ["r1", "r1"])
        self.assertEqual({e["claim_sha"] for e in c["events"]}, {digest("Old claim.")})
        self.assertEqual(c["events"][1]["position"], 0)  # the historical position, kept
        self.assertEqual(c["where"]["copy history"], 2)
        state, orphans = ve.replay(c["events"], ve.load_index(self.root))
        self.assertEqual(state, {})
        self.assertEqual({w for _, w in orphans}, {"claim text changed"})
        self.assertEqual(sw.round_trip_errors(self.root, c), [])

    def test_stale_revision_with_unchanged_claim_applies(self):
        put(self.root, "e", [stmt(rev="r1", also=(SB,))], [])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v1")
        put(self.root, "e", [stmt(rev="r2", also=(SB,))], [row(slot="also", pos=0, sid=SB, rev="r1")])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v2")
        c = self.conv()
        state, orphans = ve.replay(c["events"], ve.load_index(self.root))
        self.assertEqual((len(state), orphans), (1, []))

    def test_revision_not_found_is_reported_not_invented(self):
        put(self.root, "e", [stmt(rev="r2"), stmt("e.two", "T.", "r3")], [row(rev="r-missing"), row("e.two", rev="r3")])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        c = self.conv()
        self.assertEqual(len(c["events"]), 1)
        self.assertEqual(len(c["failures"]), 1)
        self.assertIn("not found", c["failures"][0][-1])
        self.assertEqual(sw.round_trip_errors(self.root, c), [])

    def test_no_git_history_is_a_failure(self):
        put(self.root, "e", [stmt(rev="r2")], [row(rev="r1")])
        self.assertEqual(len(self.conv()["failures"]), 1)

    def test_edge_differs_at_that_revision(self):
        put(self.root, "e", [stmt(rev="r1", also=(SB,))], [row(slot="also", pos=0, sid=SA)])
        c = self.conv()
        self.assertEqual((len(c["events"]), len(c["failures"])), (0, 1))


class FactsHistory(Base):
    def test_revision_only_in_facts_history(self):
        from test_migrate_vnext import m as mv, sample
        doc = sample()
        graph = mv.forward(doc)
        st = graph["statements"][0]
        sid = st["evidence"]["source"]["source_id"]
        (self.root / "brain/facts").mkdir(parents=True)
        (self.root / "brain/facts/catalog.yaml").write_bytes(mv.dump(doc))
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "f1")
        doc["facts"][0]["claim"] = "changed"
        (self.root / "brain/facts/catalog.yaml").write_bytes(mv.dump(doc))
        put(self.root, "catalog", [stmt(st["id"], "changed", "r-new", sid)],
            [row(st["id"], rev=st["revision"], sid=sid)])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "f2")
        c = self.conv()
        self.assertEqual(c["failures"], [])
        self.assertEqual(c["where"]["facts history"], 1)
        self.assertEqual(c["events"][0]["claim_sha"], digest("α\nβ"))
        self.assertNotEqual(c["events"][0]["claim_sha"], digest("changed"))


class Gates(Base):
    def _repo(self):
        put(self.root, "e", [stmt()], [row()])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        sha = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(self.root, "update-ref", "refs/remotes/origin/main", sha)
        return sha

    def test_write_needs_explicit_recorded_and_sha(self):
        sha = self._repo()
        out = self.root / "out.jsonl"
        self.assertEqual(sw.main(["--root", str(self.root), "--write", str(out)]), 2)
        self.assertEqual(sw.main(["--root", str(self.root), "--write", str(out), "--recorded", REC]), 2)
        self.assertFalse(out.exists())
        self.assertEqual(sw.main(["--root", str(self.root), "--write", str(out), "--recorded", REC, "--link-sha", sha]), 0)
        self.assertEqual(len(out.read_text().splitlines()), 1)

    def test_write_refused_with_failures(self):
        put(self.root, "e", [stmt()], [row(), row(thesis="e.one#t1")])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        sha = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(self.root, "update-ref", "refs/remotes/origin/main", sha)
        out = self.root / "out.jsonl"
        a = ["--root", str(self.root), "--write", str(out), "--recorded", REC, "--link-sha", sha]
        self.assertEqual(sw.main(a), 1)
        self.assertFalse(out.exists())

    def test_sha_must_match_tree_and_be_on_main(self):
        sha = self._repo()
        self.assertEqual(sw.verify_sha(self.root, sha), [])
        (self.root / "brain/vnext-support/e.yaml").write_text("dirty\n")
        self.assertTrue(any("differs from" in e for e in sw.verify_sha(self.root, sha)))
        git(self.root, "checkout", "-q", "--", ".")
        (self.root / "brain/vnext/e.yaml").write_text("dirty: 1\n")
        self.assertTrue(any("brain/vnext/e.yaml differs" in e for e in sw.verify_sha(self.root, sha)))
        git(self.root, "checkout", "-q", "--", ".")
        (self.root / "brain/vnext-theses").mkdir()
        (self.root / "brain/vnext-theses/e.yaml").write_text("x: 1\n")
        self.assertTrue(any("vnext-theses" in e and "file set" in e for e in sw.verify_sha(self.root, sha)))
        (self.root / "brain/vnext-theses/e.yaml").unlink()
        (self.root / "brain/vnext-theses/readme.txt").write_text("x")  # non-yaml: ignored in the tree and at the SHA
        self.assertEqual(sw.verify_sha(self.root, sha), [])
        (self.root / "brain/vnext-theses/readme.txt").unlink()
        (self.root / "brain/vnext-theses").rmdir()
        git(self.root, "update-ref", "-d", "refs/remotes/origin/main")
        self.assertTrue(any("not an ancestor" in e or "unknown" in e or "ancestor" in e for e in sw.verify_sha(self.root, sha)))
        self.assertTrue(sw.verify_sha(self.root, "0" * 40))


class RoundTrip(Base):
    def test_events_to_sidecar_rows_equal_original(self):
        put(self.root, "e", [stmt(also=(SB, SB)), stmt("e.two", "Two.", "r2", SB)],
            [row(note="n", inferred=None), row(slot="also", pos=1, sid=SB, support="partial"),
             row("e.two", rev="r2", sid=SB, support="not_supported", inferred=True)])
        put(self.root, "f", [stmt("f.one", "F.", "r9", SM)],
            [row("f.one", rev="r9", sid=SM, av="pointer_off", support="unknown")])
        c = self.conv()
        self.assertEqual(sw.round_trip_errors(self.root, c), [])
        back = sw.to_sidecars(c["events"])
        self.assertEqual(set(back), {"e", "f"})
        self.assertEqual(back["e"][0]["note"], "n")
        self.assertIsNone(back["e"][0]["inferred"])
        self.assertTrue(back["e"][2]["inferred"])

    def test_write_refused_inside_brain_and_switch(self):
        self.assertTrue(sw.inside_brain(self.root, self.root / "brain" / "x.jsonl"))
        self.assertFalse(sw.inside_brain(self.root, self.root / "out.jsonl"))
        self.assertEqual(sw.main(["--root", str(self.root), "--link-sha", SHA, "--recorded", REC, "--write",
                                  str(self.root / "brain/other.jsonl")]), 2)


class WriteJournal(Base):
    def _repo(self):
        put(self.root, "e", [stmt()], [row()])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        sha = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(self.root, "update-ref", "refs/remotes/origin/main", sha)
        return sha

    def test_write_and_dry_run_exclude_each_other(self):
        a = ["--root", str(self.root), "--write", "--dry-run", "--recorded", REC, "--link-sha", self._repo()]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(sw.main(a), 2)
        self.assertIn("exclude each other", out.getvalue())
        self.assertFalse((self.root / ve.JOURNAL).exists())

    def test_a_dry_run_of_the_rollback_writes_no_sidecars(self):
        a = ["--root", str(self.root), "--write", "--recorded", REC, "--link-sha", self._repo()]
        out = self.root / "sidecars"
        roll = ["--root", str(self.root), "--to-sidecars", str(self.root / ve.JOURNAL), "--out", str(out)]
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sw.main(a), 0)
            self.assertEqual(sw.main([*roll, "--write", "--dry-run"]), 2)  # refused before any branch runs
            self.assertEqual(sw.main([*roll, "--dry-run"]), 0)
            self.assertFalse(out.exists())
            self.assertEqual(sw.main(roll), 0)
        self.assertEqual([p.name for p in out.iterdir()], ["e.yaml"])

    def test_write_without_path_creates_the_journal_once(self):
        sha = self._repo()
        a = ["--root", str(self.root), "--write", "--recorded", REC, "--link-sha", sha]
        self.assertEqual(sw.main(a), 0)
        j = self.root / ve.JOURNAL
        self.assertEqual(len(j.read_text().splitlines()), 1)
        before = j.read_bytes()
        self.assertEqual(sw.main(a), 2)  # append-only: never rewritten
        self.assertEqual(j.read_bytes(), before)


class ImportSidecar(Base):
    def _repo(self, flag="vnext", late_rows=None):
        put(self.root, "e", [stmt(also=(SB,))], [row()])
        (self.root / "brain/vnext/e.yaml").write_text(yaml.safe_dump({"metadata": {"entity": "e"}, "statements": [stmt(also=(SB,))]}))
        (self.root / "rules").mkdir()
        (self.root / "rules/vnext-switch.yaml").write_text(f"canonical: {flag}\n")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        c = self.conv()
        (self.root / ve.JOURNAL).write_text("".join(json.dumps(e) + "\n" for e in c["events"]))
        git(self.root, "rm", "-rq", "brain/vnext-support")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "switch")
        late = self.root.parent / (self.root.name + "-late")
        late.mkdir(exist_ok=True)
        self.addCleanup(shutil.rmtree, late, True)
        f = late / "e.yaml"
        f.write_text(sw.dump_sidecar("e", late_rows or [row(slot="also", pos=0, sid=SB, support="partial")]), encoding="utf-8")
        (self.root / "brain/vnext-support").mkdir()
        (self.root / "brain/vnext-support/e.yaml").write_bytes(f.read_bytes())
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "late sidecar")
        sha = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(self.root, "rm", "-rq", "brain/vnext-support")
        git(self.root, "commit", "-q", "-m", "drop")
        return f, sha

    def run_import(self, f, sha, rebuilt, *more):
        import vnext_corpus as vc
        orig = vc.write
        vc.write = lambda root: rebuilt.append(root) or []
        try:
            with contextlib.redirect_stdout(io.StringIO()) as out:
                rc = sw.main(["--root", str(self.root), "--import-sidecar", str(f), "--link-sha", sha, "--recorded", REC, *more])
        finally:
            vc.write = orig
        return rc, out.getvalue()

    def test_appends_events_and_rebuilds_copy(self):
        f, sha = self._repo()
        j = self.root / ve.JOURNAL
        before = j.read_bytes()
        rebuilt = []
        rc, out = self.run_import(f, sha, rebuilt)
        self.assertEqual((rc, len(rebuilt)), (0, 1), out)
        after = j.read_bytes()
        self.assertTrue(after.startswith(before))
        new = [json.loads(x) for x in after[len(before):].decode().splitlines()]
        self.assertEqual(len(new), 1)
        e = new[0]
        self.assertEqual((e["slot"], e["position"], e["support"], e["recorded"]), ("also", 0, "partial", REC))
        self.assertEqual(e["source"], "brain/vnext-support/e.yaml:4")
        self.assertTrue(e["link"].endswith(f"/blob/{sha}/brain/vnext-support/e.yaml#L4"))
        rows, errs = ve.parse(after)
        self.assertEqual(errs + ve.validate(rows, TODAY), [])

    def test_same_date_different_row_on_a_judged_edge_is_refused(self):
        f, sha = self._repo(late_rows=[row(support="partial")])   # same edge and date as the imported row, other verdict
        j = self.root / ve.JOURNAL
        before = j.read_bytes()
        rebuilt = []
        rc, out = self.run_import(f, sha, rebuilt)
        self.assertEqual((rc, rebuilt, j.read_bytes()), (1, [], before), out)
        self.assertIn("edge already judged", out)
        self.assertIn("tools/vnext_judge.py", out)

    def _judge(self, **kw):
        """A later verdict appended to the journal (what vnext_judge does) on the first event's edge."""
        j = self.root / ve.JOURNAL
        e = json.loads(j.read_text().splitlines()[0])
        e.update(id=e["id"] + ".judge", date="2026-12-10", recorded=REC, **kw)
        j.write_text(j.read_text() + json.dumps(e) + "\n")

    def test_duplicate_only_import_writes_nothing_and_keeps_a_later_verdict(self):
        f, sha = self._repo(late_rows=[row()])   # the same row the switch already imported
        self._judge(support="partial")
        j = self.root / ve.JOURNAL
        before = j.read_bytes()
        rc, out = self.run_import(f, sha, [])
        self.assertEqual((rc, j.read_bytes()), (0, before), out)
        self.assertIn("duplicate skipped 1", out)
        self.assertIn("new 0", out)
        rows, errs = ve.parse(j.read_bytes())
        state, _ = ve.replay([e for _, e in rows], ve.load_index(self.root), ve.load_aliases(self.root))
        self.assertEqual({v["support"] for v in state.values()}, {"partial"})

    def test_mixed_import_skips_duplicates_and_appends_new(self):
        f, sha = self._repo(late_rows=[row(), row(slot="also", pos=0, sid=SB, support="partial")])
        rc, out = self.run_import(f, sha, [])
        self.assertEqual(rc, 0, out)
        self.assertIn("new 1", out)
        self.assertIn("duplicate skipped 1", out)
        self.assertEqual(len((self.root / ve.JOURNAL).read_text().splitlines()), 2)

    def test_per_thesis_verdicts_then_an_older_whole_edge_import_is_refused(self):
        f, sha = self._repo(late_rows=[row(support="not_supported", judged_at="2026-11-01"), row(slot="also", pos=0, sid=SB, support="partial")])
        self._judge(support="partial", thesis="e.one#t1", thesis_sha="a" * 64)
        j = self.root / ve.JOURNAL
        before = j.read_bytes()
        rebuilt = []
        rc, out = self.run_import(f, sha, rebuilt)
        self.assertEqual((rc, rebuilt, j.read_bytes()), (1, [], before), out)
        self.assertIn("conflict 1", out)
        self.assertIn("new 1", out)
        self.assertIn("edge already judged", out)

    def test_new_edge_import_works(self):
        f, sha = self._repo(late_rows=[row(slot="also", pos=0, sid=SB, support="partial")])
        rc, out = self.run_import(f, sha, [])
        self.assertEqual(rc, 0, out)
        self.assertIn("new 1", out)
        self.assertIn("conflict 0", out)

    def test_refused_on_a_shallow_repository(self):
        f, sha = self._repo()
        orig = sw.shallow
        sw.shallow = lambda root: True
        try:
            j = self.root / ve.JOURNAL
            before = j.read_bytes()
            rc, out = self.run_import(f, sha, [])
            self.assertEqual((rc, j.read_bytes()), (1, before), out)
            self.assertIn("shallow", out)
            with contextlib.redirect_stdout(io.StringIO()) as o2:
                rc2 = sw.main(["--root", str(self.root), "--write", "--recorded", REC, "--link-sha", sha])
            self.assertEqual(rc2, 2)
            self.assertIn("shallow", o2.getvalue())
        finally:
            sw.shallow = orig

    def test_refused_failures_write_nothing(self):
        f, sha = self._repo(late_rows=[row(slot="also", pos=0, sid=SB), row(rev="r-nowhere")])
        j = self.root / ve.JOURNAL
        before = j.read_bytes()
        rebuilt = []
        rc, out = self.run_import(f, sha, rebuilt)
        self.assertEqual((rc, rebuilt, j.read_bytes()), (1, [], before), out)
        self.assertIn("row failed", out)

    def test_refused_when_file_differs_from_the_pinned_commit(self):
        f, sha = self._repo()
        f.write_text(f.read_text() + "# edited\n")
        rebuilt = []
        rc, out = self.run_import(f, sha, rebuilt)
        self.assertEqual((rc, rebuilt), (1, []), out)
        self.assertIn("must equal brain/vnext-support/e.yaml", out)

    def test_refused_before_the_switch(self):
        f, sha = self._repo(flag="v2")
        before = (self.root / ve.JOURNAL).read_bytes()
        rc, out = self.run_import(f, sha, [])
        self.assertEqual((rc, (self.root / ve.JOURNAL).read_bytes()), (1, before), out)
        self.assertIn("canonical: v2", out)

    def test_refused_invalid_sidecar(self):
        f, sha = self._repo(late_rows=[row(slot="also", pos=0, sid=SB, support="bogus")])
        rc, out = self.run_import(f, sha, [])
        self.assertEqual(rc, 1, out)
        self.assertIn("support 'bogus' not in", out)

    def test_dry_run_writes_nothing(self):
        f, sha = self._repo()
        before = (self.root / ve.JOURNAL).read_bytes()
        rc, out = self.run_import(f, sha, rebuilt := [], "--dry-run")
        self.assertEqual((rc, rebuilt, (self.root / ve.JOURNAL).read_bytes()), (0, [], before), out)
        self.assertIn("1 events would be appended", out)


if __name__ == "__main__":
    unittest.main()
