# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Автопроверки только на локальных числах и искусственных примерах."""
import unittest
from collections import Counter
from statistics import median
import reproduce as r


class Audit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.d = r.numbers()
        cls.stats = r.direct(cls.d)

    def test_ties_and_rounding(self):
        self.assertEqual(r.ranks([5, 8, 5, 1]), [2.5,4,2.5,1])
        self.assertTrue(r.matches(78.5,"78"))
        self.assertTrue(r.matches(195.5,"196"))
        self.assertFalse(r.matches(78.5,"79"))
        self.assertFalse(r.matches(0.60749,"0.608"))

    def test_links(self):
        self.assertEqual(list(r.coverage(self.d))[1:], [
            ("all",972,920,919,24,24,47,376), ("A",398,377,376,0,0,0,376),
            ("B",392,370,370,24,24,47,0), ("C",182,173,173,0,0,0,0)])
        self.assertEqual([q["l_line"] for q in self.d if q["l_line"] and q["L"] is None],["3280"])
        self.assertTrue(all(q["M"]==q["W"] for q in self.d))
        self.assertEqual(len({(q["run"],q["d_line"]) for q in self.d if q["run"]}),48)

    def test_correlations(self):
        for k,n,expected in [("WO",398,.883345194), ("OL.A",376,.892464675),
                             ("WL",376,.812851656), ("OL.B",370,.622675820)]:
            self.assertEqual(self.stats[k+".n","-"], n)
            self.assertAlmostEqual(self.stats[k+".rho","-"], expected, places=8)

    def test_differences(self):
        p = r.pairs(self.d,"D","L")
        v = [q["L"]-q["D"] for q in p]
        self.assertEqual((len(p),median(v),sum(x>0 for x in v),v.count(0)),(47,533,31,1))
        self.assertEqual(sum(map(abs,v)),94152)
        self.assertAlmostEqual(self.stats["D2.diff","pool"],242.6111111111111)

    def test_common_mix(self):
        # Медиана расширенного списка с целыми кратностями.
        for z in ("AB","ABC"):
            sub = [q for q in self.d if q["L"] is not None and q["class"] in z]
            pooled = Counter(q["class"] for q in sub)
            for g in r.GROUPS:
                from math import lcm
                group = [q for q in sub if q["group"]==g]
                counts = Counter(q["class"] for q in group)
                common = lcm(*counts.values())
                freq = Counter()
                for q in group:
                    c = q["class"]
                    freq[q["L"]] += pooled[c] * (common//counts[c])
                total = sum(freq.values())
                def select(idx):
                    for val,n in sorted(freq.items()):
                        if idx < n:
                            return val
                        idx -= n
                self.assertEqual(r.standardized(group,pooled),
                                 (select((total-1)//2)+select(total//2))/2)
        rows = {(z,g):(x,y) for z,g,n,x,pc,y,py in list(r.mix(self.d))[1:]}
        self.assertEqual(rows["AB","19"], ("510","550"))
        self.assertEqual(rows["AB","0"], ("600","500"))
        self.assertEqual(rows["ABC","19"], ("290","300"))
        self.assertEqual(rows["ABC","0"], ("310","250"))

    def test_missing_labels(self):
        self.assertEqual(sum(not q["group"] for q in self.d),52)
        left,right = (r.assign(self.d,side) for side in ("left","right"))
        self.assertEqual([q["o_line"] for q,t in zip(left,right) if q!=t],["179","419"])
        self.assertTrue(all(q==t for q,t in zip(left,self.d) if t["group"]))
        for variant in (left,right):
            s = r.summaries(variant)
            self.assertEqual([s["W.n",g] for g in r.GROUPS],[82,112,110,94])
        sensitivity = list(r.sensitivity(self.d))[1:]
        self.assertEqual([q[-1].split("=")[0] for q in sensitivity if q[1] in ("0","17")],
                         ["256","204"]*2)

    def test_verdicts(self):
        rows = list(r.results(self.d))[1:]
        self.assertEqual(Counter(q[6] for q in rows),
                         {"reproduces":130,"depends_on_choice":34})
        self.assertEqual([(q[0],q[1]) for q in rows if q[8]==0 or q[9]==0],
                         [("O.B","0"),("O.B","17")])
        self.assertEqual(sum(q[7] for q in rows if q[6]=="depends_on_choice"),8)
        self.assertEqual([(q[0], q[1]) for q in rows if not q[10]], [("O.B", "0"), ("O.B", "17")])
        self.assertEqual(len(set(q[-1] for q in rows)),1)


if __name__ == "__main__":
    unittest.main()
