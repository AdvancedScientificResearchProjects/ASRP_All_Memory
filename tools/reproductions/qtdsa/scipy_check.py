# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Дополнительная независимая арифметическая сверка. Требует SciPy."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import re
import scipy
from scipy import stats, constants

root = Path(__file__).resolve().parent
raw = (root/'snapshot.json').read_bytes()
snap = json.loads(raw)
doc = snap['sources']['archive/README_2026-11-19_pre-showcase.md']['lines']
lo, hi = map(int, re.search(r'(\d+)–(\d+) channels',doc['218']).groups())
minimum = int(re.search(r'(\d+) channels',doc['126'])[1])
grid = list(range(lo,hi+1))
counts = stats.binned_statistic(grid, grid, statistic='count',
                                bins=[lo-0.5, minimum-0.5, hi+0.5]).statistic
f1, f2 = map(int,re.search(r'(\d+) kHz – (\d+) MHz',doc['116']).groups())
hz = (int(f1*constants.kilo),int(f2*constants.mega))
with (root/'results.tsv').open(encoding='utf-8') as f:
    rows = {r['id']:r for r in csv.DictReader(f,delimiter='\t')}
if (list(counts) != [4,1] or rows['frequency']['reproduced'] != f'{hz[0]}–{hz[1]} Гц'
    or rows['phase_1_min']['reproduced'] !=
    f'ниже минимума {int(counts[0])} из {len(grid)}, проходят {int(counts[1])} из {len(grid)}'):
    raise ValueError('Расхождение с TSV')
print('SCIPY',scipy.__version__,'PASS')
print('QTDSA',snap['qtdsa'])
print('snapshot.json SHA256',hashlib.sha256(raw).hexdigest())
print('results.tsv SHA256',hashlib.sha256((root/'results.tsv').read_bytes()).hexdigest())
print('scipy.stats.binned_statistic',grid,'<',minimum,'и ≥',minimum,counts.astype(int).tolist())
print('scipy.constants.kilo, mega → Гц',*hz)
print('TSV',len(rows),dict(Counter(r['verdict'] for r in rows.values())))
print('Файлы',len(snap['tree']),'Сверяемые файлы QTDSA',sum(s['commit']==snap['qtdsa'] for s in snap['sources'].values()))
