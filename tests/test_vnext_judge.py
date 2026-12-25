"""ADR-0014: tools/vnext_judge.py and verdict materialization in vnext_corpus. Isolated temp git repos; class Real reads this repository."""
import argparse
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import vnext_corpus as vc  # noqa: E402
import vnext_events as ve  # noqa: E402
import vnext_judge as vj  # noqa: E402
from test_migrate_vnext import m, sample  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
SID = "catalog.entries"
GIT_ENV = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}  # not the user's git config


def git(root, *a):
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=noreply", *a], check=True, capture_output=True, env=GIT_ENV)


def args(**kw):
    d = dict(entity="catalog", statement=SID, slot="also", position=2, thesis=None, support="supports",
             availability="available", inferred=False, by="fable:judge", note=None)
    d.update(kw)
    return argparse.Namespace(**d)


class Base(unittest.TestCase):
    canonical = "v2"

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        (self.root / "brain/facts").mkdir(parents=True)
        (self.root / "rules").mkdir()
        (self.root / "brain/facts/catalog.yaml").write_bytes(m.dump(sample()))
        self.flag(self.canonical)
        git(self.root, "init", "-q")
        self.commit()

    def flag(self, v):
        (self.root / "rules/vnext-switch.yaml").write_text(f"canonical: {v}\n", encoding="utf-8")

    def commit(self):
        self.assertEqual(vc.write(self.root), [])
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "x")

    def journal(self):
        p = self.root / ve.JOURNAL
        return p.read_bytes() if p.is_file() else b""

    def edge(self, slot, pos):
        doc = yaml.safe_load((self.root / "brain/vnext/catalog.yaml").read_text(encoding="utf-8"))
        ev = doc["statements"][0]["evidence"]
        return ev["source"] if slot == "source" else ev["also"][pos]


class V2Unchanged(Base):
    def test_copy_has_no_verdicts_and_judge_refuses(self):
        before = (self.root / "brain/vnext/catalog.yaml").read_bytes()
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual((self.root / "brain/vnext/catalog.yaml").read_bytes(), before)
        self.assertEqual(self.edge("also", 2)["support"], "unknown")
        with self.assertRaises(vj.Refused) as r:
            vj.judge(self.root, args())
        self.assertIn("sidecars", str(r.exception))

    def test_v2_ignores_a_journal(self):
        (self.root / ve.JOURNAL).write_text("garbage\n", encoding="utf-8")
        before = (self.root / "brain/vnext/catalog.yaml").read_bytes()
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual((self.root / "brain/vnext/catalog.yaml").read_bytes(), before)
        errs, _ = vc.check(self.root)
        self.assertEqual(errs, [])


class Judged(Base):
    canonical = "vnext"

    def append(self, **kw):
        e, data = vj.judge(self.root, args(**kw), today=__import__("datetime").date(2026, 12, 22))
        (self.root / ve.JOURNAL).write_bytes(data)
        return e


class VNext(Judged):
    def test_event_fields(self):
        e = self.append()
        self.assertEqual((e["occurrence"], e["occurrences"], e["claim_sha"] == m.digest("α\nβ"), e["thesis"], e["thesis_sha"]),
                         (2, 2, True, None, None))
        self.assertEqual(e["source_id"], self.edge("also", 2)["source_id"])
        line = int(e["source"].rsplit(":", 1)[1])
        head = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        self.assertTrue(e["link"].endswith(f"/blob/{head}/brain/vnext/catalog.yaml#L{line}"))
        lines = (self.root / "brain/vnext/catalog.yaml").read_text(encoding="utf-8").split("\n")
        self.assertIn("source_id", lines[line - 1])
        self.assertEqual(ve.validate_row(e, __import__("datetime").date(2026, 12, 22)), [])

    def test_write_keeps_the_verdict(self):
        self.append(position=1, support="partial", inferred=True)
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual(self.edge("also", 1)["support"], "partial")
        self.assertIs(self.edge("also", 1)["inferred"], True)
        self.assertEqual(self.edge("also", 0)["support"], "unknown")
        self.assertEqual(vc.write(self.root), [])  # no wipe on a second write, deterministic
        self.assertEqual(self.edge("also", 1)["support"], "partial")
        errs, metrics = vc.check(self.root)
        self.assertEqual((errs, metrics["canonical"], metrics["reverse_mismatch"], metrics["emit_mismatch"], metrics["stale"]),
                         ([], "vnext", 0, 0, 0))

    def test_checksum_and_revision(self):
        before = yaml.safe_load((self.root / "brain/vnext/catalog.yaml").read_text(encoding="utf-8"))
        self.append(position=1, support="partial")
        vc.write(self.root)
        after = m.load((self.root / "brain/vnext/catalog.yaml").read_bytes())
        self.assertNotEqual(before["checksum"], after["checksum"])
        self.assertEqual(before["statements"][0]["revision"], after["statements"][0]["revision"])
        self.assertEqual(after["checksum"], m.digest({k: v for k, v in after.items() if k != "checksum"}))
        self.assertEqual(m.digest(m.downgrade(after)), m.digest(m.load((self.root / "brain/facts/catalog.yaml").read_bytes())))

    def test_stale_copy_without_verdict_is_an_error(self):
        self.append(position=1, support="partial")  # journal changed, copy not regenerated
        errs, _ = vc.check(self.root)
        self.assertTrue(any("stale copy" in e and "materialize" in e for e in errs))
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual(vc.check(self.root)[0], [])

    def test_forged_verdict_in_copy_is_stale(self):
        copy = self.root / "brain/vnext/catalog.yaml"
        graph = m.load(copy.read_bytes())
        graph["statements"][0]["evidence"]["also"][0]["support"] = "supports"
        graph["checksum"] = m.digest({k: v for k, v in graph.items() if k != "checksum"})
        copy.write_bytes(vc.header("brain/facts/catalog.yaml") + m.dump(graph))
        self.assertTrue(any("stale copy" in e for e in vc.check(self.root)[0]))

    def test_forged_fact_field_in_copy_fails_downgrade(self):
        copy = self.root / "brain/vnext/catalog.yaml"
        graph = m.load(copy.read_bytes())
        graph["statements"][0]["assertion"]["claim"] = "forged"
        graph["checksum"] = m.digest({k: v for k, v in graph.items() if k != "checksum"})
        copy.write_bytes(vc.header("brain/facts/catalog.yaml") + m.dump(graph))
        self.assertTrue(any("downgrade(copy) differs" in e for e in vc.check(self.root)[0]))

    def test_claim_change_orphans_the_verdict(self):
        self.append(position=1, support="partial")
        doc = sample()
        doc["facts"][0]["claim"] = "changed"
        (self.root / "brain/facts/catalog.yaml").write_bytes(m.dump(doc))
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual(self.edge("also", 1)["support"], "unknown")

    def test_invalid_journal_blocks_write(self):
        (self.root / ve.JOURNAL).write_text("not json\n", encoding="utf-8")
        errs = vc.write(self.root)
        self.assertTrue(errs and ve.JOURNAL in errs[0])

    def test_thesis_verdict_stays_out_of_the_copy(self):
        (self.root / "brain/vnext-theses").mkdir()
        (self.root / "brain/vnext-theses/catalog.yaml").write_text(yaml.safe_dump({
            "format": "asrp.memory/vnext-theses-1", "entity": "catalog",
            "statements": [{"statement": SID, "revision": "x", "theses": [
                {"id": f"{SID}#t1", "text_en": "one"}, {"id": f"{SID}#t2", "text_en": "two"}]}]}), encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "theses")
        e = self.append(position=1, thesis=f"{SID}#t2", support="partial")
        self.assertEqual((e["thesis"], e["thesis_sha"]), (f"{SID}#t2", m.digest("two")))
        before = (self.root / "brain/vnext/catalog.yaml").read_bytes()
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual((self.root / "brain/vnext/catalog.yaml").read_bytes(), before)

    def test_later_thesis_verdict_keeps_the_whole_edge_verdict_in_the_copy(self):
        (self.root / "brain/vnext-theses").mkdir()
        (self.root / "brain/vnext-theses/catalog.yaml").write_text(yaml.safe_dump({
            "format": "asrp.memory/vnext-theses-1", "entity": "catalog",
            "statements": [{"statement": SID, "revision": "x", "theses": [
                {"id": f"{SID}#t1", "text_en": "one"}, {"id": f"{SID}#t2", "text_en": "two"}]}]}), encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "theses")
        self.append(position=1, support="partial")
        self.append(position=1, thesis=f"{SID}#t1", support="supports")
        self.assertEqual(vc.write(self.root), [])
        self.assertEqual(self.edge("also", 1)["support"], "partial")
        self.assertEqual(vc.check(self.root)[0], [])

    def test_invalid_journal_reports_only_that_error(self):
        self.append(position=1, support="partial")
        vc.write(self.root)
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "v")
        (self.root / ve.JOURNAL).write_text("not json\n", encoding="utf-8")
        errs, metrics = vc.check(self.root)
        self.assertEqual(len([e for e in errs if "stale" in e]), 0)
        self.assertTrue(any(e.startswith(ve.JOURNAL) for e in errs))
        self.assertEqual(metrics["stale"], 0)

    def test_unknown_thesis_refused(self):
        with self.assertRaises(vj.Refused):
            vj.judge(self.root, args(thesis=f"{SID}#t1"))


class Refusals(Judged):
    def refused(self, **kw):
        with self.assertRaises(vj.Refused) as r:
            vj.judge(self.root, args(**kw))
        return str(r.exception)

    def test_unrelated_dirty_file_is_fine_but_journal_and_copy_edits_are_not(self):
        (self.root / "stray.txt").write_text("x", encoding="utf-8")
        self.append(position=1)  # not refused
        vc.write(self.root)
        self.append(position=0, support="partial")  # a batch: journal and copy already changed by this session
        rows, errs = ve.parse(self.journal())
        self.assertEqual((len(rows), errs), (2, []))
        vc.write(self.root)
        self.assertEqual(vc.check(self.root)[0], [])
        copy = self.root / "brain/vnext/catalog.yaml"
        good = copy.read_bytes()
        copy.write_bytes(good.replace(b"catalog.entries", b"catalog.other", 1))
        self.assertIn("beyond verdict fields", self.refused())
        copy.write_bytes(good)
        git(self.root, "add", "brain", "rules")
        git(self.root, "commit", "-q", "-m", "batch")
        jp = self.root / ve.JOURNAL
        jp.write_bytes(self.journal().replace(b"fable:judge", b"fable:other", 1))
        self.assertIn("more than appended", self.refused())

    def test_uncommitted_rank_edit_is_refused(self):
        copy = self.root / "brain/vnext/catalog.yaml"
        graph = m.load(copy.read_bytes())
        graph["statements"][0]["rank"] = "preferred"
        graph["checksum"] = m.digest({k: v for k, v in graph.items() if k != "checksum"})
        copy.write_bytes(vc.header("brain/facts/catalog.yaml") + m.dump(graph))
        self.assertIn("beyond verdict fields", self.refused())

    def test_batch_link_pins_head_lines(self):
        e1 = self.append(position=1)
        vc.write(self.root)
        e2 = self.append(position=2)
        self.assertNotEqual(e1["source"], e2["source"])
        head = subprocess.run(["git", "-C", str(self.root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        self.assertIn(f"/blob/{head}/", e2["link"])
        committed = subprocess.run(["git", "-C", str(self.root), "show", "HEAD:brain/vnext/catalog.yaml"],
                                   capture_output=True, text=True).stdout.split("\n")
        self.assertIn("source_id", committed[int(e2["source"].rsplit(":", 1)[1]) - 1])

    def test_unknown_targets(self):
        self.assertIn("not committed", self.refused(entity="nope"))
        self.assertIn("not in", self.refused(statement="catalog.zzz"))
        self.assertIn("no also edge", self.refused(position=9))
        self.assertIn("slot", self.refused(slot="bogus"))

    def test_value_validation(self):
        self.assertIn("support", self.refused(support="maybe"))
        self.assertIn("availability", self.refused(support="supports", availability="unavailable"))
        self.assertIn("by", self.refused(by="nobody"))
        self.assertIn("note", self.refused(note="x" * 501))

    def test_a_second_verdict_gets_its_own_id(self):
        e1 = self.append(position=1)
        vc.write(self.root)
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "j1")
        e2 = self.append(position=1, support="partial")
        self.assertNotEqual(e1["id"], e2["id"])
        rows, errs = ve.parse(self.journal())
        self.assertEqual((len(rows), errs), (2, []))

    def test_invalid_existing_journal(self):
        (self.root / ve.JOURNAL).write_text("{}\n", encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "j")
        self.assertIn("invalid", self.refused())

    def cli(self, *more):
        return subprocess.run([sys.executable, str(REPO / "tools/vnext_judge.py"), "--root", str(self.root), "--entity", "catalog",
                               "--statement", SID, "--slot", "source", "--position", "0", "--support", "supports",
                               "--availability", "available", "--inferred", "false", "--by", "fable:judge", *more],
                              capture_output=True, text=True)

    def test_cli_writes_the_journal_and_the_copy_but_not_in_a_dry_run(self):
        before, copy = self.journal(), (self.root / "brain/vnext/catalog.yaml").read_bytes()
        self.assertEqual(self.cli("--dry-run").returncode, 0)
        self.assertEqual((self.journal(), (self.root / "brain/vnext/catalog.yaml").read_bytes()), (before, copy))
        r = self.cli()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(len(ve.parse(self.journal())[0]), 1)
        self.assertEqual(self.edge("source", 0)["support"], "supports")

    def test_cli_refuses_in_v2(self):
        self.flag("v2")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "flag")
        r = self.cli()
        self.assertEqual(r.returncode, 2)
        self.assertIn("sidecars", r.stdout)
        self.assertEqual(self.journal(), b"")


class BaseCheck(Base):
    """vnext_events.check_base: the journal at the merge base must be a byte prefix of the working journal."""
    canonical = "vnext"

    def setUp(self):
        super().setUp()
        git(self.root, "branch", "-M", "main")
        git(self.root, "update-ref", "refs/remotes/origin/main", "HEAD")
        (self.root / ve.JOURNAL).write_text(json.dumps({"a": 1}) + "\n", encoding="utf-8")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "base journal")
        git(self.root, "update-ref", "refs/remotes/origin/main", "HEAD")
        git(self.root, "checkout", "-q", "-b", "pr")

    def test_append_passes_without_checkpoint(self):
        jp = self.root / ve.JOURNAL
        jp.write_bytes(jp.read_bytes() + b'{"b": 2}\n')
        git(self.root, "commit", "-qam", "append")
        errs, note = ve.check_base(self.root, env={})
        self.assertEqual(errs, [])
        self.assertIn("git fetch origin", note)

    def test_edit_and_truncate_fail(self):
        jp = self.root / ve.JOURNAL
        jp.write_text('{"a": 2}\n', encoding="utf-8")
        self.assertTrue(ve.check_base(self.root, env={})[0])
        jp.write_bytes(b"")
        self.assertTrue(ve.check_base(self.root, env={})[0])

    def test_main_moving_on_does_not_matter(self):
        git(self.root, "checkout", "-q", "main")
        jp = self.root / ve.JOURNAL
        jp.write_bytes(jp.read_bytes() + b'{"c": 3}\n')
        git(self.root, "commit", "-qam", "other pr")
        git(self.root, "update-ref", "refs/remotes/origin/main", "HEAD")
        git(self.root, "checkout", "-q", "pr")
        self.assertEqual(ve.check_base(self.root, env={})[0], [])

    def test_stale_ref_hint_and_sha_in_the_error(self):
        jp = self.root / ve.JOURNAL
        jp.write_text('{"a": 2}\n', encoding="utf-8")
        errs, note = ve.check_base(self.root, env={})
        self.assertIn("merge base", errs[0])
        self.assertIn("git fetch origin", errs[0])
        self.assertRegex(note, r"merge base [0-9a-f]{8}")

    def fake_remote(self, journal):
        """A bare repo whose `main` holds `journal`; the work repo gets it as origin."""
        remote = Path(self.tmp.name + "-remote")
        self.addCleanup(lambda: __import__("shutil").rmtree(remote, ignore_errors=True))
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True, capture_output=True, env=GIT_ENV)
        w = Path(self.tmp.name + "-w")
        self.addCleanup(lambda: __import__("shutil").rmtree(w, ignore_errors=True))
        subprocess.run(["git", "init", "-q", str(w)], check=True, capture_output=True, env=GIT_ENV)
        (w / ve.JOURNAL).parent.mkdir(parents=True)
        (w / ve.JOURNAL).write_bytes(journal)
        git(w, "add", "-A")
        git(w, "commit", "-q", "-m", "m")
        git(w, "push", "-q", str(remote), "HEAD:refs/heads/main")
        sha = subprocess.run(["git", "-C", str(w), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["git", "-C", str(self.root), "remote", "remove", "origin"], capture_output=True)
        git(self.root, "remote", "add", "origin", str(remote))
        git(self.root, "update-ref", "-d", "refs/remotes/origin/main")  # CI-like: no local ref, shallow
        return sha

    def test_ci_pull_request_fetches_the_base_tip(self):
        jp = self.root / ve.JOURNAL
        self.fake_remote(b'{"a": 1}\n{"L3": 3}\n')  # main has a line this PR branch has never seen
        env = {"GITHUB_ACTIONS": "true", "GITHUB_BASE_REF": "main"}
        jp.write_bytes(b'{"a": 1}\n{"L3": 3}\n{"b": 2}\n')  # merge ref: main's lines plus an append
        errs, note = ve.check_base(self.root, env=env)
        self.assertEqual(errs, [])
        self.assertIn("verified against origin/main", note)
        jp.write_bytes(b'{"a": 1}\n{"L3": 4}\n')  # an edit of a line the local refs knew nothing about
        errs, _ = ve.check_base(self.root, env=env)
        self.assertTrue(errs and "origin/main" in errs[0])

    def test_ci_push_uses_the_before_sha(self):
        sha = self.fake_remote(b'{"a": 1}\n')
        ev = Path(self.tmp.name) / "event.json"
        ev.write_text(json.dumps({"before": sha}), encoding="utf-8")
        env = {"GITHUB_ACTIONS": "true", "GITHUB_EVENT_PATH": str(ev)}
        jp = self.root / ve.JOURNAL
        jp.write_bytes(b'{"a": 1}\n{"b": 2}\n')
        self.assertEqual(ve.check_base(self.root, env=env)[0], [])
        jp.write_bytes(b'{"a": 9}\n')
        self.assertTrue(ve.check_base(self.root, env=env)[0])
        ev.write_text(json.dumps({"before": "0" * 40}), encoding="utf-8")
        errs, note = ve.check_base(self.root, env=env)
        self.assertEqual(errs, [])
        self.assertIn("skipped", note)

    def test_ci_pull_request_uses_the_merge_ref_first_parent_not_the_moving_tip(self):
        sha = self.fake_remote(b'{"a": 1}\n')
        root = self.root
        tree = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD^{tree}"], capture_output=True, text=True).stdout.strip()
        head = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        git(root, "fetch", "-q", "origin", "main")
        merge = subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=noreply", "commit-tree", tree, "-p", sha, "-p", head,
                                "-m", "merge"], capture_output=True, text=True, env=GIT_ENV).stdout.strip()
        git(root, "reset", "-q", "--hard", merge)
        (root / ve.JOURNAL).write_bytes(b'{"a": 1}\n{"b": 2}\n')
        # main moves while the job runs: its tip holds a line the merge ref has not got
        w = Path(self.tmp.name + "-w")
        (w / ve.JOURNAL).write_bytes(b'{"a": 1}\n{"L4": 4}\n')
        git(w, "add", "-A")
        git(w, "commit", "-q", "-m", "moved")
        git(w, "push", "-q", str(Path(self.tmp.name + "-remote")), "HEAD:refs/heads/main")
        errs, note = ve.check_base(root, env={"GITHUB_ACTIONS": "true", "GITHUB_BASE_REF": "main"})
        self.assertEqual(errs, [])
        self.assertIn(sha[:8], note)

    def test_ci_fetch_failure_is_an_error(self):
        subprocess.run(["git", "-C", str(self.root), "remote", "remove", "origin"], capture_output=True)
        git(self.root, "remote", "add", "origin", str(Path(self.tmp.name) / "nowhere"))
        errs, note = ve.check_base(self.root, env={"GITHUB_ACTIONS": "true", "GITHUB_BASE_REF": "main"})
        self.assertEqual(len(errs), 1)
        self.assertIn("could not fetch", errs[0])
        self.assertIn("rerun the job", errs[0])

    def test_ci_without_a_usable_event_is_an_error(self):
        errs, note = ve.check_base(self.root, env={"GITHUB_ACTIONS": "true"})
        self.assertEqual(len(errs), 1)
        self.assertIn("rerun the job", errs[0])

    def test_no_history_skips_with_a_note(self):
        git(self.root, "update-ref", "-d", "refs/remotes/origin/main")
        errs, note = ve.check_base(self.root, env={})
        self.assertEqual(errs, [])
        self.assertIn("skipped", note)


class Real(unittest.TestCase):
    def test_real_tree_is_vnext_with_a_journal_and_no_sidecars(self):
        self.assertEqual(vc.switch(REPO), ("vnext", []))
        self.assertTrue((REPO / ve.JOURNAL).is_file())
        self.assertEqual(list((REPO / "brain/vnext-support").glob("*")), [])


if __name__ == "__main__":
    unittest.main()
