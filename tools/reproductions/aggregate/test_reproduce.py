# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Тесты на агрегатах, исчерпывающем переборе малых задач и моментных границах."""
import csv
import io
import itertools
import statistics
import sys
import unittest
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reproduce as r


class Checks(unittest.TestCase):
    def test_exact_counts(self):
        self.assertEqual(r.tail(19,11,F(1,3)), F(27977691,1162261467))
        self.assertAlmostEqual(float(r.tail(19,9,F(1,3))),0.14615497788)
        self.assertEqual(r.tail(2,1,F(1,3)),F(5,9))
        self.assertEqual(r.tail(5,0,0),1)
        self.assertEqual(r.tail(5,6,1),0)
        self.assertEqual(r.tail(5,5,1),1)

    def test_bad_inputs(self):
        for args in [(1,-1,F(1,3)),(F(3,2),1,1),(5,1,2)]:
            with self.assertRaises(ValueError):
                r.tail(*args)
        with self.assertRaises(ValueError):
            r.moments((5,0,1,.5,.01))

    def test_multinomial_enumeration(self):
        for obs in [(2,2,1),(3,1,1),(4,0,0)]:
            outcomes = list(itertools.product(range(3),repeat=sum(obs)))
            counts = [tuple(t.count(i) for i in range(3)) for t in outcomes]
            def statistic(t):
                return sum((3*x-sum(t))**2 for x in t)
            self.assertEqual(r.alternatives(obs), (
                F(sum(max(t)>=max(obs) for t in counts),len(outcomes)),
                F(sum(statistic(t)>=statistic(obs) for t in counts),len(outcomes))))

    def test_selection(self):
        peak, overall = r.alternatives((5,11,3))
        self.assertEqual(peak,3*r.tail(19,11,F(1,3)))
        self.assertGreater(overall,F(1,20))
        self.assertEqual([r.critical(19,F(1,3),F(1,20*m)) for m in (1,2,3)], [11,11,12])
        self.assertEqual(r.critical(3,1,F(1,20)),4)
        self.assertAlmostEqual(float(r.tail(19,11,F(1,2))),.323802947998)

    def test_sd_existence(self):
        vals = (5,.4441,.9870,.7320,.1738)
        n,lo,hi,avg,sd = vals
        s1,s0,mid,rem,upper = r.moments(vals)
        # Синтетический свидетель существования, не восстановленные наблюдения.
        a = sqrt(rem/2)
        trial = [lo,hi,mid-a,mid,mid+a]
        self.assertAlmostEqual(statistics.mean(trial),avg)
        self.assertAlmostEqual(statistics.pstdev(trial),sd)
        self.assertEqual((min(trial),max(trial)),(lo,hi))
        self.assertAlmostEqual(statistics.stdev([lo,hi,mid,mid,mid]),s1)
        self.assertAlmostEqual(statistics.pstdev([lo,hi,mid,mid,mid]),s0)
        self.assertLess(mid+a,upper)
        self.assertGreater(s1,sd)

    def test_rounding_bounds(self):
        e = .00005
        vals = (5,.4441,.9870,.7320,.1738)
        floor,_,_,_,cap = r.moments(vals,e)
        self.assertGreater(floor,vals[-1]+e)
        self.assertLess(cap,.8912-e)
        for shifts in itertools.product((-e,e),repeat=4):
            corner = (5,)+tuple(x+y for x,y in zip(vals[1:],shifts))
            bound,_,_,_,upper = r.moments(corner)
            self.assertGreaterEqual(bound,floor)
            self.assertLessEqual(upper,cap)

    def test_receipts(self):
        tables = r.build()
        self.assertEqual(tables,r.build())
        for name, body in tables.items():
            rows = list(csv.DictReader(io.StringIO(body),delimiter='\t'))
            self.assertEqual(len(rows),len(set(row['id'] for row in rows)))
            for row in rows:
                self.assertRegex(row['источники'],r'@[a-f0-9]{40}:[^ ]+:\d+')
                self.assertNotIn(None,row)
        results = {row['id']:row for row in csv.DictReader(io.StringIO(tables['results.tsv']),delimiter='\t')}
        self.assertEqual(set(results),{f'P{i:02}' for i in range(1,29)}|{f'U{i:02}' for i in range(1,15)})
        self.assertEqual({k for k,row in results.items() if row['verdict']=='does_not'}, {'P05','P07','P12'})
        self.assertEqual(results['U05']['пересчёт'],'0.915995397008')
        self.assertEqual(results['U10']['verdict'],'depends_on_choice')
        self.assertEqual(results['P25']['evidence'],'LEVEL_U')
        self.assertEqual(results['U03']['пересчёт'],'≤4/10')
        for row in results.values():
            self.assertEqual(row['verdict']=='no_data',row['пересчёт']=='NA')


if __name__ == '__main__':
    unittest.main()
