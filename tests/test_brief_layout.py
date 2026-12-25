import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import gen_views as g


class BriefLayout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ents, cls.facts = g.load()

    def heads(self, name, ru):
        text = (ROOT / ("views/ru/briefs" if ru else "views/briefs") / name).read_text()
        return re.findall(r"^## (.+)$", text, re.M)

    def test_every_direction_has_a_name(self):
        tags = {e["direction"] for e in self.ents.values() if e.get("direction")}
        self.assertEqual(tags - set(g.GROUPS), set())

    def test_groups_are_named_company_first(self):
        for ru in (False, True):
            order = [v[int(ru)] for v in g.GROUPS.values()]
            for name in ("newcomer.md", "grant.md", "media.md", "investor.md", "partner.md"):
                heads = [h for h in self.heads(name, ru) if h in order]
                self.assertEqual(heads[0], order[0], name)
                self.assertEqual(heads, sorted(heads, key=order.index), name)
                self.assertFalse(set(self.heads(name, ru)) & set(g.GROUPS), name)


if __name__ == "__main__":
    unittest.main()
