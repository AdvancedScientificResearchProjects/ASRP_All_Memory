"""check-consistency.py: the live tree is clean, and synthetic conflicts are caught."""
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "scripts", "check-consistency.py")


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)


def tree(files):
    d = tempfile.mkdtemp()
    for rel, body in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(body)
    return d


REG = "| KZ **2025/1095.1** | FBHFS | подана 2025-11-08 |\n"


class CheckConsistency(unittest.TestCase):
    def test_live_tree_clean(self):
        r = run()
        self.assertEqual(r.returncode, 0, r.stdout)

    def test_date_conflict(self):
        d = tree({"materials/identifiers.md": REG, "maps/a.md": "KZ 2025/1095.1 подана 2025-03-01\n"})
        r = run("--root", d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("conflicting filing dates", r.stdout)

    def test_valid_without_negation(self):
        d = tree({"materials/identifiers.md": REG, "maps/a.md": "По документам № 2025/1095.1 действителен.\n"})
        r = run("--root", d)
        self.assertEqual(r.returncode, 1)
        self.assertIn("valid/действителен", r.stdout)
        d = tree({"materials/identifiers.md": REG, "maps/a.md": "KZ 2025/1095.1 не действителен как патент (заявка).\n"})
        self.assertEqual(run("--root", d).returncode, 0)

    def test_one_day_tolerated(self):
        d = tree({"materials/identifiers.md": REG, "maps/a.md": "KZ 2025/1095.1 подана 2025-11-07\n"})
        self.assertEqual(run("--root", d).returncode, 0)

    def test_forbidden_phrasings(self):
        body = "KZ 37070 выдан в 2020.\nТОО владеет патентом.\nASRP journal is peer-reviewed.\n"
        r = run("--root", tree({"materials/identifiers.md": REG, "maps/a.md": body}))
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout.count("HARD"), 3, r.stdout)

    def test_negation_and_missing_id(self):
        body = "KZ 37070 не выдан. Журнал ASRP не рецензируем. DOI 10.1234/abc\n"
        r = run("--root", tree({"materials/identifiers.md": REG, "maps/a.md": body}))
        self.assertEqual(r.returncode, 0)
        self.assertIn("SOFT 10.1234/abc", r.stdout)


if __name__ == "__main__":
    unittest.main()
