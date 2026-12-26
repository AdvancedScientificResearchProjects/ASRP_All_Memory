# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""QTDSA. Автономная проверка документальных чисел. Вывод TSV в stdout."""
from collections import Counter
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
DIGEST = 'b3549b08b6b8629be410b4d907a1211f6bd9079c8e629ba295ecc8488871ae33'
A = 'archive/README_2026-11-19_pre-showcase.md'
R, G, E = 'README.ru.md', 'guide/DESIGN.ru.md', 'guide/EVIDENCE.ru.md'
K, C, M = 'knowledge/findings.yaml', 'docs/studies/qtdsa.ru.md', 'metadata.yaml'
FIELDS = ('study', 'id', 'scope', 'claimed', 'reproduced', 'verdict', 'evidence_level',
          'source', 'sha', 'cross_check', 'note')


def load(path=HERE / 'snapshot.json'):
    data = path.read_bytes().replace(b'\r\n', b'\n')
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError('Изменена закреплённая выборка')
    return json.loads(data)


def verify_files(snap, directory):
    """Сверка только использованных файлов QTDSA с Git blob и номерами строк."""
    for path, src in snap['sources'].items():
        if src['commit'] != snap['qtdsa']:
            continue
        raw = (directory / path).read_bytes()
        blob = hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()
        if blob != snap['tree'][path] or blob != src['blob']:
            raise ValueError(path)
        lines = raw.decode().splitlines()
        for number, fragment in src['lines'].items():
            if fragment not in lines[int(number)-1]:
                raise ValueError(f'{path}:{number}')


def numbers(text):
    return tuple(map(int, re.findall(r'\d+', text)))


def channel_counts(lo, hi, minimum):
    if not 0 < lo <= hi:
        raise ValueError('Неверный диапазон')
    return max(0, min(hi+1, minimum)-lo), max(0, hi-max(lo, minimum)+1)


def recalculate(snap):
    sources = snap['sources']
    def line(path, n):
        return sources[path]['lines'][str(n)]

    def refs(*items):
        return ' | '.join(f'{p}:{n}@{sources[p]["commit"]}' for p, n in items)

    rows = []
    def add(key, scope, claim, result, verdict, path, n, checks, note):
        rows.append(dict(zip(FIELDS, ('qtdsa', key, scope, claim, result, verdict,
            'LEVEL_U' if scope == 'measurement' else 'LEVEL_E',
            f'{path}:{n}', sources[path]['commit'], refs(*checks), note))))

    def doc(key, claim, result, path, n, checks, note='Сверка документов'):
        verdict = 'reproduces' if claim == result else 'does_not'
        add(key, 'document', claim, result, verdict, path, n, checks, note)

    def choice(key, claim, result, path, n, checks, note):
        add(key, 'interpretation', claim, result, 'depends_on_choice', path, n, checks, note)

    def missing(key, claim, n, note):
        add(key, 'measurement', claim, 'NA', 'no_data', A, n,
            [(A,'63-65'), (R,73), (C,34)], note)

    status = ('измерительные данные не собраны' in line(A,83)
              and 'no measurement data collected' in line(A,64)
              and 'не собраны' in line(R,73) and 'проектные цели' in line(M,323))
    if not status:
        raise ValueError('Нужна новая оценка наличия данных')
    doc('status', 'данных нет' if 'данных нет' in line(C,34) else '?',
        'данных нет', C,34, [(M,'322-323'),(A,'63-65'),(R,73),(E,10)],
        'Заявленный статус снимка. Измеренный эффект не оценён.')
    runs = sorted(p for p in snap['tree'] if p.startswith('knowledge/runs/'))
    steps = Counter(line(p,5).split(': ')[1] for p in runs)
    if set(steps) != {'semantic','sources','extract','argument','spot-check'}:
        raise ValueError('Неизвестный тип записи')
    add('runs', 'inventory', 'knowledge/runs', f'{len(runs)} записей, 0 измерительных',
        'reproduces', C,34, [(p,5) for p in runs],
        ', '.join(f'{k}={v}' for k,v in sorted(steps.items())) + '. Проверка типов записей.')
    phases = [numbers(line(A,n))[0] for n in range(218,222)]
    if phases != list(range(1,len(phases)+1)):
        raise ValueError('Нарушена последовательность фаз')
    start, total = numbers(line(R,48))
    begun = 0 if 'Ни одна из фаз ещё не начата' in line(A,224) else None
    doc('roadmap', f'{start}/{total}', f'{begun}/{len(phases)}', R,48,
        [(A,'218-221'),(A,'223-224'),(G,111),(K,676)], 'Начато по тексту / перечислено.')
    minimum, = numbers(line(A,126))
    lower, upper = numbers(line(A,127))
    rmin, rlo, rhi, rps1, rps2 = numbers(line(R,84))
    doc('min_channels', rmin, minimum, R,84, [(A,126),(G,38),(E,28)])
    doc('target_channels', f'{rlo}–{rhi}', f'{lower}–{upper}', R,84, [(A,127),(G,39)])
    template, = numbers(line(A,275))
    doc('template_channels', numbers(line(R,108))[0], template, R,108, [(A,275),(A,292),(G,146)],
        'Минимум в шаблоне.')
    _,lo,hi = numbers(line(A,218).split('channels')[0])
    _,second = numbers(line(A,219))
    r1,r2,r3 = numbers(line(R,94))
    doc('phase_1', f'{r1}–{r2}', f'{lo}–{hi}', R,94, [(A,218),(G,106)])
    doc('phase_2', f'{r3}+', f'{second}+', R,94, [(A,219),(G,107)],
        'Открытая верхняя граница. Целевой диапазон не устанавливает максимум для этой фазы.')
    below, ok = channel_counts(lo,hi,minimum)
    choice('phase_1_min', f'{lo}–{hi} и ≥{minimum}',
           f'ниже минимума {below} из {below+ok}, проходят {ok} из {below+ok}',
           A,218, [(A,126),(A,275),(E,50),(K,566)],
           'При общем минимуме с первой фазы. При более позднем применении такого ограничения нет. Это счёт целых значений, не вероятность.')
    ps1,ps2 = numbers(line(A,134))
    limit, = numbers(line(A,276))
    doc('resolution_bounds', f'{rps1}–{rps2} пс', f'{ps1}–{ps2} пс', R,84,
        [(A,134),(G,46),(E,29)], 'Совпадают только числа. Знак неравенства в пересказе опущен.')
    doc('template_resolution', numbers(line(R,108))[1], limit, R,108,
        [(A,276),(A,293),(G,147),(E,34)], 'Верхний предел в пс по шаблону.')
    choice('resolution_rule', line(A,134).split(': ')[1].split(' /')[0],
           f'≤{ps1} или ≤{limit} пс, отношение границ {limit/ps1:g}',
           A,134, [(A,276),(R,84),(E,52),(K,848)],
           f'При {ps1} < x ≤ {limit} пс решения различаются. Сравнение условно при совпадении величин.')
    khz,mhz = numbers(line(A,116).split('/')[0])
    rk,rm = numbers(line(R,85))
    doc('frequency', f'{rk*1000}–{rm*1000000} Гц', f'{khz*1000}–{mhz*1000000} Гц',
        R,85, [(A,116),(G,29)], 'Перевод единиц диапазона из текста.')
    doc('display', 'нс' if 'наносекунд' in line(G,79) else '?',
        'нс' if 'nanoseconds' in line(A,183) else '?', G,79, [(A,183),(K,1246)],
        'Масштаб отображения не устанавливает разрешение измерения.')
    count = sum(line(A,n).startswith('- ') for n in range(153,157))
    terms = line(A,148).count('−')
    doc('correction', '4/3' if re.search('четыре пункта.*три слагаемых',line(K,1072)) else '?',
        f'{count}/{terms}', K,1072, [(A,148),(A,'153-156'),(G,63)],
        'Пункты списка / вычитаемые члены. Возможна группировка, пропуск не доказан.')
    metrics = [line(A,n).removeprefix('- ').replace('Allan deviation ','').replace(' ','')
               for n in (175,176,177)]
    doc('metrics', sum(m in line(G,75).replace(' ','') for m in metrics), len(set(metrics)),
        G,75, [(A,'175-177'),(K,1186)], 'Названия показателей, без наблюдений.')
    missing('channels_observed', f'≥{minimum}, цель {lower}–{upper}', '126-127', 'Нет фактических чисел каналов.')
    missing('frequency_observed', f'{khz} кГц – {mhz} МГц',116,'Нет наблюдений по диапазону.')
    missing('resolution_observed', f'цель {ps1}–{ps2} пс',134,'Нет оценок разрешения и неопределённости.')
    missing('phase_limit_observed',f'≤{limit} пс',276,'Нет результата проверки критерия.')
    missing('correction_observed','поправка',148,'Нет сопоставимых значений до и после поправки.')
    for n,(key,m,reason) in enumerate(zip(('frequency_offset','phase_offset','allan'), metrics,
            ('Нет ряда относительных отклонений.', 'Нет фазового ряда.',
             'Нет ряда, интервалов усреднения и числа пригодных пар.')),175):
        missing(key,m,n,reason)
    missing('control','контроль предусмотрен',301,'Результат контрольного сравнения отсутствует.')
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-source', type=Path, help='локальный снимок QTDSA')
    args = parser.parse_args()
    snap = load()
    if args.verify_source:
        verify_files(snap, args.verify_source)
    writer = csv.DictWriter(sys.stdout, FIELDS, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(recalculate(snap))


if __name__ == '__main__':
    main()
