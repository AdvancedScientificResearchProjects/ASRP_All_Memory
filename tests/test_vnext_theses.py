"""Thesis splits brain/vnext-theses (ADR-0014). Isolated temp tree; the memory files are not opened."""
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import vnext_theses as vt

COPY = {
    "format": "asrp.memory/v-next-1", "metadata": {"entity": "e", "visibility": "public"},
    "sources": {"s-a": "ext/x.md:1"},
    "statements": [
        {"id": "e.one", "revision": "r1", "evidence": {"source": {"source_id": "s-a"}, "also": []}},
        {"id": "e.two", "revision": "r2", "evidence": {"source": {"source_id": "s-a"}, "also": []}},
    ],
}


def stmt(sid="e.one", rev="r1", ids=(1, 2), **kw):
    s = {"statement": sid, "revision": rev, "theses": [{"id": f"{sid}#t{n}", "text_en": f"text {n}"} for n in ids]}
    s.update(kw)
    return s


def good():
    return [stmt(), stmt("e.two", "r2", (1, 3))]


class T(unittest.TestCase):
    def run_st(self, stmts, mutate=None, name="e", entity="e", copy=True, fmt=vt.FORMAT, copy_claim=None):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "brain/vnext").mkdir(parents=True)
            (root / "brain/vnext-theses").mkdir(parents=True)
            if copy:
                cp = yaml.safe_load(yaml.safe_dump(COPY))
                if copy_claim:
                    cp["statements"][0]["assertion"] = {"claim": copy_claim}
                (root / f"brain/vnext/{name}.yaml").write_text(yaml.safe_dump(cp), encoding="utf-8")
            data = {"format": fmt, "entity": entity, "statements": stmts}
            if mutate:
                mutate(data)
            p = root / f"brain/vnext-theses/{name}.yaml"
            p.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
            return vt.check_file(root, p)

    def err(self, stmts, needle, **kw):
        e, _ = self.run_st(stmts, **kw)
        self.assertTrue(any(needle in m for m in e), (needle, e))

    def test_good(self):
        self.assertEqual(self.run_st(good()), ([], []))

    def test_format_entity_copy(self):
        self.err(good(), "format must be", fmt="x")
        self.err(good(), "must equal the file stem", entity="other")
        self.err(good(), "does not exist", copy=False)

    def test_top_keys(self):
        self.err(good(), "top-level keys", mutate=lambda d: d.update(extra=1))
        self.err(good(), "top-level keys", mutate=lambda d: d.pop("statements"))
        e, _ = self.run_st(good(), mutate=lambda d: d.update(statements="x"))
        self.assertTrue(any("statements must be a list" in m for m in e))

    def test_statement_keys(self):
        self.err([stmt(extra=1)], "keys unknown")
        s = stmt(); del s["revision"]
        self.err([s], "missing ['revision']")
        self.err(["x"], "must be a mapping")

    def test_statement_exists_unique(self):
        self.err([stmt("e.nope")], "no such statement")
        self.err([stmt(), stmt()], "duplicate statement")

    def test_revision(self):
        e, w = self.run_st([stmt(rev="old")])
        self.assertEqual(e, [])
        self.assertTrue(any("re-check the split" in m for m in w), w)
        self.err([stmt(rev=5)], "revision must be a string")

    def test_order_warning(self):
        e, w = self.run_st([stmt("e.two", "r2"), stmt()])
        self.assertEqual(e, [])
        self.assertTrue(any("out of copy order" in m for m in w), w)

    def test_at_least_two(self):
        self.err([stmt(ids=(1,))], "single thesis")
        self.err([stmt(ids=())], "non-empty list")
        self.err([stmt(theses="x")], "non-empty list")

    def test_thesis_ids(self):
        self.err([stmt(ids=(0, 1))], "id")
        self.err([stmt(ids=(1, 1))], "duplicate thesis id")
        self.err([stmt(ids=(2, 1))], "ascend")
        self.assertEqual(self.run_st([stmt(ids=(2, 5))]), ([], []))  # gaps allowed
        s = stmt(); s["theses"][0]["id"] = "e.two#t1"
        self.err([s], "must look like")
        s = stmt(); s["theses"][0]["id"] = "e.one#tx"
        self.err([s], "must look like")
        s = stmt(); s["theses"][0]["id"] = 5
        self.err([s], "must look like")

    def test_thesis_keys_and_text(self):
        s = stmt(); s["theses"][0]["extra"] = 1
        self.err([s], "exactly keys")
        s = stmt(); s["theses"][0] = "x"
        self.err([s], "exactly keys")
        for bad in ("", "  ", 5, ["x"], "x" * 1001):
            s = stmt(); s["theses"][0]["text_en"] = bad
            self.err([s], "text_en")
        s = stmt(); s["theses"][0]["text_en"] = "x" * 1000
        self.assertEqual(self.run_st([s]), ([], []))

    def test_wrong_types_no_traceback(self):
        for bad in (["x"], {"a": 1}, 5):
            e, _ = self.run_st([stmt(statement=bad)])
            self.assertTrue(e, bad)

    def test_trailing_newline_id(self):
        s = stmt(); s["theses"][0]["id"] = "e.one#t1\n"
        self.err([s], "must look like")

    def test_text_warnings(self):
        s = stmt(); s["theses"][1]["text_en"] = s["theses"][0]["text_en"]
        e, w = self.run_st([s])
        self.assertEqual(e, [])
        self.assertTrue(any("duplicates" in m for m in w), w)
        s = stmt(); s["theses"][0]["text_en"] = "The  claim\ntext"
        e, w = self.run_st([s], copy_claim="The claim text")
        self.assertTrue(any("equals the whole claim" in m for m in w), w)

    def test_no_directory_ok(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(vt.check(Path(d)), ([], []))


if __name__ == "__main__":
    unittest.main()
