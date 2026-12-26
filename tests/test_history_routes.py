"""Public history routes, including checks that run in a shallow checkout."""
import csv
import json
import re
from pathlib import Path
import unittest

import yaml
from unittest.mock import patch

from tools import agenda_history, evolution, project_events

ROOT = Path(__file__).resolve().parents[1]
VIEWS = ROOT / "views"
EVENTS = ROOT / "brain/evidence-events.jsonl"


class HistoryRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = evolution.journal(EVENTS)
        cls.cards, cls.groups = agenda_history.histories(ROOT, cls.rows)

    def test_each_row_links_to_its_own_draft_history_and_back(self):
        for ru, folder, ext in [(False, VIEWS, ".md"), (True, VIEWS / "ru", ".ru.md")]:
            agenda = (ROOT / "pages" / ("research-agenda" + ext)).read_text()
            prefix = "views/ru" if ru else "views"
            up = "../../../" if ru else "../../"
            for key, entries in self.groups.items():
                with self.subTest(key=key, lang=prefix):
                    draft = f"docs/preregistration/{key}{ext}"
                    line, = [s for s in agenda.splitlines() if f"](../{draft})" in s]
                    path = f"{prefix}/evolution/agenda-{key}.md"
                    self.assertIn(f"](../{path})", line)
                    self.assertIn(f"](../../{path})", (ROOT / draft).read_text())
                    page = (ROOT / path).read_text()
                    self.assertIn(f"]({up}{draft})", page)
                    self.assertIn(f"]({up}pages/research-agenda{ext})", page)
                    self.assertEqual([e["link"] for e in entries], re.findall(r"\]\((https://[^)]+)\)", page))
                    self.assertNotIn("preferred", page)

    def test_draft_rows_identify_the_document_without_the_table_heading(self):
        for folder, first, later in (
            (VIEWS, "First draft in memory", "Revised draft"),
            (VIEWS / "ru", "Первая редакция черновика в памяти", "Новая редакция черновика"),
        ):
            for key, events in self.groups.items():
                page = (folder / "evolution" / f"agenda-{key}.md").read_text()
                rows = re.findall(r"(?m)^\| (\d{4}-\d{2}-\d{2}) \| ([^|]+) \|", page)
                with self.subTest(key=key, folder=folder):
                    self.assertEqual([day for day, _ in rows], [e["date"] for e in events])
                    self.assertEqual(rows[0][1], first)
                    self.assertTrue(all(text.startswith(later + ": ") for _, text in rows[1:]))

    def test_edited_drafts_are_not_positive_results(self):
        for group in self.groups.values():
            state = evolution.replay(group, group[-1]["recorded"], "caveat")
            self.assertEqual(state["kind"], "hypothesis")
            self.assertEqual(state["support"], "unknown")
            self.assertEqual(state["edges"], [])
            self.assertEqual(state["rank"], "normal")
            self.assertNotIn("preregistered", state["events"])
        row = next(iter(self.groups.values()))[0]
        for update in ({"event": "preregistered"}, {"preferred": True}, {"support": "supports"},
                       {"external": "no"}, {"link": "https://example.org"}, {"claim": "agenda."}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                agenda_history.histories(ROOT, [r | update if r is row else r for r in self.rows])
        with self.assertRaisesRegex(ValueError, "missing agenda history"):
            agenda_history.histories(ROOT, [r for r in self.rows if r["claim"] != row["claim"]])

    def test_event_identity_includes_card_and_revision(self):
        x, y = (self.groups[key][0] for key in ("density", "motifs"))
        swapped = {x["id"]: y["id"], y["id"]: x["id"]}
        for ids in (swapped, {x["id"]: x["claim"] + ".000000000000"}):
            rows = [dict(row, id=ids.get(row["id"], row["id"])) for row in self.rows]
            with self.assertRaisesRegex(ValueError, "event ID"):
                agenda_history.histories(ROOT, rows)

    def test_current_draft_must_match_pinned_content_in_shallow_checkout(self):
        formatted = json.dumps(self.cards, sort_keys=True, indent=4)
        with patch.object(Path, "read_text", return_value=formatted):
            self.assertEqual(agenda_history.histories(ROOT, self.rows)[0], self.cards)
        for lang in ("en", "ru"):
            changed = json.loads(formatted)
            changed["field"][lang]["title"] += "?"
            with self.subTest(lang=lang), patch.object(Path, "read_text", return_value=json.dumps(changed)):
                with self.assertRaisesRegex(ValueError, "unrecorded agenda change"):
                    agenda_history.histories(ROOT, self.rows)

    def test_matching_url_and_source_must_still_point_to_the_card(self):
        row = next(iter(self.groups.values()))[0]
        for n in (999999, 20):
            bad = dict(row, source=f"{agenda_history.SOURCE}:{n}",
                       link=row["link"].split("#")[0] + f"#L{n}")
            with self.assertRaisesRegex(ValueError, "invalid agenda source"):
                agenda_history.histories(ROOT, [bad if r is row else r for r in self.rows])
        event = next(r for r in self.rows if r.get("milestone") == "induction-paper-published")
        with self.assertRaisesRegex(ValueError, "milestone"):
            project_events.validate_project(dict(event, milestone="repository-observed"))
        for original in self.rows:
            if original.get("milestone") in project_events.CARD_DATES:
                fake = original["id"].replace(original["milestone"], "repository-observed")
                with self.assertRaisesRegex(ValueError, "pinned card"):
                    project_events.validate_project(dict(original, milestone="repository-observed", id=fake, claim=fake))
        with self.assertRaisesRegex(ValueError, "pinned card"):
            project_events.validate_project(dict(event, source=event["source"].replace(":53", ":69"),
                                                 link=event["link"].replace("#L53", "#L69")))

    def test_every_draft_only_states_a_hypothesis(self):
        """A rewording changes no level: a draft is E0 before and after it. Any other event would lift the rule."""
        levels = evolution.history_levels(self.rows)
        for key, group in self.groups.items():
            expected = "E0"
            self.assertEqual(levels["agenda." + key], expected)
            self.assertLessEqual({e["event"] for e in group}, {"claimed", "revised"})
            for folder, label in ((VIEWS, "Current draft"), (VIEWS / "ru", "Текущий черновик")):
                text = (folder / "evolution" / f"agenda-{key}.md").read_text()
                self.assertIn(f"{label} · {expected} ·", text)
        denied = self.groups["field"][0] | {"external": "no"}
        with self.assertRaisesRegex(ValueError, "restricted research event"):
            evolution.history_levels([denied])

    def test_documentary_levels_are_not_study_outcomes(self):
        for key in (*project_events.PROJECTS, *project_events.REGISTRY_ONLY):
            dated = any(key in e.get("projects", []) for e in self.rows)
            for folder, label, unset in ((VIEWS, "E1 applies only", "· level not set ·"), (VIEWS / "ru", "E1 относится только", "· уровень не указан ·")):
                text = (folder / "evolution" / f"study-{key}.md").read_text()
                self.assertIn(label if dated else unset, text)
                self.assertEqual("E1" in text, dated)

    def test_only_visible_cited_claim_histories_are_linked(self):
        with (ROOT / "docs/preregistration/sources.tsv").open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        visible = {p.stem for p in (VIEWS / "evolution").glob("*.md") if "." in p.stem}
        for folder in (VIEWS, VIEWS / "ru"):
            for key in self.cards:
                text = (folder / "evolution" / f"agenda-{key}.md").read_text()
                matches = {r["fact"] for r in rows if r["card"] == key} & visible
                actual = set(re.findall(r"\[\x60([^\x60]+)\x60\]\([a-z0-9.-]+\.md\)", text))
                self.assertEqual(actual, matches)
        pages = {}
        agenda_history.render(ROOT, self.rows, set(), lambda en, ru: en, "../../",
                              VIEWS / "evolution", pages.__setitem__, evolution.history_levels(self.rows))
        self.assertFalse(any(f"]({key}.md)" in text for text in pages.values() for key in visible))

    def test_study_pages_keep_public_routes_and_real_dates(self):
        for folder in (VIEWS, VIEWS / "ru"):
            index = (folder / "evolution/research-projects.md").read_text()
            for key in (*project_events.PROJECTS, *project_events.REGISTRY_ONLY):
                name = f"study-{key}.md"
                self.assertIn(f"]({name})", index)
                page = folder / "evolution" / name
                text = page.read_text()
                self.assertIn(f"](research-projects.md#{key})", text)
                if key in project_events.REGISTRY_ONLY:
                    self.assertIn(project_events.RESEARCH_HUB + project_events.REGISTRY_ONLY[key], text)
                    self.assertNotIn(f"pages/projects/{key}.md", text)
                else:
                    ext = ".ru.md" if folder.name == "ru" else ".md"
                    card = ROOT / "pages/projects" / (key + ext)
                    self.assertIn(f"](../../{page.relative_to(ROOT)})", card.read_text())
                    self.assertIn(f"pages/projects/{key}{ext})", text)
                dates = sorted(e["date"] for e in self.rows if key in e.get("projects", []))
                self.assertEqual(dates, re.findall(r"(?m)^\| (\d{4}-\d\d-\d\d) \|", text))

    def test_history_of_a_refuted_fact_says_so(self):
        from tools import check_quotations
        facts = {f["id"]: f for p in (ROOT / "brain/facts").glob("*.yaml") for f in yaml.safe_load(p.read_text())["facts"]}
        for folder, ru in (("views/evolution", False), ("views/ru/evolution", True)):
            for page in (ROOT / folder).glob("*.md"):
                if facts.get(page.stem, {}).get("status") == "refuted":
                    self.assertIn(check_quotations.verdict(facts[page.stem], ru), page.read_text(), page.name)

    def test_language_switch_exists_on_first_build(self):
        from tools.build_public import view_head
        with patch.object(Path, "exists", return_value=False):
            for folder in (VIEWS, VIEWS / "ru"):
                for page in (folder / "evolution").glob("*.md"):
                    ru = folder != VIEWS
                    other = (VIEWS if ru else VIEWS / "ru") / "evolution" / page.name
                    header = view_head(str(page.relative_to(ROOT)), ru)
                    href = re.search(r"\]\(([^)]+)\)", header.splitlines()[0])[1]
                    self.assertEqual((page.parent / href).resolve(), other)
                    self.assertEqual(page.read_text().splitlines()[1], header.splitlines()[0])
