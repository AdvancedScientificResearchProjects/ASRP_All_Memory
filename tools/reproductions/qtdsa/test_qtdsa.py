# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Автономные тесты QTDSA, только стандартная библиотека."""
import csv
import importlib.util
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import Mock

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("qtdsa_audit", HERE / "reproduce.py")
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


class TestQTDSA(unittest.TestCase):
    def setUp(self):
        self.snap = audit.load()
        rows = audit.recalculate(self.snap)
        self.items = {row['id']: row for row in rows}
        self.assertEqual(len(rows), len(self.items))

    def test_cli(self):
        result = subprocess.check_output([sys.executable, '-I', '-S', str(HERE / 'reproduce.py')])
        self.assertEqual(result, (HERE / 'results.tsv').read_bytes())
        rows = list(csv.DictReader(result.decode().splitlines(), delimiter='\t'))
        self.assertEqual(len(rows), len(self.items))
        for row in rows:
            self.assertIn(row['sha'], (self.snap['hub'], self.snap['qtdsa']))
            self.assertRegex(row['source'], r':\d+(-\d+)?$')
            self.assertIn('@', row['cross_check'])

    def test_pins(self):
        self.assertEqual(self.snap['qtdsa'], 'df2be4b88955a92d80228e1badf597e897c7d40c')
        self.assertEqual(self.snap['hub'], '2f71a5c708d8b7a1c205d2a1375c4303eda0971a')
        changed = Mock()
        changed.read_bytes.return_value = b'{}'
        with self.assertRaises(ValueError):
            audit.load(changed)

    def test_missing_is_not_zero(self):
        rows = [v for v in self.items.values() if v['scope'] == 'measurement']
        self.assertEqual(len(rows), 9)
        for row in rows:
            self.assertEqual((row['verdict'],row['reproduced'],row['evidence_level']),
                             ('no_data','NA','LEVEL_U'))
        self.assertEqual(self.items['metrics']['reproduced'], 3)
        for key in ('frequency_offset','phase_offset','allan','control'):
            self.assertEqual(self.items[key]['scope'], 'measurement')

    def test_numbers(self):
        for key,value in {'roadmap':'0/4','min_channels':8,'target_channels':'16–64',
                          'phase_1':'4–8','phase_2':'16+','template_resolution':50,
                          'frequency':'32000–50000000 Гц','correction':'4/3'}.items():
            self.assertEqual(self.items[key]['reproduced'],value)
            self.assertEqual(self.items[key]['verdict'],'reproduces')
        self.assertEqual(self.items['runs']['reproduced'],'11 записей, 0 измерительных')

    def test_ambiguity(self):
        self.assertEqual(audit.channel_counts(4,8,8), (4,1))
        self.assertEqual(audit.channel_counts(4,8,4), (0,5))
        self.assertEqual(audit.channel_counts(4,8,9), (5,0))
        with self.assertRaises(ValueError):
            audit.channel_counts(8,4,8)
        self.assertIn('≤10 или ≤50', self.items['resolution_rule']['reproduced'])
        self.assertEqual({k for k,v in self.items.items() if v['verdict']=='depends_on_choice'},
                         {'phase_1_min','resolution_rule'})

    def test_disagreement(self):
        self.snap['sources'][audit.R]['lines']['84'] = 'минимум 9, цель 16–64, 10–50 пс'
        changed = audit.recalculate(self.snap)
        self.assertEqual([r['id'] for r in changed if r['verdict']=='does_not'],['min_channels'])

    def test_stop_on_new_evidence(self):
        self.snap['sources'][audit.A]['lines']['83'] = 'статус изменился'
        with self.assertRaises(ValueError):
            audit.recalculate(self.snap)

    def test_unknown_run(self):
        run = next(p for p in self.snap['sources'] if p.startswith('knowledge/runs/'))
        self.snap['sources'][run]['lines']['5'] = 'step: unknown'
        with self.assertRaises(ValueError):
            audit.recalculate(self.snap)


if __name__ == '__main__':
    unittest.main()
