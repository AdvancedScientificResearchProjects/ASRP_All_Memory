import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "pages"
FACT = re.compile(r"\[f:([^\]\s]+)\]")
NAV = re.compile(r"<!-- build_public:nav.*?<!-- /build_public:nav -->", re.S)
LINK = re.compile(r'\[([^\[\]\n]+)\]\(([^\s)]+)\)|href="([^"]+)"')


class PageLanguagePairs(unittest.TestCase):
    def test_story_and_reference_pairs_keep_fact_ids(self):
        en = {p for p in PAGES.rglob("*.md") if not p.name.endswith(".ru.md")}
        ru = {p.with_name(p.name.removesuffix(".ru.md") + ".md") for p in PAGES.rglob("*.ru.md")}
        self.assertTrue(en)
        self.assertEqual(en, ru)
        memory = json.loads((ROOT / "docs/data/memory.json").read_text(encoding="utf-8"))
        restricted = {fact["id"] for fact in memory["facts"] if fact["external"] == "no"}
        restricted.update(alias for alias, target in memory["fact_aliases"].items() if target in restricted)
        for page in sorted(en):
            with self.subTest(page=page.relative_to(ROOT)):
                other = page.with_suffix(".ru.md")
                en_text = page.read_text(encoding="utf-8")
                ru_text = other.read_text(encoding="utf-8")
                self.assertIn(f"[Русский]({other.name})", en_text)
                self.assertIn(f"[English]({page.name})", ru_text)
                en_ids = set(FACT.findall(NAV.sub("", en_text)))
                ru_ids = set(FACT.findall(NAV.sub("", ru_text)))
                self.assertEqual(en_ids - restricted, ru_ids)

    def test_russian_routes_to_pages_stay_in_russian(self):
        russian = {ROOT / "README.ru.md", ROOT / "publications/README.ru.md"}
        russian.update(PAGES.rglob("*.ru.md"))
        russian.update((ROOT / "docs/facts").glob("*.ru.md"))
        russian.update((ROOT / "views/ru").rglob("*.md"))
        for page in sorted(russian):
            for label, markdown, html in LINK.findall(page.read_text(encoding="utf-8")):
                href = urlsplit(markdown or html)
                if href.scheme or href.netloc or not href.path:
                    continue
                target = (page.parent / href.path).resolve()
                if not target.is_relative_to(PAGES) or target.suffix != ".md":
                    continue
                language_switch = label == "English" and page.resolve() == target.with_suffix(".ru.md")
                with self.subTest(page=page.relative_to(ROOT), target=target.relative_to(ROOT)):
                    self.assertTrue(target.is_file())
                    self.assertTrue(target.name.endswith(".ru.md") or language_switch)
