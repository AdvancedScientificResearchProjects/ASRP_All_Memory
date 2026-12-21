from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unittest

from tools import project_events


ROOT = Path(__file__).resolve().parents[1]
JOURNAL = "brain/evidence-events.jsonl"
BASE = "71c395660950086d0c5e576f76c91514c7204f15"


def blob(revision, path):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


class ProjectHistoryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / JOURNAL).read_bytes()
        cls.base = blob(BASE, JOURNAL)
        cls.rows = list(map(json.loads, cls.raw[len(cls.base):].splitlines()))

    def test_append_and_checkpoint(self):
        self.assertTrue(self.raw.startswith(self.base))
        self.assertTrue(self.raw.endswith(b"\n"))
        self.assertTrue(self.rows)
        for raw in (self.base, self.raw):
            checkpoint = f'({len(raw)}, "{hashlib.sha256(raw).hexdigest()}")'
            self.assertIn(checkpoint, (ROOT / "tools/evolution.py").read_text())
        all_rows = list(map(json.loads, self.raw.splitlines()))
        ids = [row["id"] for row in all_rows]
        self.assertEqual(len(ids), len(set(ids)))
        recorded = [date.fromisoformat(row["recorded"]) for row in all_rows]
        self.assertEqual(recorded, sorted(recorded))

    def test_sources_support_exact_documentary_dates(self):
        for row in self.rows:
            with self.subTest(event=row["id"]):
                project_events.validate_project(row)
                self.assertLessEqual(date.fromisoformat(row["date"]), date.fromisoformat(row["recorded"]))
                path, number = row["source"].rsplit(":", 1)
                line = blob(row["revision"], path).decode().splitlines()[int(number) - 1]
                event_date = date.fromisoformat(row["date"])
                expected = (row["date"], f"{event_date.day} {event_date:%b}. {event_date.year}")
                self.assertTrue(any(value in line.replace("Sept.", "Sep.") for value in expected))
                for project in row["projects"]:
                    self.assertIn(b"visibility: public", blob(row["revision"], f"pages/projects/{project}.md").splitlines()[:15])

    def test_rejects_unapproved_provenance_and_effect_fields(self):
        row = self.rows[0]
        for changes in ({"link": "https://example.org"}, {"projects": ["unapproved"]},
                        {"event": "peer_reviewed"}, {"support": "supports"}, {"external": "ok"}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                project_events.validate_project({**row, **changes})

    def test_bilingual_pages_and_links(self):
        visible = {claim for claims in project_events.PROJECTS.values() for claim in claims}
        for ru in (False, True):
            out = ROOT / ("views/ru" if ru else "views")
            page = out / "evolution/research-projects.md"
            index = (out / "evolution.md").read_text()
            self.assertIn(f"[{project_events.TITLE[ru]}](evolution/research-projects.md)", index)
            self.assertEqual(page.read_text().split("\n", 7)[7], project_events.render_project_history(
                self.rows, visible, lambda en, translated: translated if ru else en,
                "../../../" if ru else "../../",
            ))
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((page.parent / link).is_file(), link)

    def test_withheld_claim_history_is_not_linked(self):
        rendered = project_events.render_project_history(self.rows, set(), lambda en, ru: en, "../../")
        for claims in project_events.PROJECTS.values():
            for claim in claims:
                self.assertNotIn(claim, rendered)


if __name__ == "__main__":
    unittest.main()
