"""Edge verdict journal brain/vnext-edge-events.jsonl (ADR-0014). Isolated temp tree; the memory files are not opened."""
import copy
import datetime
import hashlib
import json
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
         "thesis": None}
    r.update(kw)
    return r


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
        self.assertTrue(errs(ev(pos=-1)))
        self.assertTrue(errs(ev(pos=True)))
        self.assertTrue(errs(ev(occ=0)))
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
        for k in ("event", "slot", "support", "availability", "by", "inferred", "source_id", "claim_sha", "thesis"):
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

    def test_thesis_reserved(self):
        self.assertTrue(errs(ev(thesis="e.one#t1")))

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
        self.assertTrue(ve.verify_prefix(raw + b"x\n", cp))  # appended without a checkpoint
        self.assertTrue(ve.verify_prefix(b"abd\n", cp))      # edited
        self.assertTrue(ve.verify_prefix(b"ab\n", cp))       # truncated
        self.assertTrue(ve.verify_prefix(raw, []))           # no checkpoint for a non-empty file
        raw2 = raw + b"def\n"
        cp2 = cp + [(len(raw2), hashlib.sha256(raw2).hexdigest())]
        self.assertEqual(ve.verify_prefix(raw2, cp2), [])
        self.assertTrue(ve.verify_prefix(b"abX\n" + b"def\n", cp2))

    def test_check_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(ve.check(d, TODAY), [])  # no file
            p = Path(d) / ve.JOURNAL
            p.parent.mkdir(parents=True)
            p.write_bytes(b"")
            self.assertEqual(ve.check(d, TODAY), [])  # empty file
            p.write_bytes((json.dumps(ev()) + "\n").encode())
            self.assertTrue(any("checkpoint" in m for m in ve.check(d, TODAY)))
            old = ve.CHECKPOINTS
            try:
                raw = p.read_bytes()
                ve.CHECKPOINTS = [(len(raw), hashlib.sha256(raw).hexdigest())]
                self.assertEqual(ve.check(d, TODAY), [])
            finally:
                ve.CHECKPOINTS = old


class Replay(unittest.TestCase):
    def run_replay(self, events, doc=DOC, aliases=None, at=None):
        return ve.replay([e for e in events], ve.edge_index([doc]), aliases, at)

    def test_applies(self):
        st, orph = self.run_replay([ev()])
        self.assertEqual(orph, [])
        self.assertEqual(st[("e.one", "source", 0)]["support"], "supports")
        self.assertEqual(st[("e.one", "source", 0)]["event"], "ev1")

    def test_no_events_means_unknown(self):
        self.assertEqual(self.run_replay([]), ({}, []))

    def test_last_by_recorded_then_order(self):
        a = ev("a", recorded="2026-12-02", support="partial")
        b = ev("b", recorded="2026-12-03", support="not_supported")
        c = ev("c", recorded="2026-12-03", support="supports", note="later line")
        st, _ = self.run_replay([a, b, c])
        self.assertEqual(st[("e.one", "source", 0)]["event"], "c")
        self.assertEqual(st[("e.one", "source", 0)]["note"], "later line")
        st, orph = self.run_replay([a, b])
        self.assertEqual((st[("e.one", "source", 0)]["support"], orph), ("not_supported", []))

    def test_occurrence_separates_repeated_locator(self):
        e1 = ev("a", slot="also", pos=0, occ=1, occs=2, sid=SB, support="partial")
        e2 = ev("b", slot="also", pos=1, occ=2, occs=2, sid=SB, support="supports")
        st, orph = self.run_replay([e1, e2])
        self.assertEqual((st[("e.one", "also", 0)]["support"], st[("e.one", "also", 1)]["support"], orph), ("partial", "supports", []))

    def test_reorder_of_also_keeps_verdict(self):
        doc = copy.deepcopy(DOC)
        doc["statements"][0]["evidence"]["also"].insert(0, {"source_id": "s-" + "d" * 64})
        st, orph = self.run_replay([ev("a", slot="also", pos=0, occ=1, occs=2, sid=SB)], doc)
        self.assertEqual((list(st), orph), ([("e.one", "also", 1)], []))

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
        self.assertEqual((list(st), orph), ([("e.m", "also", 1)], []))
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
        self.assertEqual((list(st), orph), ([("e.one", "source", 0)], []))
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
        self.assertEqual(st[("e.one", "source", 0)]["support"], "partial")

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
