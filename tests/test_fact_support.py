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
            self.assertEqual(fs.fold({A: {None: seen[0]}, B: {None: seen[1]}}, {}), want, seen)

    def test_theses(self):
        t = {"f#t1": "", "f#t2": ""}
        fold = lambda *edges: fs.fold(dict(zip((A, B), edges)), t)  # noqa: E731
        self.assertEqual(fold({"f#t1": "supports"}, {"f#t2": "supports"}), "supports")
        self.assertEqual(fold({"f#t1": "supports", "f#t2": "not_supported"}), "partial")
        self.assertEqual(fold({"f#t1": "not_supported", "f#t2": "not_supported"}), "not_supported")
        # one thesis nobody judged, or one source nobody read: not checked, never "does not support"
        self.assertEqual(fold({"f#t1": "not_supported"}), "unknown")
        self.assertEqual(fold({"f#t1": "not_supported", "f#t2": "not_supported"}, {None: "unknown"}), "unknown")

    def test_no_verdict(self):
        self.assertEqual(fs.fold({}, {}), "unknown")


class Shown(unittest.TestCase):
    def errors(self, text, name="pages/x.md"):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d, name)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            return fs.check(d)

    def test_status_label_is_refused(self):
        for text in ("- **Status:** proven · x", "- a _(proven)_ b", "- Proven: the record", "- **Proven (Crossref):** x",
                     "| a | proven | b |", "- Доказано: запись", "(статус: доказано)"):
            self.assertEqual(len(self.errors(text)), 1, text)

    def test_ordinary_word_and_quotes_stay(self):
        for text in ("The effect is not proven.", 'Say "preliminary", never "proven".', "stored as `proven`",
                     "не доказано научно"):
            self.assertEqual(self.errors(text), [], text)
        self.assertEqual(self.errors("- Proven: quoted", "views/conflicts.md"), [])


class Export(unittest.TestCase):
    def test_label_and_support_beside_the_stored_status(self):
        facts = json.loads((ROOT / "docs/data/memory.json").read_text(encoding="utf-8"))["facts"]
        folded = fs.load(ROOT)
        for f in facts:
            self.assertEqual(f["status_label"], fs.label(f["status"]), f["id"])
            self.assertEqual(f["source_support"], folded.get(f["id"], "unknown"), f["id"])
        self.assertIn("proven", {f["status"] for f in facts})  # old key kept for consumers


if __name__ == "__main__":
    unittest.main()
