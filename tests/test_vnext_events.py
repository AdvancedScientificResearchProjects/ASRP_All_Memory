"""Edge verdict journal brain/vnext-edge-events.jsonl (ADR-0014). Isolated temp tree; only RealJournal opens the committed journal."""
import copy
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_events as ve
from migrate_vnext import digest

SA, SB = "s-" + "a" * 64, "s-" + "b" * 64
SHA = "c" * 40
TODAY = datetime.date(2026, 12, 22)
DOC = {"statements": [
    {"id": "e.one", "revision": "r1", "assertion": {"claim": "One claim."},
     "evidence": {"source": {"source_id": SA}, "also": [{"source_id": SB}, {"source_id": SB}]}},
    {"id": "e.two", "revision": "r2", "assertion": {"claim": "Two claim."},
     "evidence": {"source": {"source_id": SB}, "also": []}},
]}


def ev(i="ev1", claim="e.one", slot="source", pos=0, occ=1, occs=1, sid=SA, text="One claim.", **kw):
    r = {"id": i, "claim": claim, "event": "reviewed", "slot": slot, "position": pos, "occurrence": occ, "occurrences": occs,
         "source_id": sid, "revision": "r1", "claim_sha": digest(text), "support": "supports",
         "availability": "available", "inferred": False, "by": "fable:judge", "date": "2026-12-01",
         "recorded": "2026-12-02", "source": "brain/vnext-support/e.yaml:7",
         "link": f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{SHA}/brain/vnext-support/e.yaml#L7",
         "thesis": None, "thesis_sha": None}
    r.update(kw)
    return r


T1, T2 = "One part.", "Another part."


def tev(i="t1", thesis="e.one#t1", text=T1, **kw):
    kw.setdefault("thesis_sha", digest(text))
    return ev(i, thesis=thesis, **kw)


def rows(*events):
    return list(enumerate(events, 1))


def errs(r):
    return ve.validate_row(r, TODAY)


class Row(unittest.TestCase):
    def test_good(self):
        self.assertEqual(errs(ev()), [])
        self.assertEqual(errs(ev(note="registry record, not the text")), [])

    def test_keys(self):
        r = ev()
        r["extra"] = 1
        self.assertTrue(errs(r))
        r = ev()
        del r["by"]
        self.assertTrue(errs(r))
        self.assertTrue(errs([]))

    def test_note_optional_and_limited(self):
        self.assertTrue(errs(ev(note="x" * 501)))
        self.assertTrue(errs(ev(note=3)))
        self.assertTrue(errs(ev(note="pointer off somewhere")))
        self.assertEqual(errs(ev(note="pointer off: line 4-6")), [])

    def test_enums_and_combination(self):
        self.assertTrue(errs(ev(event="corrected")))
        self.assertTrue(errs(ev(support="yes")))
        self.assertTrue(errs(ev(availability="gone")))
        self.assertTrue(errs(ev(availability="pointer_off")))
        self.assertEqual(errs(ev(availability="pointer_off", support="unknown")), [])
        self.assertTrue(errs(ev(inferred="no")))
        for bad in (1, 0, 1.0):
            self.assertTrue(errs(ev(inferred=bad)))
        self.assertEqual(errs(ev(inferred=None)), [])

    def test_edge_key(self):
        self.assertTrue(errs(ev(slot="side")))
        for bad in ({"pos": -1}, {"pos": True}, {"occ": 0}):
            self.assertTrue(errs(ev(slot="also", **bad)), bad)
        self.assertTrue(errs(ev(slot="source", pos=1, occ=1)))
        self.assertTrue(errs(ev(slot="also", pos=0, occ=2, occs=2)))
        self.assertEqual(errs(ev(slot="also", pos=2, occ=2, occs=2)), [])
        self.assertTrue(errs(ev(slot="also", pos=2, occ=2, occs=1)))
        self.assertTrue(errs(ev(occs=0)))
        self.assertTrue(errs(ev(occs=2)))
        self.assertTrue(errs(ev(sid="s-x")))
        self.assertTrue(errs(ev(claim_sha="abc")))

    def test_by_and_dates(self):
        self.assertTrue(errs(ev(by="Fable")))
        self.assertEqual(errs(ev(by="fable:a+b")), [])
        self.assertTrue(errs(ev(date="2026-13-01")))
        self.assertTrue(errs(ev(date="2026-12-23", recorded="2026-12-23")))
        self.assertTrue(errs(ev(date="2026-12-05", recorded="2026-12-02")))
        self.assertTrue(errs(ev(recorded="12/02/2026")))

    def test_source_and_link(self):
        self.assertTrue(errs(ev(source="brain/x.yaml")))
        self.assertTrue(errs(ev(link="https://example.org/blob/%s/brain/vnext-support/e.yaml#L7" % SHA)))
        self.assertTrue(errs(ev(link=ev()["link"].replace(SHA, "main"))))
        self.assertTrue(errs(ev(link=ev()["link"].replace("#L7", "#L8"))))
        self.assertTrue(errs(ev(link=ev()["link"].replace("support/e.yaml", "support/f.yaml"))))

    def test_unhashable_values_do_not_raise(self):
        for k in ("event", "slot", "support", "availability", "by", "inferred", "source_id", "claim_sha", "thesis", "thesis_sha"):
            for bad in ([], {}):
                r = ev()
                r[k] = bad
                self.assertTrue(errs(r), (k, bad))

    def test_paths_limited_to_public_brain_files(self):
        for path in ("brain/vnext-support/e.yaml", "brain/vnext/e.yaml"):
            self.assertEqual(errs(ev(source=path + ":7", link=ev()["link"].replace("brain/vnext-support/e.yaml", path))), [])
        for path in ("private/x.yaml", "brain/facts/e.yaml", "sources/x.md", "brain/vnext-support/../../private/x.yaml"):
            r = ev(source=path + ":7", link=ev()["link"].replace("brain/vnext-support/e.yaml", path))
            self.assertTrue(errs(r), path)

    def test_thesis_fields(self):
        self.assertEqual(errs(tev()), [])
        self.assertTrue(errs(ev(thesis="e.one#t1")))                       # thesis without thesis_sha
        self.assertTrue(errs(ev(thesis_sha=digest("x"))))                  # thesis_sha without thesis
        self.assertTrue(errs(tev(thesis_sha=None)))
        self.assertTrue(errs(tev(thesis_sha="abc")))
        for bad in ("e.one", "e.one#t0", "e.one#t", "e.one#tx", "e.two#t1", "#t1", 5):
            self.assertTrue(errs(tev(thesis=bad)), bad)
        r = tev()
        del r["thesis_sha"]
        self.assertTrue(errs(r))

    def test_id(self):
        self.assertTrue(errs(ev(i="")))
        self.assertTrue(errs(ev(i="a b")))
        self.assertTrue(errs(ev(claim="  ")))
        self.assertTrue(errs(ev(revision="")))


class Journal(unittest.TestCase):
    def test_duplicate_id_and_order(self):
        self.assertEqual(ve.validate(rows(ev("a"), ev("b")), TODAY), [])
        self.assertTrue(any("duplicate id" in m for m in ve.validate(rows(ev("a"), ev("a")), TODAY)))
        self.assertTrue(any("earlier" in m for m in ve.validate(
            rows(ev("a", recorded="2026-12-05", date="2026-12-01"), ev("b", recorded="2026-12-03")), TODAY)))
        self.assertEqual(ve.validate(rows(ev("a", recorded="2026-12-05"), ev("b", recorded="2026-12-05")), TODAY), [])

    def test_parse(self):
        self.assertEqual(ve.parse(b""), ([], []))
        good = (json.dumps(ev()) + "\n").encode()
        r, e = ve.parse(good)
        self.assertEqual((len(r), e), (1, []))
        self.assertTrue(ve.parse(good[:-1])[1])
        self.assertTrue(ve.parse(b"{\n")[1])
        self.assertTrue(ve.parse(good + b"\n")[1])
        self.assertTrue(ve.parse(b"\xff\n")[1])

    def test_checkpoints(self):
        raw = b"abc\n"
        cp = [(len(raw), hashlib.sha256(raw).hexdigest())]
        self.assertEqual(ve.verify_prefix(b"", []), [])
        self.assertEqual(ve.verify_prefix(raw, cp), [])
        self.assertEqual(ve.verify_prefix(raw + b"x\n", cp), [])  # routine appends need no checkpoint (merge-base check)
        self.assertTrue(ve.verify_prefix(b"abd\n", cp))      # edited
        self.assertTrue(ve.verify_prefix(b"ab\n", cp))       # truncated
        self.assertEqual(ve.verify_prefix(raw, []), [])      # no milestone: nothing to compare here
        raw2 = raw + b"def\n"
        cp2 = cp + [(len(raw2), hashlib.sha256(raw2).hexdigest())]
        self.assertEqual(ve.verify_prefix(raw2, cp2), [])
        self.assertTrue(ve.verify_prefix(b"abX\n" + b"def\n", cp2))

    def test_check_file(self):
        keep, ve.CHECKPOINTS = ve.CHECKPOINTS, []  # the real list holds the P8 milestone
        self.addCleanup(setattr, ve, "CHECKPOINTS", keep)
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(ve.check(d, TODAY), [])  # no file
            p = Path(d) / ve.JOURNAL
            p.parent.mkdir(parents=True)
            p.write_bytes(b"")
            self.assertEqual(ve.check(d, TODAY), [])  # empty file
            p.write_bytes((json.dumps(ev()) + "\n").encode())
            self.assertEqual(ve.check(d, TODAY), [])  # no checkpoint needed for a routine batch
            old = ve.CHECKPOINTS
            try:
                raw = p.read_bytes()
                ve.CHECKPOINTS = [(len(raw), hashlib.sha256(raw).hexdigest())]
                self.assertEqual(ve.check(d, TODAY), [])
                p.write_bytes(raw.replace(b"supports", b"partial", 1))  # milestone prefix edited
                self.assertTrue(any("history changed" in m for m in ve.check(d, TODAY)))
            finally:
                ve.CHECKPOINTS = old


    def test_deleted_journal_fails_the_milestones(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(any("history changed" in m for m in ve.check(d, TODAY)))

    def test_repeated_key(self):
        line = json.dumps(ev(support="not_supported"))
        self.assertEqual(ve.parse((line + "\n").encode())[1], [])
        self.assertTrue(ve.parse((line[:-1] + ', "support": "supports"}\n').encode())[1])


class PinnedLines(unittest.TestCase):
    """A new verdict pins a line that exists and names the judged source."""

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = Path(d.name)
        (self.root / "brain/vnext").mkdir(parents=True)
        self.git("init", "-q", "-b", "main")
        (self.root / "brain/vnext/e.yaml").write_text(f"source:\n  source_id: {SA}\n")
        (self.root / ve.JOURNAL).write_text("")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=info@asrp.tech", "commit", "-qm", "x")
        self.head = self.git("rev-parse", "HEAD")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")

    def git(self, *a):
        return subprocess.run(["git", "-C", str(self.root), *a], check=True, capture_output=True, text=True,
                              env={**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}).stdout.strip()

    def base(self, sha, line, env=None):
        link = f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{sha}/brain/vnext/e.yaml#L{line}"
        (self.root / ve.JOURNAL).write_text(json.dumps(ev(source=f"brain/vnext/e.yaml:{line}", link=link)) + "\n")
        return ve.check_base(self.root, env=env or {})

    def test_line(self):
        self.assertEqual(self.base(self.head, 2)[0], [])
        for line in (1, 9):
            self.assertTrue(any("pinned line" in m for m in self.base(self.head, line)[0]), line)

    def test_imported_sidecar_row_is_pinned_by_its_first_line(self):
        p = self.root / "brain/vnext-support/e.yaml"
        p.parent.mkdir()
        p.write_text(f"rows:\n- statement: e.one\n  source_id: {SA}\n- statement: e.one.b\n  source_id: {SA}\n")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=info@asrp.tech", "commit", "-qm", "y")
        sha = self.git("rev-parse", "HEAD")
        for line, good in ((2, True), (3, False), (4, False)):
            link = f"https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/{sha}/brain/vnext-support/e.yaml#L{line}"
            (self.root / ve.JOURNAL).write_text(json.dumps(ev(source=f"brain/vnext-support/e.yaml:{line}", link=link)) + "\n")
            self.assertEqual(ve.check_base(self.root, env={})[0] == [], good, line)

    def test_unknown_commit(self):
        errs_, note = self.base("0" * 40, 2)
        self.assertEqual(errs_, [])
        self.assertIn("1 new events not checked", note)
        event = self.root / "event.json"
        event.write_text(json.dumps({"before": self.head}))
        self.git("remote", "add", "origin", self.root.as_uri())
        env = {"GITHUB_ACTIONS": "true", "GITHUB_EVENT_PATH": str(event)}
        self.assertEqual(self.base(self.head, 2, env)[0], [])
        self.assertTrue(any("origin does not give" in m for m in self.base("0" * 40, 2, env)[0]))


class RealJournal(unittest.TestCase):
    def test_p8_milestone_holds_for_the_committed_journal(self):
        self.assertEqual(len(ve.CHECKPOINTS), 1)
        self.assertEqual(ve.check(ve.ROOT), [])
        raw = (ve.ROOT / ve.JOURNAL).read_bytes()
        n, h = ve.CHECKPOINTS[0]
        self.assertGreaterEqual(len(raw), n)
        self.assertEqual(hashlib.sha256(raw[:n]).hexdigest(), h)  # verdicts appended later follow the milestone


class Replay(unittest.TestCase):
    def run_replay(self, events, doc=DOC, aliases=None, at=None):
        return ve.replay([e for e in events], ve.edge_index([doc]), aliases, at)

    def test_applies(self):
        st, orph = self.run_replay([ev()])
        self.assertEqual(orph, [])
        self.assertEqual(st[("e.one", "source", 0, None)]["support"], "supports")
        self.assertEqual(st[("e.one", "source", 0, None)]["event"], "ev1")

    def test_no_events_means_unknown(self):
        self.assertEqual(self.run_replay([]), ({}, []))

    def test_last_by_recorded_then_order(self):
        a = ev("a", recorded="2026-12-02", support="partial")
        b = ev("b", recorded="2026-12-03", support="not_supported")
        c = ev("c", recorded="2026-12-03", support="supports", note="later line")
        st, _ = self.run_replay([a, b, c])
        self.assertEqual(st[("e.one", "source", 0, None)]["event"], "c")
        self.assertEqual(st[("e.one", "source", 0, None)]["note"], "later line")
        st, orph = self.run_replay([a, b])
        self.assertEqual((st[("e.one", "source", 0, None)]["support"], orph), ("not_supported", []))

    def test_occurrence_separates_repeated_locator(self):
        e1 = ev("a", slot="also", pos=0, occ=1, occs=2, sid=SB, support="partial")
        e2 = ev("b", slot="also", pos=1, occ=2, occs=2, sid=SB, support="supports")
        st, orph = self.run_replay([e1, e2])
        self.assertEqual((st[("e.one", "also", 0, None)]["support"], st[("e.one", "also", 1, None)]["support"], orph), ("partial", "supports", []))

    def test_reorder_of_also_keeps_verdict(self):
        doc = copy.deepcopy(DOC)
        doc["statements"][0]["evidence"]["also"].insert(0, {"source_id": "s-" + "d" * 64})
        st, orph = self.run_replay([ev("a", slot="also", pos=0, occ=1, occs=2, sid=SB)], doc)
        self.assertEqual((list(st), orph), ([("e.one", "also", 1, None)], []))

    def thesis_run(self, events, doc=DOC, theses=None, aliases=None):
        theses = {"e.one": {"e.one#t1": T1, "e.one#t2": T2}} if theses is None else theses
        return ve.replay(events, ve.edge_index([doc], theses), aliases)

    def test_thesis_verdicts_are_separate_states(self):
        st, orph = self.thesis_run([tev("a", support="supports"), tev("b", thesis="e.one#t2", text=T2, support="partial"),
                                    tev("c", support="not_supported", recorded="2026-12-03")])
        self.assertEqual(orph, [])
        self.assertEqual(st[("e.one", "source", 0, "e.one#t1")]["event"], "c")
        self.assertEqual(st[("e.one", "source", 0, "e.one#t2")]["support"], "partial")
        self.assertNotIn(("e.one", "source", 0, None), st)

    def test_thesis_removed_orphans(self):
        st, orph = self.thesis_run([tev(thesis="e.one#t3", text=T1)])
        self.assertEqual((st, [w for _, w in orph]), ({}, ["thesis removed"]))
        st, orph = self.thesis_run([tev()], theses={})
        self.assertEqual((st, [w for _, w in orph]), ({}, ["thesis removed"]))

    def test_thesis_text_change_orphans(self):
        st, orph = self.thesis_run([tev()], theses={"e.one": {"e.one#t1": T1 + " Changed."}})
        self.assertEqual((st, [w for _, w in orph]), ({}, ["thesis text changed"]))

    def test_thesis_follows_fact_alias(self):
        doc = {"statements": [dict(DOC["statements"][0], id="e.new")]}
        st, orph = self.thesis_run([tev()], doc, {"e.new": {"e.new#t1": T1}}, {"e.one": "e.new"})
        self.assertEqual((list(st), orph), ([("e.new", "source", 0, "e.new#t1")], []))

    def test_thesis_event_still_needs_claim_and_edge(self):
        doc = copy.deepcopy(DOC)
        doc["statements"][0]["assertion"]["claim"] = "Changed."
        _, orph = self.thesis_run([tev()], doc)
        self.assertEqual([w for _, w in orph], ["claim text changed"])

    def test_mode_changes_by_latest_event(self):
        whole1 = ev("w1", recorded="2026-12-02", support="partial")
        th = [tev("t1", recorded="2026-12-10"), tev("t2", thesis="e.one#t2", text=T2, recorded="2026-12-10", support="partial")]
        whole2 = ev("w2", recorded="2026-12-20", support="not_supported")
        k0, k1, k2 = ("e.one", "source", 0, None), ("e.one", "source", 0, "e.one#t1"), ("e.one", "source", 0, "e.one#t2")
        self.assertEqual(ve.validate(rows(whole1, *th, whole2), TODAY), [])
        st, orph = self.thesis_run([whole1, *th])                    # whole -> theses
        self.assertEqual((sorted(st, key=str), orph), ([k1, k2], []))
        st, orph = self.thesis_run([*th, ev("w3", recorded="2026-12-11")])   # theses -> whole
        self.assertEqual((list(st), orph), ([k0], []))
        st, orph = self.thesis_run([whole1, *th, whole2])            # whole -> theses -> whole
        self.assertEqual((list(st), st[k0]["event"], orph), ([k0], "w2", []))
        st, orph = self.thesis_run([whole1, whole2, *th, tev("t3", recorded="2026-12-21", support="supports")])
        self.assertEqual((sorted(st, key=str), st[k1]["event"]), ([k1], "t3"))

    def test_mode_is_per_edge(self):
        other = ev("o", slot="also", pos=0, occ=1, occs=2, sid=SB, recorded="2026-12-01")
        st, orph = self.thesis_run([other, tev("t1", recorded="2026-12-10")])
        self.assertEqual((len(st), orph), (2, []))

    def test_claim_change_orphans(self):
        doc = copy.deepcopy(DOC)
        doc["statements"][0]["assertion"]["claim"] = "Changed."
        st, orph = self.run_replay([ev()], doc)
        self.assertEqual((st, [w for _, w in orph]), ({}, ["claim text changed"]))

    def test_locator_change_orphans(self):
        doc = copy.deepcopy(DOC)
        doc["statements"][0]["evidence"]["source"]["source_id"] = "s-" + "e" * 64
        st, orph = self.run_replay([ev()], doc)
        self.assertEqual((st, [w for _, w in orph]), ({}, ["edge locator changed or removed"]))
        st, orph = self.run_replay([ev(slot="also", pos=2, occ=3, occs=3, sid=SB)])
        self.assertEqual([w for _, w in orph], ["occurrence count changed"])
        st, orph = self.run_replay([ev(slot="also", pos=0, occ=1, occs=1, sid="s-" + "f" * 64)])
        self.assertEqual([w for _, w in orph], ["edge locator changed or removed"])

    def test_masked_edges_shared_source_id(self):
        m = "s-" + "8" * 64
        doc = {"statements": [{"id": "e.m", "revision": "r", "assertion": {"claim": "M."},
                               "evidence": {"source": {"source_id": SA}, "also": [{"source_id": m}, {"source_id": m}]}}]}
        e = ev("m2", claim="e.m", slot="also", pos=1, occ=2, occs=2, sid=m, text="M.")
        st, orph = self.run_replay([e], doc)
        self.assertEqual((list(st), orph), ([("e.m", "also", 1, None)], []))
        # an earlier masked edge is removed: the verdict must not slide onto another source
        one = copy.deepcopy(doc)
        one["statements"][0]["evidence"]["also"].pop()
        st, orph = self.run_replay([e], one)
        self.assertEqual((st, [w for _, w in orph]), ({}, ["occurrence count changed"]))
        # a masked edge is added
        three = copy.deepcopy(doc)
        three["statements"][0]["evidence"]["also"].append({"source_id": m})
        st, orph = self.run_replay([e], three)
        self.assertEqual((st, [w for _, w in orph]), ({}, ["occurrence count changed"]))

    def test_other_fields_do_not_reset(self):
        doc = copy.deepcopy(DOC)
        s = doc["statements"][0]
        s["revision"] = "r9"
        s["qualifiers"] = {"checked": "2026-12-20"}
        s["assertion"].update(external="ok", status="documented", say_en="x")
        st, orph = self.run_replay([ev()], doc)
        self.assertEqual((len(st), orph), (1, []))

    def test_missing_statement_and_alias(self):
        st, orph = self.run_replay([ev(claim="e.old", text="One claim.")])
        self.assertEqual([w for _, w in orph], ["statement is gone"])
        st, orph = self.run_replay([ev(claim="e.old", text="One claim.")], aliases={"e.old": "e.one"})
        self.assertEqual((list(st), orph), ([("e.one", "source", 0, None)], []))
        st, orph = self.run_replay([ev(claim="e.a")], aliases={"e.a": "e.b", "e.b": "e.a"})  # alias loop terminates
        self.assertEqual(len(orph), 1)

    def test_orphan_kept_alongside_state(self):
        gone = ev("g", claim="e.none")
        st, orph = self.run_replay([ev("a"), gone])
        self.assertEqual((len(st), [e["id"] for e, _ in orph]), (1, ["g"]))

    def test_at_cutoff(self):
        a = ev("a", recorded="2026-12-02", support="partial")
        b = ev("b", recorded="2026-12-09", support="supports")
        st, _ = self.run_replay([a, b], at="2026-12-05")
        self.assertEqual(st[("e.one", "source", 0, None)]["support"], "partial")

    def test_replay_does_not_mutate_input(self):
        events = [ev()]
        before = copy.deepcopy(events)
        self.run_replay(events)
        self.assertEqual(events, before)


class Aliases(unittest.TestCase):
    def test_only_fact_kind(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ve.ALIASES
            p.parent.mkdir(parents=True)
            p.write_text("- id: e.old\n  folded_into: e.one\n  kind: fact\n- id: n.old\n  folded_into: n.new\n  kind: channel\n")
            self.assertEqual(ve.load_aliases(d), {"e.old": "e.one"})
            self.assertEqual(ve.load_aliases(Path(d) / "none"), {})


if __name__ == "__main__":
    unittest.main()
