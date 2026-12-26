# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Регрессионные тесты, стандартная библиотека."""
import sys
import unittest
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reproduce as a


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows, checks, sens = a.audit()
        cls.rows = {r[0]: r for r in rows}
        cls.checks = {r[0]: r[1] for r in checks}
        cls.sens = {r[0]: r for r in sens}
        if len(rows) != len(cls.rows):
            raise ValueError("Повтор идентификатора")

    def test_key_and_votes(self):
        self.assertEqual(self.rows["radish.total"][2], "10/10")
        self.assertEqual(self.rows["radish.confidence"][2], "67")
        self.assertEqual(a.votes(a.read("runs"), {0: 0, 1: 1}), 0)
        self.assertEqual(a.tail(10, 10), 1/1024)

    def test_duplicates(self):
        self.assertEqual(a.counts(a.read("blind"), False), (3, 6))
        self.assertEqual(a.counts(a.read("blind"), True), (3, 5))
        self.assertEqual(self.checks["rank.sums.rows"], "∅")
        self.assertEqual(self.checks["rank.sums.unique"], "62+82")
        with self.assertRaises(ValueError):
            a.counts([dict(same_blob=1, group=g) for g in [0, 1]], True)

    def test_ties_by_enumeration(self):
        data = [1, 2, 2, 4, 7]
        base = a.mwu(data[:2], data[2:])[0]
        us = [a.mwu([x for i, x in enumerate(data) if i in pick],
                    [x for i, x in enumerate(data) if i not in pick])[0]
              for pick in combinations(range(len(data)), 2)]
        self.assertEqual(a.exact_p(data[:2], data[2:]),
                         sum(abs(u-3) >= abs(base-3) for u in us)/len(us))
        self.assertEqual(a.mwu([1, 1], [1, 1]), (2, 1, 0))

    def test_p_values(self):
        for name, u, p in [("area", 421, 0.02763866390646944),
                           ("density", 470, 0.00166193402345536),
                           ("coherence", 464.5, 0.0023729520814635)]:
            self.assertEqual(float(self.sens[name][1]), u)
            self.assertAlmostEqual(float(self.sens[name][2]), p, places=12)
            for suffix in ("C", "T", "delta", "change_pct"):
                self.assertEqual(self.rows[name+"."+suffix][3], "reproduces")
        self.assertEqual(self.rows["coherence.p"][3], "does_not")
        for pos in ("below", "above"):
            self.assertTrue(a.matches(float(self.checks["coherence.tie."+pos]), "0.002"))

    def test_choice(self):
        self.assertEqual(self.sens["area"][8:10], (4, 52))
        self.assertGreater(float(self.sens["area"][4]), 0.05)
        self.assertLess(float(self.sens["area"][5]), 0.05)
        self.assertEqual(self.rows["area.family_decision"][3], "depends_on_choice")

    def test_missing(self):
        self.assertEqual(a.possible_hits(16, "51"), [])
        self.assertEqual(a.possible_hits(96, "51"), [49])
        for k in ["logreg.BA", "negative.permutation_p", "panel.accuracy_pct", "blind.rank.C"]:
            self.assertEqual(self.rows[k][2:5], ("NA", "no_data", "LEVEL_U"))
        for row in self.rows.values():
            self.assertEqual(row[7], a.SHA)
            self.assertIn(":", row[5])


if __name__ == "__main__":
    unittest.main()
