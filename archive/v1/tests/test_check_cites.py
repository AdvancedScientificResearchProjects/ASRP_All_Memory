"""check-cites.py: resolves S/J/sources path:line cites; flags missing files and bad ranges."""
import importlib.util
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("check_cites", os.path.join(ROOT, "scripts", "check-cites.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)


class CheckCites(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        base = os.path.join(self.d.name, "sources", "research-hub", "studies", "s1")
        os.makedirs(base)
        with open(os.path.join(base, "README.md"), "w") as f:
            f.write("a\nthe quick brown fox jumps over\nc\n")
        self.page = "Префикс `S/` = `sources/research-hub/studies/s1/`\n"

    def tearDown(self):
        self.d.cleanup()

    def run_text(self, body):
        return cc.check_text(self.page + body, cc.Path(self.d.name))

    def test_ok(self):
        self.assertEqual(self.run_text("- fact `S/README.md:2` and `sources/research-hub/studies/s1/README.md:1-3`\n"), [])

    def test_missing_and_range(self):
        kinds = [r[3] for r in self.run_text("`S/nope.md:1` `S/README.md:9`\n")]
        self.assertEqual(kinds, ["missing", "range"])

    def test_shift_hint(self):
        r = self.run_text("«the quick brown fox jumps» `S/README.md:2`\n«totally different quoted text» `S/README.md:2`\n")
        self.assertEqual([x[3] for x in r], ["shift?"])

    def test_noprefix(self):
        r = cc.check_text("`J/a.md:1`\n", cc.Path(self.d.name))
        self.assertEqual(r[0][3], "noprefix")


if __name__ == "__main__":
    unittest.main()
