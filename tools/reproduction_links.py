"""Validate links to public numeric checks when generating cards and briefs."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'reproduces': ('yes', 'да'),
    'does_not': ('no', 'нет'),
    'depends_on_choice': ('depends on the analysis', 'зависит от расчёта'),
    'no_data': ('insufficient data', 'недостаточно данных'),
}


def checked(fact):
    rec = fact['reproduction']
    code, result = rec['code'], rec['result']
    if not re.fullmatch(r'tools/reproductions/[a-z]+/reproduce.py', code) or not (ROOT / code).is_file():
        raise ValueError('Missing reproduction code for ' + fact['id'])
    name, number = result.split(':')
    if not re.fullmatch(r'[a-z]+\.tsv', name) or not number.isdecimal():
        raise ValueError('Invalid reproduction table')
    path = Path(code).parent / name
    lines = (ROOT / path).read_text().splitlines()
    if not 2 <= int(number) <= len(lines):
        raise ValueError('Missing reproduction result for ' + fact['id'])
    fields = lines[int(number) - 1].split('\t')
    header = lines[0].split('\t')
    metric = fields[1] if fields[0] == 'qtdsa' else (
        fields[0] + '/' + fields[1] if path.parent.name == 'yeast' else fields[0])
    if metric != rec['metric'] or ('verdict' in header and
                                   fields[header.index('verdict')] != rec['verdict']):
        raise ValueError('Wrong result row for ' + fact['id'])
    labels = LABELS[rec['verdict']]
    return labels, code, str(path) + '#L' + number


def brief(facts, ru):
    title = 'Воспроизводится ли расчёт?' if ru else 'Does the calculation reproduce?'
    note = ('Сверка опубликованных чисел. Совпадение не подтверждает эффект независимо.'
            if ru else 'Arithmetic checks on published numbers. Agreement is not independent replication.')
    items = ['## ' + title, '', note, '']
    up = '../../../' if ru else '../../'
    for f in sorted(facts, key=lambda f: f['id']):
        if not f.get('reproduction') or f.get('external') not in ('ok', 'caveat'):
            continue
        labels, code, row = checked(f)
        desc = f['say_ru' if ru else 'say_en']
        items.append(f"- **[{labels[int(ru)]}]({up}{row})** · {desc} "
                     f"[`{f['id']}`]({up}docs/facts/{f['_e']}.md#{f['id']}) · "
                     f"[{'код' if ru else 'code'}]({up}{code})")
    return '\n'.join(items)
