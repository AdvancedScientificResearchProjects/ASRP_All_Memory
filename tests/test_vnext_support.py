"""Verdict sidecars brain/vnext-support (ADR-0014). Isolated temp tree; the memory files are not opened."""
import datetime
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_support as vs

MASK = "closed ASRP materials"
COPY = {
    "format": "asrp.memory/v-next-1", "metadata": {"entity": "e", "visibility": "public"},
    "sources": {"s-a": "ext/x.md:1", "s-b": "ext/y.md:2", "s-m": MASK},
    "statements": [
        {"id": "e.one", "revision": "r1", "evidence": {"source": {"source_id": "s-a"}, "also": [{"source_id": "s-b"}, {"source_id": "s-m"}]}},
        {"id": "e.two", "revision": "r2", "evidence": {"source": {"source_id": "s-m"}, "also": []}},
    ],
}


def theses_doc(rev="r1"):
    return {"format": "asrp.memory/vnext-theses-1", "entity": "e", "statements": [
        {"statement": "e.one", "revision": rev, "theses": [{"id": "e.one#t1", "text_en": "a"}, {"id": "e.one#t2", "text_en": "b"}]}]}


def row(st="e.one", slot="source", pos=0, sid="s-a", rev="r1", **kw):
    r = {"statement": st, "slot": slot, "position": pos, "revision": rev, "source_id": sid, "support": "supports",
         "availability": "available", "inferred": False, "judged_by": "fable:sonnet-judge",
         "judged_at": "2026-12-01", "thesis": None}
    r.update(kw)
    return r


def good():
    return [row(), row(slot="also", pos=0, sid="s-b"),
            row(slot="also", pos=1, sid="s-m", support="unknown", availability="pointer_off"),
            row(st="e.two", sid="s-m", rev="r2", support="unknown", availability="pointer_off")]


class T(unittest.TestCase):
    def run_rows(self, rows, mutate=None, name="e", entity="e", copy=True, fmt=vs.FORMAT, theses=None):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "brain/vnext").mkdir(parents=True)
            (root / "brain/vnext-support").mkdir(parents=True)
            if copy:
                (root / f"brain/vnext/{name}.yaml").write_text(yaml.safe_dump(COPY), encoding="utf-8")
            data = {"format": fmt, "entity": entity, "rows": rows}
            if theses is not None:
                (root / "brain/vnext-theses").mkdir(parents=True)
                (root / f"brain/vnext-theses/{name}.yaml").write_text(yaml.safe_dump(theses, sort_keys=False), encoding="utf-8")
            if mutate:
                mutate(data)
            p = root / f"brain/vnext-support/{name}.yaml"
            p.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
            return vs.check_file(root, p, datetime.date(2026, 12, 22))

    def err(self, rows, needle, **kw):
        e, _ = self.run_rows(rows, **kw)
        self.assertTrue(any(needle in m for m in e), (needle, e))

    def warn(self, rows, needle, **kw):
        e, w = self.run_rows(rows, **kw)
        self.assertEqual(e, [], e)
        self.assertTrue(any(needle in m for m in w), (needle, w))

    def test_flag_vnext_makes_any_sidecar_an_error_naming_the_import_command(self):
        for flag, want in (("v2", 0), ("vnext", 2)):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                (root / "rules").mkdir()
                (root / "rules/vnext-switch.yaml").write_text(f"canonical: {flag}\n")
                (root / "brain/vnext-support").mkdir(parents=True)
                (root / "brain/vnext-support/late.yaml").write_text("not even yaml: [\n")
                (root / "brain/vnext-support/notes.txt").write_text("x")
                e, w = vs.check(root)
                self.assertEqual(w, [])
                self.assertEqual(sum("--import-sidecar" in m for m in e), want, e)
                if want:
                    self.assertTrue(all("vnext_switch.py --import-sidecar FILE" in m for m in e), e)
                    self.assertTrue(e[0].startswith("brain/vnext-support/late.yaml:"), e)
        with tempfile.TemporaryDirectory() as d:  # flag vnext and an empty or missing directory: clean
            root = Path(d)
            (root / "rules").mkdir()
            (root / "rules/vnext-switch.yaml").write_text("canonical: vnext\n")
            self.assertEqual(vs.check(root), ([], []))
            (root / "brain/vnext-support").mkdir(parents=True)
            self.assertEqual(vs.check(root), ([], []))

    def test_good(self):
        self.assertEqual(self.run_rows(good()), ([], []))

    def test_format_entity_stem_copy(self):
        self.err(good(), "format must be", fmt="x")
        self.assertEqual(self.run_rows(good(), fmt="asrp.memory/vnext-support-2"), ([], []))
        self.err(good(), "must equal the file stem", entity="other")
        self.err(good(), "does not exist", copy=False)

    def test_top_keys(self):
        self.err(good(), "top-level keys", mutate=lambda d: d.update(extra=1))
        self.err(good(), "top-level keys", mutate=lambda d: d.pop("rows"))

    def test_row_keys(self):
        r = good(); r[0]["extra"] = 1
        self.err(r, "keys unknown")
        r = good(); del r[0]["judged_by"]
        self.err(r, "missing ['judged_by']")
        r = good(); r[0]["note"] = "ok"
        self.assertEqual(self.run_rows(r), ([], []))

    def test_edge_key(self):
        self.err([row(st="e.nope")], "no such evidence edge")
        self.err([row(pos=1)], "no such evidence edge")
        self.err([row(slot="bad")], "slot source|also")
        self.err([row(), row()], "duplicate key")

    def test_source_id_error_revision_warning(self):
        self.err([row(sid="s-zzz")], "source_id")
        self.warn([row(rev="old")], "re-judge")

    def test_enums(self):
        self.err([row(support="yes")], "support")
        self.err([row(availability="maybe")], "availability")
        self.err([row(inferred="yes")], "inferred")
        for bad in (1, 0, 1.0, 0.0):
            self.err([row(inferred=bad)], "inferred")
        for ok in (True, False, None):
            self.assertEqual(self.run_rows([row(inferred=ok)]), ([], []), ok)

    def test_judged_by(self):
        for bad in ("fable", "Fable:x", "fable:", ":x", 5):
            self.err([row(judged_by=bad)], "judged_by")

    def test_judged_by_plus(self):
        self.assertEqual(self.run_rows([row(judged_by="astra:gpt-6-luna+gpt-6.2-sol")]), ([], []))
        self.err([row(judged_by="astra+x:y")], "judged_by")
        self.err([row(judged_by="astra:+x")], "judged_by")

    def test_wrong_value_types_give_errors(self):
        for field in ("statement", "support", "availability", "judged_by", "judged_at", "revision", "source_id", "slot"):
            for bad in (["x"], {"a": 1}):
                e, _ = self.run_rows([row(**{field: bad})])
                self.assertTrue(e, (field, bad))
        self.err([row(judged_by="astra:x\n")], "judged_by")

    def test_pointer_off_not_applicable_no_nearby_hint(self):
        e, w = self.run_rows([row(support="not_applicable", availability="pointer_off")])
        self.assertEqual((e, w), ([], []))

    def test_judged_at(self):
        self.err([row(judged_at="2026-13-40")], "judged_at")
        self.err([row(judged_at="2027-01-01")], "future")
        self.err([row(judged_at="12/01/2026")], "judged_at")
        self.err([row(judged_at=5)], "judged_at")

    def test_thesis_null(self):
        self.err([row(thesis="t1")], "thesis")

    def test_thesis_v1_must_be_null(self):
        self.err([row(thesis="e.one#t1")], "must be null in", theses=theses_doc())

    def test_thesis_v2(self):
        v2 = dict(fmt="asrp.memory/vnext-support-2", theses=theses_doc())
        rows = [row(thesis="e.one#t1"), row(thesis="e.one#t2"), row(slot="also", pos=0, sid="s-b", thesis="e.one#t2")]
        self.assertEqual(self.run_rows(rows, **v2), ([], []))
        # uncovered theses are fine
        self.assertEqual(self.run_rows([row(thesis="e.one#t1")], **v2), ([], []))
        self.err([row(thesis="e.one#t3")], "does not exist", **v2)
        self.err([row(thesis="e.two#t1")], "prefix must equal", **v2)
        self.err([row(thesis=5)], "thesis must be null or a string", **v2)
        self.err([row(thesis=["x"])], "thesis must be null or a string", **v2)
        self.err([row(thesis="e.one#t1")], "does not exist", fmt="asrp.memory/vnext-support-2")  # no theses file
        self.err([row(thesis="e.one#t1"), row(thesis="e.one#t1")], "duplicate key", **v2)
        self.assertEqual(self.run_rows([row(), row(slot="also", pos=0, sid="s-b", thesis="e.one#t1")], **v2), ([], []))

    def test_thesis_mixing_edge(self):
        v2 = dict(fmt="asrp.memory/vnext-support-2", theses=theses_doc())
        self.err([row(), row(thesis="e.one#t1")], "not both", **v2)
        self.err([row(thesis="e.one#t1"), row()], "not both", **v2)

    def test_thesis_revision_warning_once(self):
        e, w = self.run_rows([row(thesis="e.one#t1"), row(thesis="e.one#t2")], fmt="asrp.memory/vnext-support-2", theses=theses_doc("old"))
        self.assertEqual(e, [])
        self.assertEqual(sum("theses file revision" in m for m in w), 1, w)

    def test_invalid_theses_file_still_checked_by_ref(self):
        bad = theses_doc(); bad["statements"][0]["theses"][0]["id"] = "e.one#t1\n"
        self.err([row(thesis="e.one#t1")], "does not exist", fmt="asrp.memory/vnext-support-2", theses=bad)

    def test_thesis_revision_warning(self):
        self.warn([row(thesis="e.one#t1")], "theses file revision", fmt="asrp.memory/vnext-support-2", theses=theses_doc("old"))

    def test_note(self):
        self.err([row(note="x" * 501)], "note must be")
        self.err([row(note=5)], "note must be")
        self.assertEqual(self.run_rows([row(note="x" * 500)]), ([], []))

    def test_combinations(self):
        self.assertEqual(self.run_rows([row(support="unknown", availability="unavailable")]), ([], []))
        e, _ = self.run_rows([row(support="not_applicable", availability="pointer_off")])
        self.assertEqual(e, [])
        for av in ("unavailable", "unknown", "pointer_off"):
            for sup in ("supports", "partial", "not_supported"):
                self.err([row(support=sup, availability=av)], "allows only")

    def test_pointer_off_note(self):
        for n in ("pointer off: line 12", "pointer off: line 12-14. extra"):
            self.assertEqual(self.run_rows([row(note=n)]), ([], []))
        for n in ("pointer off", "pointer off: line x", "pointer off: 12"):
            self.err([row(note=n)], "must match")

    def test_pointer_off_file_locator_warns(self):
        e, w = self.run_rows([row(support="unknown", availability="pointer_off")])
        self.assertEqual(e, [])
        self.assertTrue(any("path:line" in m for m in w), w)

    def test_editorial_rule_only_on_rule_theses(self):
        th = theses_doc()
        th["statements"][0]["theses"][0]["text_en"] = "RULE: cite s-a for this."
        v2 = {"fmt": "asrp.memory/vnext-support-2", "theses": th}
        rule = row(thesis="e.one#t1", support="not_applicable", note="editorial rule")
        self.assertEqual(self.run_rows([rule], **v2), ([], []))
        self.warn([row(thesis="e.one#t2", support="not_applicable", note="editorial rule")], "registry record", **v2)
        self.warn([row(support="not_applicable", note="editorial rule")], "registry record")
        self.warn([row(thesis="e.one#t1", support="not_applicable")], "registry record", **v2)

    def test_registry_record(self):
        self.warn([row(support="not_applicable")], "registry record")
        e, w = self.run_rows([row(support="not_applicable", note="registry record, not the text")])
        self.assertEqual((e, w), ([], []))

    def test_masked_availability(self):
        self.warn([row(st="e.two", sid="s-m", rev="r2", support="unknown", availability="unavailable")], "masked source")
        self.warn([row(st="e.two", sid="s-m", rev="r2", support="supports", availability="available")], "masked source")
        for av in ("pointer_off", "unknown"):
            self.assertEqual(self.run_rows([row(st="e.two", sid="s-m", rev="r2", support="unknown", availability=av)]), ([], []))

    def test_order(self):
        r = good(); r[0], r[1] = r[1], r[0]
        self.warn(r, "out of order")
        r = good(); r[0], r[3] = r[3], r[0]
        self.warn(r, "out of order")

    def test_not_a_mapping(self):
        e, _ = self.run_rows(good(), mutate=lambda d: d.update(rows="x"))
        self.assertTrue(any("rows must be a list" in m for m in e))

    def test_no_directory_ok(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vs.check(Path(d)), ([], []))


if __name__ == "__main__":
    unittest.main()
