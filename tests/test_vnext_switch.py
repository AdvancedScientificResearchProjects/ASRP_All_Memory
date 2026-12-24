"""Sidecar -> edge journal converter (tools/vnext_switch.py). Isolated temp git repo; the memory files are not opened."""
import datetime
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


def git(root, *a):
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=noreply", *a],
                   check=True, capture_output=True)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        git(self.root, "init", "-q")

    def tearDown(self):
        self.tmp.cleanup()

    def conv(self):
        return sw.convert(self.root, SHA, REC, TODAY)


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
        self.assertEqual(sw.main(["--root", str(self.root), "--switch"]), 2)
        self.assertEqual(sw.main(["--root", str(self.root), "--link-sha", SHA, "--write",
                                  str(self.root / "brain/vnext-edge-events.jsonl")]), 2)


if __name__ == "__main__":
    unittest.main()
