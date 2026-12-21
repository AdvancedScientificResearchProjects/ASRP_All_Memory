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


if __name__ == "__main__":
    unittest.main()
