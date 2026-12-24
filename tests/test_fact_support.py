# SPDX-License-Identifier: MIT
"""Status words for readers and the fold of recorded support (tools/fact_support.py)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import fact_support as fs  # noqa: E402

A, B = ("source", 0), ("also", 0)


class Fold(unittest.TestCase):
    def test_whole_edges(self):
        for want, *seen in [("supports", "unknown", "supports"), ("partial", "partial", "not_supported"),
                            ("unknown", "unknown", "not_supported"), ("not_supported", "not_supported", "not_applicable"),
                            ("not_applicable", "not_applicable", "not_applicable"), ("unknown", "unknown", "unknown")]:
            self.assertEqual(fs.fold({A: {None: seen[0]}, B: {None: seen[1]}}, {})[0], want, seen)

    def test_theses(self):
        t = {"f#t1": "", "f#t2": ""}
        fold = lambda *edges: fs.fold(dict(zip((A, B), edges)), t)[0]  # noqa: E731
        self.assertEqual(fold({"f#t1": "supports"}, {"f#t2": "supports"}), "supports")
        self.assertEqual(fold({"f#t1": "supports", "f#t2": "not_supported"}), "partial")
        self.assertEqual(fold({"f#t1": "not_supported", "f#t2": "not_supported"}), "not_supported")
        # one thesis nobody judged, or one source nobody read: not checked, never not_supported
        self.assertEqual(fold({"f#t1": "not_supported"}), "unknown")
        self.assertEqual(fold({"f#t1": "not_supported", "f#t2": "not_supported"}, {None: "unknown"}), "unknown")

        self.assertEqual(fold({"f#t1": "not_supported", "f#t2": "not_supported"}, {"f#t1": "not_supported"}), "unknown")
        self.assertEqual(fold({"f#t1": "supports", "f#t2": "not_applicable"}), "supports")
        self.assertEqual(fold({"f#t1": "not_applicable", "f#t2": "not_applicable"}), "not_applicable")

    def test_partial_says_when_the_rest_was_not_read(self):
        t = {"f#t1": "", "f#t2": ""}
        part = fs.fold({A: {"f#t1": "supports"}}, t)
        self.assertEqual(part, ("partial", False))
        self.assertEqual(fs.words(part), "supports in part, not checked in full")
        self.assertEqual(fs.fold({A: {"f#t1": "supports", "f#t2": "not_supported"}}, t), ("partial", True))
        self.assertEqual(fs.fold({A: {None: "partial"}, B: {None: "unknown"}}, {}), ("partial", False))
        cells = {A: {"f#t1": "supports", "f#t2": "not_supported"}, B: {"f#t1": "partial", "f#t2": "unknown"}}
        self.assertEqual(fs.fold(cells, t), ("partial", False))

    def test_no_verdict(self):
        self.assertEqual(fs.fold({}, {}), fs.NOT_CHECKED)


class Shown(unittest.TestCase):
    def errors(self, text, name="pages/x.md"):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            return fs.check(d)

    def test_status_label_is_refused(self):
        for text in ("- **Status:** proven · x", "- a _(proven)_ b", "- Proven: the record", "- **Proven (Crossref):** x",
                     "| a | proven | b |", "- Доказано: запись", "(статус: доказано)", "status: proven · external: caveat",
                     "| x | Proven (document says so); more |", "| x | open; proven | y |", "**Proven** (Crossref): x",
                     "<text x='1'>proven</text>"):
            self.assertEqual(len(self.errors(text)), 1, text)

    def test_ordinary_word_and_quotes_stay(self):
        for text in ("The effect is not proven.", 'Say "preliminary", never "proven".', "stored as `proven`", "| `proven` | stored value |",
                     "не доказано научно"):
            self.assertEqual(self.errors(text), [], text)
        self.assertEqual(self.errors("- Proven: quoted", "views/conflicts.md"), [])


class Export(unittest.TestCase):
    def test_label_and_support_beside_the_stored_status(self):
        facts = json.loads((ROOT / "docs/data/memory.json").read_text(encoding="utf-8"))["facts"]
        folded = fs.load(ROOT)
        for f in facts:
            self.assertEqual(f["status_label"], fs.label(f["status"]), f["id"])
            self.assertEqual((f["source_support"], f["source_check_complete"]), folded.get(f["id"], fs.NOT_CHECKED), f["id"])
        self.assertIn("proven", {f["status"] for f in facts})  # old key kept for consumers


if __name__ == "__main__":
    unittest.main()
