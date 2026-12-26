import re
import unittest

from tools import build_public as b


class CrossLinksTest(unittest.TestCase):
    def test_slug_follows_github_heading_anchors(self):
        self.assertEqual(b.gh_slug("QTDSA — [[qtdsa]]"), "qtdsa--qtdsa")
        self.assertEqual(b.gh_slug("Yeast study (Saccharomyces cerevisiae) — [[hyperbolic-saccharomyces]]"),
                         "yeast-study-saccharomyces-cerevisiae--hyperbolic-saccharomyces")

    def test_every_definition_anchor_points_to_a_heading(self):
        text = (b.ROOT / "pages/definitions.md").read_text(encoding="utf-8")
        slugs = {b.gh_slug(h) for h in re.findall(r"^### (.*)$", text, re.M)}
        x = b.cross_refs()
        self.assertTrue(x["def"])
        self.assertTrue(set(x["def"].values()) <= slugs)
        self.assertEqual(len(set(x["def"].values())), len(x["def"]))  # one anchor per neuron, no collisions
        every = [b.gh_slug(h) for h in re.findall(r"^#{1,6} (.*)$", text, re.M)]
        self.assertEqual(len(every), len(set(every)))  # GitHub would add -1 to a repeated heading
        for h in re.findall(r"^### (.*)$", text, re.M):
            self.assertFalse(re.search(r"`|\*|\]\(", h), h)  # inline markup would change the anchor

    def test_also_line_targets_exist_and_are_english_reference_pages(self):
        x = b.cross_refs()
        for i, pages in x["ctx"].items():
            for _title, to in pages:
                self.assertTrue((b.ROOT / to).exists(), to)
                self.assertFalse(to.endswith(".ru.md"))
        line = b.also_line("pages/projects/qtdsa.md", "qtdsa")
        self.assertIn("(../definitions.md#qtdsa--qtdsa)", line)
        self.assertEqual(b.also_line("pages/projects/x.md", "no-such-neuron"), "")


class ChronologyCountTest(unittest.TestCase):
    def test_only_the_event_table_contributes_to_the_count(self):
        tables = "| 2025 | Event |\n| 2026-01-03 | Event |\n\n## Date conflicts\n| 2025-01 | Conflict |\n\n"
        for ru, old, updated in (
            (False, "Counts: 100 events", "Counts: 2 events"),
            (True, "Всего событий в таблице: 100.", "Всего событий в таблице: 2."),
        ):
            self.assertEqual(b.update_chronology_count(tables + old, ru), tables + updated)


class RouteTest(unittest.TestCase):
    def test_route_targets_exist(self):
        for _q, _ru, links in b.ROUTE:
            for _en, _lr, to_en, to_ru in links:
                self.assertTrue((b.ROOT / to_en).exists(), to_en)
                self.assertTrue((b.ROOT / to_ru).exists(), to_ru)

    def test_start_route_covers_every_route_page(self):
        start = (b.ROOT / "START.md").read_text(encoding="utf-8")
        for _q, _ru, links in b.ROUTE:
            for _en, _lr, to_en, _to_ru in links:
                self.assertIn(f"({to_en})", start, to_en)

    def test_llms_topic_paths_exist(self):
        text = (b.ROOT / "llms.txt").read_text(encoding="utf-8")
        paths = re.findall(r"\]\((?!https?:)([^)\s#]+)", text)
        self.assertGreater(len(paths), 20)
        for to in set(paths):
            self.assertTrue((b.ROOT / to).exists(), to)

    def test_llms_keeps_the_reader_in_one_revision(self):
        text = b.llms(b.load(), {"json": "1 MB", "jsonld": "1 MB"})  # what the generator writes, not the committed file
        lines = [ln for ln in text.splitlines() if "/main/" in ln]
        self.assertEqual(len(lines), 1, lines)  # /blob/main/ included
        self.assertTrue(lines[0].endswith(b.RAW + "llms.txt"), lines[0])
        self.assertEqual(lines[0].count("/main/"), 1)
        self.assertIn("relative to this file", lines[0])


class CitedOnTest(unittest.TestCase):
    def test_story_pages_cite_at_least_two_facts_of_the_neuron(self):
        b._XREF = None
        story = b.cross_refs()["story"]
        self.assertTrue(story)
        for i, rows in story.items():
            for neg, _title, to in rows:
                text = (b.ROOT / to).read_text(encoding="utf-8")
                refs = {r for r in re.findall(r"\[f:([^\]\s]+)\]", text) if r.split(".", 1)[0] == i}
                self.assertEqual(len(refs), -neg, (i, to))
                self.assertGreaterEqual(len(refs), 2, (i, to))


if __name__ == "__main__":
    unittest.main()
