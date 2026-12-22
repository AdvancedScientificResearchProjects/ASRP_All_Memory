"""check_visibility scans the public vnext sidecars, theses and edge journal (V4/V7)."""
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


def tree(d, support=None, theses=None, journal=None):
    root = Path(d)
    (root / "brain").mkdir()
    (root / "brain/entities.yaml").write_text("[]\n")
    if support:
        (root / "brain/vnext-support").mkdir()
        (root / "brain/vnext-support/e.yaml").write_text(yaml.safe_dump({"format": "f", "entity": "e", "rows": support}))
    if theses:
        (root / "brain/vnext-theses").mkdir()
        (root / "brain/vnext-theses/e.yaml").write_text(yaml.safe_dump({"statement": "e.one", "revision": "r", "theses": theses}))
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

    def test_ids_not_scanned(self):
        self.assertEqual(errs(support=[dict(ROW, revision="AB12CD34EF56" + "GH78IJ90KL12MN34")]), [])


if __name__ == "__main__":
    unittest.main()
