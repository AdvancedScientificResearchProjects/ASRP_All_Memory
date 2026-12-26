from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from build_public import fact_dates, front, NAV_B


class FactDates(unittest.TestCase):
    def test_precision_and_context(self):
        fm = {"updated": "2026-12-21", "fact_dates": {"demo.event": "Event"}}
        data = {"F": {"demo.event": {"_e": "demo", "as_of": "2023-05", "checked": "2025-01-01", "external": "ok"}}}
        for suffix, heading in [(".md", "Fact dates"), (".ru.md", "Даты фактов")]:
            s = fact_dates(data, "pages/context/demo" + suffix, fm)
            self.assertIn(heading, s)
            self.assertIn(f"[Event](../../docs/facts/demo{suffix}#demo.event) 2023-05", s)
            self.assertNotIn("2026-12-21", s)
            self.assertNotIn("2025-01-01", s)
            self.assertNotIn("2023-05-", s)
        self.assertEqual(fact_dates(data, "pages/demo.md", {}), "")

    def test_missing_or_undated(self):
        for facts in ({}, {"demo.event": {"_e": "demo"}}):
            with self.assertRaises(ValueError):
                fact_dates({"F": facts}, "demo.md", {"fact_dates": {"demo.event": "Event"}})

    def test_dates_reference_body_citations(self):
        for p in (ROOT / "pages").rglob("*.md"):
            if "people" in p.parts:
                continue
            text = p.read_text(encoding="utf-8")
            for fid in front(text).get("fact_dates", {}):
                self.assertIn("[f:" + fid + "]", text.split(NAV_B)[-1], str(p))
