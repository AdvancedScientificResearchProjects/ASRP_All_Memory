from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

import yaml

from tools import agenda_history, project_events


ROOT = Path(__file__).resolve().parents[1]
JOURNAL = "brain/evidence-events.jsonl"
BASE = "71c395660950086d0c5e576f76c91514c7204f15"


def blob(revision, path):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


class ProjectHistoryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / JOURNAL).read_bytes()
        try:
            cls.base = blob(BASE, JOURNAL)
        except subprocess.CalledProcessError:
            shallow = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True, text=True)
            if shallow.stdout.strip() == "true":
                reason = f"commit {BASE[:7]} is not in this shallow checkout: history tests skipped"
                print(reason, file=sys.stderr)
                raise unittest.SkipTest(reason)
            raise
        appended = list(map(json.loads, cls.raw[len(cls.base):].splitlines()))
        cls.rows = [r for r in appended if project_events.is_project_event(r)]
        # Since ADR-0019 the journal also takes hypotheses of the registry and dated events of facts.
        facts = {f["id"] for p in (ROOT / "brain/facts").glob("*.yaml") for f in yaml.safe_load(p.read_text(encoding="utf-8"))["facts"]}
        registry = {f"hypothesis.{key}" for key in yaml.safe_load((ROOT / "brain/hypotheses.yaml").read_text(encoding="utf-8"))}
        for r in appended:
            if not (project_events.is_project_event(r) or r["claim"].startswith("agenda.") or r["claim"] in facts | registry):
                raise ValueError(f"unclassified event {r['id']}")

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

    def test_agenda_locators_match_historical_commits(self):
        prior = {}
        for revision, (day, changed) in agenda_history.REVISIONS.items():
            data = blob(revision, agenda_history.SOURCE).decode()
            cards = json.loads(data)
            self.assertEqual(set(changed), {key for key in cards if cards[key] != prior.get(key)})
            stamp = subprocess.check_output(["git", "show", "-s", "--format=%cs", revision], cwd=ROOT, text=True)
            self.assertEqual(stamp.strip(), day)
            for key, line in changed.items():
                self.assertEqual(data.splitlines()[line - 1], f'  "{key}": {{')
            for key in changed:
                moved = bool(prior) and any(cards[key][lang]["prediction"] != prior[key][lang]["prediction"] for lang in ("en", "ru"))
                self.assertEqual(moved, (revision, key) in agenda_history.PREDICTION_CHANGES)
            prior = cards
        self.assertEqual(prior, json.loads((ROOT / agenda_history.SOURCE).read_text()),
                         "record the changed agenda entries in the journal and pin the source revision")

    def test_sources_support_exact_documentary_dates(self):
        for row in self.rows:
            with self.subTest(event=row["id"]):
                project_events.validate_project(row)
                self.assertLessEqual(date.fromisoformat(row["date"]), date.fromisoformat(row["recorded"]))
                if row["milestone"] == "preregistration-plan":
                    # The external hub commit is outside the memory Git object store.
                    continue
                path, number = row["source"].rsplit(":", 1)
                line = blob(row["revision"], path).decode().splitlines()[int(number) - 1]
                event_date = date.fromisoformat(row["date"])
                expected = (row["date"], f"{event_date.day} {event_date:%b}. {event_date.year}")
                self.assertTrue(any(value in line.replace("Sept.", "Sep.") for value in expected))
                for project in row["projects"]:
                    self.assertIn(b"visibility: public", blob(row["revision"], f"pages/projects/{project}.md").splitlines()[:15])

    def test_forecasting_paper_dates_are_distinct_and_match_source_verbs(self):
        stages = {
            "received": "2024-06-21",
            "accepted": "2024-06-30",
            "published": "2024-07-04",
        }
        rows = [row for row in self.rows if row["milestone"].startswith("forecasting-paper-")]
        self.assertEqual(len(rows), len(stages))
        self.assertEqual({row["milestone"].removeprefix("forecasting-paper-"): row["date"] for row in rows}, stages)
        for row in rows:
            self.assertEqual(row["projects"], ["global-forecasting-system"])
            self.assertEqual(row["source"], "pages/projects/global-forecasting-system.md:37")
            line = blob(row["revision"], row["source"].rsplit(":", 1)[0]).decode().splitlines()[36]
            stage = row["milestone"].removeprefix("forecasting-paper-")
            self.assertIn(f"{stage} {row['date']}", line)

    def test_osf_plan_and_correction_are_separate_documentary_events(self):
        for project, line in (("hyperbolic-fish-caviar", 43), ("hyperbolic-plants", 42)):
            with self.subTest(project=project):
                rows = [row for row in self.rows if project in row["projects"]]
                self.assertEqual(len(rows), 2)
                by_milestone = {row["milestone"]: row for row in rows}
                plan = by_milestone["preregistration-plan"]
                correction = by_milestone["osf-interpretation-corrected"]
                self.assertEqual(plan["date"], "2026-04-22")
                self.assertEqual(plan["source"], f"docs/families/hyperbolic-field.md:{line}")
                self.assertEqual(plan["link"], "https://github.com/AdvancedScientificResearchProjects/"
                                 "ASRP_Research_Hub/blob/2f71a5c708d8b7a1c205d2a1375c4303eda0971a/"
                                 f"docs/families/hyperbolic-field.md#L{line}")
                self.assertEqual(correction["date"], "2026-12-21")
                card = f"pages/projects/{project}.md"
                self.assertEqual(correction["source"], f"{card}:32")
                text = blob(correction["revision"], card).decode().splitlines()[31]
                self.assertIn("is an OSF project on yeast, not a registration", text)
                self.assertIn(project_events.OSF_RECORD, text)
                for row in rows:
                    self.assertEqual(row["event"], "documented")
                    self.assertEqual(row["external"], "caveat")
                with self.assertRaises(ValueError):
                    project_events.validate_project({**plan, "event": "preregistered"})
                with self.assertRaises(ValueError):
                    project_events.validate_project({**plan, "link": correction["link"]})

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
            self.assertEqual(page.read_text().count(f"[OSF JGT3H]({project_events.OSF_RECORD})"), 2)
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
