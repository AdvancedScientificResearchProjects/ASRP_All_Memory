"""check_visibility scans the public vnext sidecars, theses and edge journal (V4/V7)."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_visibility as cv

ROW = {"statement": "e.one", "slot": "source", "position": 0, "revision": "ab" * 32, "source_id": "s-" + "cd" * 32,
       "support": "supports", "availability": "available", "inferred": False, "judged_by": "fable:judge",
       "judged_at": "2026-12-22", "thesis": None, "note": "Checked against the page."}


def tree(d, support=None, theses=None, journal=None, copy=None):
    root = Path(d)
    (root / "brain").mkdir()
    (root / "brain/entities.yaml").write_text("[]\n")
    if support:
        (root / "brain/vnext-support").mkdir()
        (root / "brain/vnext-support/e.yaml").write_text(yaml.safe_dump({"format": "f", "entity": "e", "rows": support}))
    if theses:
        (root / "brain/vnext-theses").mkdir()
        (root / "brain/vnext-theses/e.yaml").write_text(yaml.safe_dump({"statement": "e.one", "revision": "r", "theses": theses}))
    if copy:
        (root / "brain/vnext").mkdir()
        (root / "brain/vnext/e.yaml").write_text(yaml.safe_dump(copy))
    if journal:
        (root / "brain/vnext-edge-events.jsonl").write_text("\n".join(json.dumps(j) for j in journal) + "\n")
    return root


def errs(**kw):
    with tempfile.TemporaryDirectory() as d:
        e, _ = cv.check(tree(d, **kw))
        return e


class T(unittest.TestCase):
    def test_clean_passes(self):
        self.assertEqual(errs(support=[ROW], theses=[{"id": "e.one#t1", "text_en": "The page exists."}],
                             journal=[{"edge": "a->b", "note": "fine"}]), [])

    def test_support_note_email(self):
        e = errs(support=[dict(ROW, note="ask jane.doe" + "@" + "example.com")])
        self.assertTrue(any(x.startswith("V4 brain/vnext-support/e.yaml:row 1:note: email") for x in e), e)

    def test_support_note_closed_path(self):
        e = errs(support=[dict(ROW, note="see sources/legal/contracts/x.pdf")])
        self.assertTrue(any("cites a closed source tree" in x and "vnext-support" in x for x in e), e)

    def test_theses_text_phone(self):
        e = errs(theses=[{"id": "e.one#t1", "text_en": "call +7 701 " + "123 45 67 today"}])
        self.assertTrue(any(x.startswith("V4 brain/vnext-theses/e.yaml:thesis 1:text_en: phone") for x in e), e)

    def test_journal_private_path(self):
        e = errs(journal=[{"edge": "a->b", "note": "from private/brain/x.yaml"}])
        self.assertTrue(any("vnext-edge-events.jsonl:1:note" in x and "closed source tree" in x for x in e), e)

    def test_unparseable_reported(self):
        with tempfile.TemporaryDirectory() as d:
            root = tree(d, support=[ROW])
            (root / "brain/vnext-support/e.yaml").write_text("rows: [\n")
            e, _ = cv.check(root)
            self.assertTrue(any("unparseable sidecar" in x for x in e), e)

    def test_ids_of_the_right_shape_are_not_scanned(self):
        self.assertEqual([v for k, v in cv.shape_walk(ROW) if k in cv.SIDECAR_SHAPES], [])

    def test_ids_of_wrong_shape_scanned(self):
        leak = "jane.doe" + "@" + "example.com"
        for key in ("revision", "source_id", "support", "judged_at", "slot"):
            e = errs(support=[dict(ROW, **{key: leak})])
            self.assertTrue(any("email" in x for x in e), (key, e))
        e = errs(theses=[{"id": [leak], "text_en": "x"}])
        self.assertTrue(any("email" in x for x in e), e)

    def test_key_names_and_numbers_scanned(self):
        leak = "jane.doe" + "@" + "example.com"
        e = errs(journal=[{leak: "x"}])
        self.assertTrue(any("email" in x for x in e), e)
        e = errs(journal=[{"edge": "a->b", "amount": 1}, {"edge": "a->b", "note": 4111}])
        self.assertEqual(e, [])

    def test_stray_files_and_bare_rows(self):
        with tempfile.TemporaryDirectory() as d:
            root = tree(d, support=[ROW])
            (root / "brain/vnext-support/x.yml").write_text("a: 1\n")
            (root / "brain/vnext-support/sub").mkdir()
            (root / "brain/vnext-support/sub/y.yaml").write_text("a: 1\n")
            e, _ = cv.check(root)
            self.assertEqual(sum("depth-1 *.yaml" in x for x in e), 2, e)
        with tempfile.TemporaryDirectory() as d:
            root = tree(d, journal=[{"edge": "a"}])
            with open(root / "brain/vnext-edge-events.jsonl", "a") as fh:
                fh.write('"bare"\n{broken\n')
            (root / "brain/vnext-edge-events-2.jsonl").write_text(json.dumps({"note": "x" * 3}) + "\n")
            e, _ = cv.check(root)
            self.assertTrue(any("not a mapping" in x for x in e), e)
            self.assertTrue(any("unparseable sidecar line" in x for x in e), e)

    def test_copy_scanned_with_value_shapes(self):
        leak = "jane.doe" + "@" + "example.com"
        st = {"id": "e.one", "revision": "ab" * 32, "assertion": {"claim": "Plain claim."},
              "evidence": {"source": {"source_id": "s-" + "cd" * 32, "relation": "cited"}}, "extensions": {}}
        doc = {"format": "asrp.memory/v-next-1", "metadata": {"entity": "e", "visibility": "public"},
               "sources": {"s-" + "cd" * 32: "ext/x/y.yaml:3"}, "statements": [st], "checksum": "ef" * 32}
        self.assertEqual(errs(copy=doc), [])
        bad = dict(st, assertion={"claim": "write " + leak})
        e = errs(copy=dict(doc, statements=[bad]))
        self.assertTrue(any(x.startswith("V4 brain/vnext/e.yaml:statement 1:claim: email") for x in e), e)
        e = errs(copy=dict(doc, statements=[dict(st, evidence={"source": {"source_id": leak}})]))
        self.assertTrue(any("email" in x for x in e), e)
        e = errs(copy=dict(doc, checksum=leak))
        self.assertTrue(any("email" in x for x in e), e)

    def test_copy_amount_gated_by_amount_public(self):
        st = {"id": "e.one", "revision": "ab" * 32, "assertion": {"claim": "Raised " + "$" + "164.1k in total."}, "extensions": {}}
        doc = {"format": "asrp.memory/v-next-1", "metadata": {"entity": "e"}, "sources": {}, "statements": [st]}
        e = errs(copy=doc)
        self.assertTrue(any("claim: amount" in x for x in e), e)
        ok = dict(st, extensions={"amount_public": True})
        self.assertEqual(errs(copy=dict(doc, statements=[ok])), [])

    def test_copy_closed_tree_in_locators_only(self):
        st = {"id": "e.one", "revision": "ab" * 32, "assertion": {"claim": "Moved to a closed module private/ for the course repos."}}
        doc = {"format": "asrp.memory/v-next-1", "metadata": {"entity": "e"}, "sources": {}, "statements": [st]}
        self.assertEqual(errs(copy=doc), [])
        e = errs(copy=dict(doc, sources={"s-" + "cd" * 32: "sources/legal/contracts/x.pdf:1"}))
        self.assertTrue(any("brain/vnext/e.yaml:sources" in x and "cites a closed source tree" in x for x in e), e)

    def test_copy_stray_and_unparseable(self):
        with tempfile.TemporaryDirectory() as d:
            root = tree(d, copy={"format": "f"})
            (root / "brain/vnext/x.yml").write_text("a: 1\n")
            (root / "brain/vnext/e.yaml").write_text("statements: [\n")
            e, _ = cv.check(root)
            self.assertTrue(any("depth-1 *.yaml" in x for x in e), e)
            self.assertTrue(any("unparseable sidecar" in x for x in e), e)

    def test_gate_exit_code_and_check_py(self):
        import check as ck
        leak = "jane.doe" + "@" + "example.com"
        for rows, want in (([dict(ROW, note=leak)], 1), ([ROW], 0)):
            with tempfile.TemporaryDirectory() as d:
                root = tree(d, support=rows)
                old = cv.ROOT
                cv.ROOT = root
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        self.assertEqual(cv.main(["--enforce"]), want)
                finally:
                    cv.ROOT = old
                e, w = ck.visibility_gate(root, deny=set(), key=None)
                self.assertEqual(bool(e), bool(want), e)
                self.assertTrue(all(x.startswith("visibility:") for x in e + w))
                self.assertTrue(any("V7 skipped (private/ module absent)" in x for x in w), w)


if __name__ == "__main__":
    unittest.main()
