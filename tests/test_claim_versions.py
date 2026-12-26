from datetime import date as calendar_date
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import gen_views as views


class ClaimVersions(unittest.TestCase):
    def test_identical_rows_keep_links_to_distinct_records(self):
        a = dict(id="demo.first", _e="demo", status="stated", external="no",
                 as_of="2025-03", claim="Example", say_en="Reported", say_ru="Заявлено", source="example")
        b = dict(a, id="demo.second", as_of="2025-04")
        unique = dict(a, id="demo.third", source="other")
        entities = {"demo": {"id": "demo", "name": "Demo"}}
        with patch.object(views, "PUBLIC", {("demo", x["id"]) for x in (a, b, unique)}):
            for ru, base in [(False, ROOT / "views"), (True, ROOT / "views/ru")]:
                rows = list(views.claim_rows([a, b, unique], entities, base, ru))
                self.assertEqual(len(set(rows)), 3)
                for row, fact in zip(rows[:2], (a, b)):
                    up = "../../" if ru else "../"
                    ext = ".ru.md" if ru else ".md"
                    self.assertIn(f"]({up}docs/facts/demo{ext}#{fact['id']})", row)
                    self.assertIn(fact["as_of"], row)
                    old = views.claim_row(fact, "Demo", ru)
                    self.assertEqual(row.split(" | ", 1)[1], old.split(" | ", 1)[1])
                self.assertEqual(rows[2], views.claim_row(unique, "Demo", ru))

    def test_tied_and_missing_dates_have_visible_identifiers(self):
        for date, other in [(None, None), ("2025-03", "2025-03"),
                            ("2025-03-01", calendar_date(2025, 3, 1))]:
            a = dict(id="demo.a", _e="demo", status="stated", external="no", claim="Test", as_of=date)
            b = dict(a, id="demo.b", as_of=other)
            with patch.object(views, "PUBLIC", {("demo", x["id"]) for x in (a, b)}):
                for ru, base in [(False, ROOT / "views"), (True, ROOT / "views/ru")]:
                    rows = list(views.claim_rows([a, b], {}, base, ru))
                    for row, fact in zip(rows, (a, b)):
                        self.assertIn(fact["id"] + "](", row)
                        self.assertNotIn("None", row)

    def test_no_link_for_entries_without_cards(self):
        a = dict(id="demo.a", _e="demo", status="stated", external="no", claim="Test")
        with patch.object(views, "PUBLIC", set()):
            rows = list(views.claim_rows([a, dict(a, id="demo.b")], {}, ROOT / "views"))
            self.assertNotIn("docs/facts/", "".join(rows))
