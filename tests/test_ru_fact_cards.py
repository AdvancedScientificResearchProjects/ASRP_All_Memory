import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "docs/facts"
ANCHOR = re.compile(r'<a id="([^"]+)"></a>')
LINK = re.compile(r"""\]\(<?([^\s)>]+)>?|\bhref=["']([^"']+)["']""")


class RussianFactCards(unittest.TestCase):
    def test_card_pairs_keep_all_anchors(self):
        en = {p.stem: p for p in CARDS.glob("*.md") if not p.name.endswith(".ru.md")}
        ru = {p.stem.removesuffix(".ru"): p for p in CARDS.glob("*.ru.md")}
        self.assertTrue(en)
        self.assertEqual(en.keys(), ru.keys())
        for neuron, card in en.items():
            with self.subTest(neuron=neuron):
                text = ru[neuron].read_text(encoding="utf-8")
                anchors = ANCHOR.findall(text)
                self.assertCountEqual(anchors, ANCHOR.findall(card.read_text(encoding="utf-8")))
                self.assertEqual(len(anchors), len(set(anchors)))
                self.assertIn(f"**[English]({neuron}.md) | Русский**", text)
                self.assertIn("(../../README.ru.md)", text)
                self.assertIn("**Статус:**", text)
                self.assertIn("**дата факта:**", text)

    def test_russian_pages_link_to_russian_cards(self):
        pages = [ROOT / "README.ru.md", ROOT / "CHANGELOG.ru.md"]
        for folder in ("docs", "pages", "publications", "rules", "views"):
            pages.extend((ROOT / folder).rglob("*.ru.md"))
        pages.extend((ROOT / "views/ru").rglob("*.md"))
        anchors = {p: set(ANCHOR.findall(p.read_text(encoding="utf-8"))) for p in CARDS.glob("*.ru.md")}
        incoming = 0
        for page in pages:
            for line in page.read_text(encoding="utf-8").splitlines():
                for markdown, html in LINK.findall(line):
                    href = urlsplit(markdown or html)
                    if href.netloc or not href.path:
                        continue
                    target = (page.parent / href.path).resolve()
                    if target.parent != CARDS or target.suffix != ".md":
                        continue
                    if page.parent == CARDS and line == f"**[English]({page.name.replace('.ru.md', '.md')}) | Русский**":
                        continue
                    with self.subTest(page=page.relative_to(ROOT), href=href.geturl()):
                        self.assertIn(target, anchors)
                        if href.fragment:
                            self.assertIn(href.fragment, anchors[target])
                    incoming += 1
        self.assertGreater(incoming, 0)
