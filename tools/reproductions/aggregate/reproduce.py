# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Пересчёт только по соседней числовой таблице. Сеть и репозитории не нужны."""
import argparse
import csv
import io
from fractions import Fraction as F
from math import comb, sqrt
from pathlib import Path

MEM = '240e5c1cca8a34832f28eb1f100d666927c424aa'
HUB = '2f71a5c708d8b7a1c205d2a1375c4303eda0971a'
FILES = {
    'B': ('ASRP_All_Memory', MEM, 'brain/facts/hyperbolic-blood-plasma.yaml'),
    'C': ('ASRP_All_Memory', MEM, 'brain/facts/pub-chrono-regulatory.yaml'),
    'U': ('ASRP_All_Memory', MEM, 'brain/facts/uap-reverse-engineering.yaml'),
    'HB': ('ASRP_Research_Hub', HUB, 'docs/studies/hyperbolic-blood-plasma.md'),
    'HU': ('ASRP_Research_Hub', HUB, 'docs/studies/uap-reverse-engineering.md'),
}
INPUT = Path(__file__).with_name('inputs.tsv')


def read_inputs():
    data, sources = {}, {}
    with INPUT.open(encoding='utf8', newline='') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            key, values = row['key'], row['values']
            if key in data:
                raise ValueError(key)
            data[key] = tuple(F(s) for s in values.split(',')) if values != '-' else ()
            repo, sha, path = FILES[row['source']]
            sources[key] = ' | '.join(f'{repo}@{sha}:{path}:{r}' for r in row['lines'].split(','))
    return data, sources


def count(x):
    if x != int(x) or x < 0:
        raise ValueError(x)
    return int(x)


def binomial(n, p):
    n, p = count(n), F(p)
    if not 0 <= p <= 1:
        raise ValueError(p)
    return [comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)]


def tail(n, k, p):
    return sum(binomial(n, p)[count(k):], F(0))


def alternatives(obs):
    """Точное перечисление равновероятных категорий. Статистики max и Пирсона."""
    n = sum(map(count, obs))
    if len(obs) != 3 or not n:
        raise ValueError(obs)
    ss = sum(x*x for x in obs)
    peak = pearson = 0
    for a in range(n+1):
        for b in range(n-a+1):
            c = n-a-b
            w = comb(n, a)*comb(n-a, b)
            if max(a, b, c) >= max(obs):
                peak += w
            if a*a+b*b+c*c >= ss:
                pearson += w
    return F(peak, 3**n), F(pearson, 3**n)


def critical(n, p, alpha):
    return next(k for k in range(count(n)+2) if tail(n, k, p) <= alpha)


def moments(control, e=0):
    """Нижняя граница суммы квадратов и верхняя граница внутреннего значения."""
    n, lo, hi, mean, sd = map(float, control)
    r = n - 2
    if n < 4 or not lo <= mean <= hi or sd < 0 or e < 0:
        raise ValueError(control)
    a, b = mean-lo, hi-mean
    ss = max(0, a-2*e)**2 + max(0, b-2*e)**2 + max(0, abs(a-b)-4*e)**2/r
    mid = (n*mean-lo-hi)/r
    rem = n*(sd+e)**2 - ss
    if rem < 0:
        raise ValueError('SD несовместимо даже при делении на n')
    upper = mid + (n+2)*e/r + sqrt(rem*(r-1)/r)
    return sqrt(ss/(n-1)), sqrt(ss/n), mid, rem, upper


def fmt(x):
    if isinstance(x, str):
        return x
    return f'{float(x):.12f}'.rstrip('0').rstrip('.')


def table(header, rows):
    f = io.StringIO()
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    return f.getvalue()


def build():
    v, src = read_inputs()
    claims, checks, chain = [], [], []

    def refs(keys):
        return ' | '.join(dict.fromkeys(src[k] for k in keys.split()))

    def add(key, label, stated, result, verdict, keys, note):
        level = 'LEVEL_U' if verdict == 'no_data' else 'LEVEL_F'
        claims.append([key, label, fmt(stated), fmt(result), verdict, level,
                       note, keys, refs(keys)])

    def compare(key, label, stated, result, digits, keys, note):
        ok = round(result, digits) == stated
        add(key, label, stated, result, 'reproduces' if ok else 'does_not', keys, note)

    def missing(key, label, stated, keys, note):
        add(key, label, stated, 'NA', 'no_data', keys, note)

    def check(key, label, x, keys, note):
        checks.append([key, label, fmt(x), 'LEVEL_F', note, keys, refs(keys)])

    def link(key, scope, limit, keys):
        chain.append([key, scope, limit, keys, refs(keys)])

    a, b, c, n = v['labels']
    x, y, quoted, headline = v['bin']
    p = x/y
    alpha, = v['threshold']
    compare('P01', 'Всего выборов', n, a+b+c, 0, 'labels', 'A+B+C')
    for key, name, val, stated, source in [
        ('P02', 'A', a, v['a_c'][0], 'a_c'), ('P03', 'B', b, v['share'][0], 'share'),
        ('P04', 'C', c, v['a_c'][1], 'a_c')]:
        compare(key, f'Доля {name}, %', stated, 100*val/n, 1, 'labels '+source, '100k/n')
    rank = '>'.join(sorted('ABC', key=dict(A=a, B=b, C=c).get, reverse=True))
    add('P05', 'Порядок в строке Gemini', 'B>C>A', rank,
        'reproduces' if rank == 'B>C>A' else 'does_not', 'labels a_c',
        'Только эта строка. Для общего ранга нет весов и строк остальных моделей')
    prob = tail(n, b, p)
    compare('P06', 'Верхний хвост', quoted, prob, 3, 'labels bin', 'P(X≥B), Bin(n,1/3)')
    compare('P07', 'Цитируемое p при том же тесте', headline, prob, 3, 'labels bin method',
            'Расхождение с точным тестом. Исходный метод неизвестен')
    k, m, pct = v['batch']
    compare('P08', 'Пакет, %', pct, 100*k/m, 0, 'batch', 'Только доля. Модель случайного выбора не задана')
    k, m, reported = v['cv']
    compare('P09', 'Лучший CV, верхний хвост', reported, tail(m, k, p), 4,
            'cv bin', 'Тот же условный Bin(n,1/3)')
    add('P10', 'Лучший CV ниже порога p', 'нет', 'да' if tail(m, k, p)<alpha else 'нет',
        'does_not' if tail(m, k, p)<alpha else 'reproduces', 'cv threshold bin',
        'Для остальных моделей обобщение отдельно не проверено')
    full, crop = v['crop']
    add('P11', 'Изменение CV, п.п.', f'{fmt(full)}→{fmt(crop)}', crop-full,
        'reproduces' if crop < full else 'does_not', 'crop', 'Проверено только направление разности')
    left, right = v['metric']
    add('P12', 'Заявленный максимум у канала 19', '19>21', f'19−21={fmt(left-right)}',
        'reproduces' if left > right else 'does_not', 'metric', 'Сопоставление двух табличных значений')
    i, j, total = v['scope']
    compare('P13', 'Расширенный счётчик', total, i+j, 0, 'scope',
            'Арифметика при непересечении слагаемых. Состав не проверен')
    for idx, val in enumerate(v['detector']):
        missing('P'+str(14+idx), ['Разность счётчиков, %','Разность площадей, %',
                'Ложные срабатывания, %'][idx], ('>' if idx == 2 else '')+fmt(val),
                'detector method', 'Нет исходных итогов по группам или матрицы ошибок')
    for idx, val in enumerate(v['other']):
        missing('P'+str(17+idx), ['GPT-5, %','Groq, %'][idx], val, 'other',
                'Нет числителя и знаменателя для этой модели')
    missing('P19', 'Корреляция', v['corr'][0], 'corr', 'Нет парных сводных моментов и размера серии')
    missing('P20', 'Число вердиктов', v['report'][0], 'report', 'Нет разбивки по сериям')
    for idx, val in enumerate(v['report'][1:]):
        missing('P'+str(21+idx), f'Частота {idx+1} открытого прохода, %', val, 'report',
                'Нет групповых знаменателей. Число вердиктов другого прохода неприменимо')
    missing('P24', 'Все CV, p', '≥'+fmt(alpha), 'threshold cv',
            'Нет полного набора итогов и правил проверки по моделям')
    missing('P25', 'Прямой эффект', 'заявлен', 'claim outcome method order',
            'Сводка выборов модели не измеряет первичный исход')
    peak, omnibus = alternatives((a,b,c))
    add('P26', 'Решение при выборе категории', 'p<'+fmt(alpha),
        f'B={fmt(prob)}, max={fmt(peak)}',
        'depends_on_choice' if prob < alpha <= peak else 'reproduces', 'labels bin threshold order',
        'Заданная B против выбора самой частой позиции после просмотра')
    for idx, val in enumerate((full,crop)):
        missing('P'+str(27+idx), ['CV до ограничения области, %','CV после ограничения области, %'][idx],
                val, 'crop', 'Нет раздельных числителей, знаменателей и весов')
    check('P.max', 'Хвост максимума трёх категорий', peak, 'labels bin', 'Multinomial(n,1/3,1/3,1/3)')
    check('P.global', 'Точный общий тест Пирсона', omnibus, 'labels bin', 'Хвост по сумме квадратов частот')
    mass = binomial(n,p)
    check('P.two', 'Двустороннее p по вероятности исходов',
          sum(w for w in mass if w <= mass[count(b)]), 'labels bin', 'Сумма масс ≤ массе наблюдения')
    check('P.flip', 'Если B на единицу меньше', tail(n,b-1,p), 'labels bin', 'Сценарий при неизменном n')
    for tests in (1,2,3):
        cut = critical(n,p,alpha/tests)
        for name, value in [('exact',prob),('quoted',headline)]:
            check(f'P.bonf.{tests}.{name}', 'Бонферрони', min(1,tests*value),
                  'labels bin multiplicity', f'Сценарий m={tests}, фактическое семейство неизвестно')
        check(f'P.cut.{tests}', 'Минимум B для отклонения', cut, 'labels bin threshold',
              f'Верхний хвост ≤ α/{tests}')
        check(f'P.size.{tests}', 'Размер теста для одной позиции', tail(n,cut,p),
              'labels bin threshold', f'Условный уровень при α/{tests}')
        for alt in [F(1,2),F(2,3)]:
            check(f'P.power.{tests}.{alt}', 'Условная мощность', tail(n,cut,alt),
                  'labels bin threshold', f'Сценарий независимых выборов, p1={alt}, α/{tests}')
    exact, partial, miss, total = v['matches']
    match, denom, absent = v['ref']
    compare('U01', 'Всего параметров', total, exact+partial+miss, 0, 'matches', 'Сумма категорий')
    compare('U02', 'Доля точных', match/denom, exact/total, 1, 'matches ref',
            'Согласие сводок, не проверка разметки')
    add('U03', 'Счёт при пересмотре эталона', f'{match}/{denom}',
        f'≤{fmt(match-absent)}/{fmt(denom)}', 'depends_on_choice', 'ref matches reveal',
        'Верхняя граница при исключении неподкреплённых совпадений из числителя')
    check('U.drop', 'Если убрать те же позиции и из знаменателя', (match-absent)/(denom-absent),
          'ref', 'Верхняя граница при исключении только этих позиций')
    missing('U04', 'Значимость совпадений', 'не задана', 'matches ref reveal',
            'Нет нулевой модели, зависимости параметров и независимого оценивания')
    _, low, high, mean, sd = v['control']
    score, z, neg, single, fragment = v['score']
    compare('U05', 'Стандартизованное отклонение', z, (score-mean)/sd, 3,
            'control score', 'Подстановка опубликованного SD. Это не p')
    compare('U06', 'Сокращённая оценка', v['rounded'][0], score, 2,
            'score rounded', 'Округление полной оценки')
    for key, label, ok, result in [
        ('U07','Полная оценка внутри диапазона',low<=score<=high,score-high),
        ('U08','Выше максимума отрицательного контроля',score>neg,score-neg)]:
        add(key,label,'да',fmt(result),'reproduces' if ok else 'does_not','control score range',
            'Разность с соответствующим максимумом')
    missing('U09','Первичные оценки модели',', '.join(map(fmt,[score,fragment,neg,single])),
            'score','В сводке только готовые оценки')
    check('U.crop','Фрагмент минус максимум',fragment-high,'control score',
          'Разность по напечатанным числам')
    check('U.delta','Фрагмент минус полная оценка', fragment-score,'score',
          'Разные представления, не независимые повторы')
    check('U.neg','Полная оценка минус отдельная отрицательная',score-single,'score',
          'Только разность оценок')
    s1, s0, mid, rem, _ = moments(v['control'])
    eps = 0.00005
    safe_s1, _, _, _, safe_mid = moments(v['control'],eps)
    feasible = low <= mid-sqrt(rem/2) and mid+sqrt(rem/2) <= high
    reject = safe_s1 > float(sd)+eps
    add('U10','Совместимость SD с диапазоном и средним',sd,
        f'min(n−1)={fmt(s1)}, min(n)={fmt(s0)}',
        'depends_on_choice' if feasible and reject else 'no_data','control',
        'Условие одного невзвешенного набора. В отчёте SD обозначено как population (делитель n)')
    check('U.min','Нижняя граница SD с делителем n−1',safe_s1,'control',
          'Консервативная граница с округлением ±0.00005')
    check('U.rem','Остаток суммы квадратов при делителе n',rem,'control',
          'Сверх минимума при фиксированных крайних значениях и среднем')
    check('U.mid','Верхняя граница для любого внутреннего значения',safe_mid,
          'control','Невзвешенный SD с делителем n, округление ±0.00005')
    if safe_mid < float(score)-eps < float(score)+eps < float(high)-eps:
        check('U.above','Число контролей выше полной оценки',1,'control score',
              'Условное следствие границы, только при делителе n и общей группе')
    missing('U11','Пересчёт среднего и SD из отдельных значений',
            f'{fmt(mean)}, {fmt(sd)}','control','Есть лишь сводка. Совместимость не подтверждает значения')
    missing('U12','Качество классификации','не установлено','control range score',
            'Нет размеченной таблицы ошибок, порога и числа отрицательных контролей')
    for key, group in [('U13','archive'),('U14','transcripts')]:
        *parts, stated = v[group]
        compare(key, 'Документы по префиксам' if group=='archive' else 'Файлы по типам',
                stated, sum(parts), 0, group,'Сумма по квитанции, без пересчёта файлов')
    base, extra, old, new, before, after = v['versions']
    for key, label, value in [('cards','Документы минус сумма карточек README',v['archive'][-1]-base-extra),
                              ('summaries','Разница числа сводок',new-old),
                              ('transcripts','Разница счётчиков транскриптов',after-before)]:
        check('U.'+key,label,value,'versions archive transcripts',
              'Разные единицы или охват. Это не оценка числа пропусков')
    link('P01–P10, P26','Сводка выборов → доли, ранги и условные хвосты',
         'Нет матрицы прогонов, независимость и исходный тест не установлены',
         'status_b labels share bin batch cv a_c order method multiplicity')
    link('P11–P19, P27–P28','Сводные метрики → разности и сверка порядка',
         'Нет таблиц ошибок, парных моментов, групповых сумм и правил исключений',
         'crop metric scope detector other corr')
    link('P20–P25','Сводка публикации → граница проверяемости',
         'Нет знаменателей частот и первичных исходов', 'report threshold cv claim outcome')
    link('U01–U04','Сводка совпадений → сумма и границы',
         'Нет слепого эталона и распределения при случайном совпадении',
         'status_u matches ref reveal')
    link('U05–U12','Контрольная сводка → z, диапазон и ограничения моментов',
         'Нет конвенции SD и агрегатов качества классификации',
         'status_u control score rounded range')
    link('U13–U14','Сводка учёта → суммы',
         'Единицы README и счётчиков не отождествлены', 'archive transcripts versions')
    return {
        'results.tsv': table('id показатель заявлено пересчёт verdict evidence оговорка входы источники',claims),
        'diagnostics.tsv': table('id показатель значение evidence условие входы источники',checks),
        'chain.tsv': table('id цепочка предел входы источники',chain),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True, help='Каталог для таблиц')
    out = parser.parse_args().out
    out.mkdir(exist_ok=True,parents=True)
    for filename, body in build().items():
        (out/filename).write_bytes(body.encode('utf8'))


if __name__ == '__main__':
    main()
