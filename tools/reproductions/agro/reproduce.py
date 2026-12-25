# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Арифметический аудит опубликованных агрегатов. Python 3.9+, без сети."""
import argparse
import csv
import hashlib
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).resolve().parent
SHA = "739c269cbdd5aeaa1014d0cd55db9d33f5e16b08"
R = "reports/2026-06-16_llm-blind-photo/report_en.md"
M = "reports/2026-07-02_microscopy-cell-structure/report_en.md"
P = "reports/2026-07-03_pattern-embedding-analysis/report_en.md"
F = P.rsplit("/", 1)[0] + "/data/per_frame_metrics.json"
B = M.rsplit("/", 1)[0] + "/blind_key.tsv"
K = "results/llm_blind/KEY.json"
V = "results/llm_blind/runs.json"
DIGEST = {
    "blind": "80c9c9f8c6bc21913a18ba0f9a7923a6f99a1c58d4a90b7280b11ff46df2d5a0",
    "frames": "5eef567ad10b118072e0a8e8935249dbc153500a92582d9a7df2d4e1f2b718a3",
    "key": "195d17f7903912b26774911bb2df9d8a7fe9a345bdbfa2f9ce83903ac71ef733",
    "runs": "b8553405523b536709d2615652075ae2b1b86a69fa39a108db573daf1181f19d",
}
METRICS = ("area", "density", "coherence")
CLAIMS = {
    # Строка, медианы C и T, изменение в %, p, дельта Клиффа.
    "area": (55, "0.094", "0.146", "55", "0.028", "0.38"),
    "density": (56, "7.5", "11.4", "51", "0.002", "0.54"),
    "coherence": (57, "0.569", "0.606", "6.4", "0.003", "0.52"),
}


def read(name):
    raw = (HERE / (name + ".tsv")).read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(raw).hexdigest() != DIGEST[name]:
        raise ValueError("Изменился вход " + name)
    return [{k: float(v) if k in METRICS else int(v) for k, v in row.items()}
            for row in csv.DictReader(raw.decode("utf-8").splitlines(), delimiter="\t")]


def mwu(t, c):
    """U для T, двусторонняя нормальная аппроксимация с поправками."""
    n, m = len(t), len(c)
    total = n + m
    u = sum((x > y) + 0.5 * (x == y) for x in t for y in c)
    ties = sum(k**3 - k for k in Counter(t + c).values())
    var = n*m/12 * (total + 1 - ties/(total*(total-1)))
    distance = max(0, abs(u - n*m/2) - 0.5)
    p = math.erfc(distance / math.sqrt(2*var)) if var else 1.0
    return u, p, 2*u/(n*m) - 1


def exact_p(t, c):
    """Перебор распределения суммы удвоенных средних рангов через счётчики."""
    n = len(t)
    ranks = {}
    below = 0
    for x, k in sorted(Counter(t + c).items()):
        ranks[x] = 2*below + k + 1
        below += k
    center = n * (len(t + c) + 1)
    dist = abs(sum(ranks[x] for x in t) - center)
    ways = [Counter() for _ in range(n + 1)]
    ways[0][0] = 1
    for x in t + c:
        for j in range(n, 0, -1):
            ways[j].update({s + ranks[x]: count for s, count in ways[j-1].items()})
    return (sum(k for s, k in ways[n].items() if abs(s - center) >= dist)
            / math.comb(len(t + c), n))


def holm(ps):
    out = {}
    prev = 0
    for i, key in enumerate(sorted(ps, key=ps.get)):
        prev = min(1, max(prev, (len(ps)-i)*ps[key]))
        out[key] = prev
    return out


def counts(rows, unique):
    seen = {}
    for row in rows:
        key = row["same_blob" if unique else "line"]
        if seen.setdefault(key, row["group"]) != row["group"]:
            raise ValueError("Разные классы у одного объекта")
    return tuple(list(seen.values()).count(k) for k in (0, 1))


def votes(runs, key):
    return sum(x["winner"] == key[x["orientation"]] for x in runs)


def tail(k, n):
    return sum(math.comb(n, i) for i in range(k, n + 1)) / 2**n


def samples(frames, metric):
    return tuple([x[metric] for x in frames if x["group"] == g] for g in (1, 0))


def matches(value, claim):
    return format(value, "." + str(len(claim.partition(".")[2])) + "f") == claim


def fmt(x):
    return format(x, ".12g") if isinstance(x, float) else str(x)


def possible_hits(n, percent):
    return [k for k in range(n+1) if matches(100*k/n, percent)]


def possible_ba(sizes, folds, printed):
    # Среднее balanced accuracy по блокам при равном весе каждого блока.
    sums = {Fraction(0)}
    for size in sizes:
        for i in range(folds):
            den = size//folds + (i < size % folds)
            sums = {s + Fraction(j, 2*folds*den) for s in sums for j in range(den+1)}
    return sorted(str(q) for q in sums if matches(float(q), printed))


def audit():
    results, checks, sensitivity = [], [], []

    def row(name, claim, value, ref, source, note="", verdict=None):
        if value is None:
            verdict = "no_data"
        elif verdict is None:
            ok = value == claim if isinstance(value, str) else matches(value, claim)
            verdict = "reproduces" if ok else "does_not"
        results.append((name, claim, "NA" if value is None else fmt(value), verdict,
                        "LEVEL_U" if value is None else "LEVEL_F", ref, source, SHA, note))

    def check(name, value, ref, assumption):
        checks.append((name, fmt(value), ref, SHA, "LEVEL_F", assumption))

    runs = read("runs")
    key = {x["orientation"]: x["side"] for x in read("key")}
    for g, label, claim, line in [(0, "A", "5/5", 80), (1, "B", "5/5", 81),
                                  (None, "total", "10/10", 82)]:
        sub = [x for x in runs if g is None or x["orientation"] == g]
        hits = votes(sub, key)
        row("radish."+label, claim, f"{hits}/{len(sub)}", f"{R}:{line}",
            f"{V}:20-29 | {K}:7-8", "Один кадр")
    row("radish.confidence", "67", mean(x["confidence"] for x in runs),
        R+":84", V+":20-29", "Средняя самооценка модели из 100")
    nominal = tail(votes(runs, key), len(runs))
    for ref, target in [(R+":104", "0.001"), (V+":36", "0.00098")]:
        row("radish.p."+target, target, nominal, ref, f"{V}:20-29 | {K}:7-8",
            "Односторонняя номинальная вероятность при независимости. Повторы зависимы")
    row("radish.pixel", "нет подтверждения", None, R+":102", "—", "Нет парных чисел")
    blind = read("blind")
    raw, unique = counts(blind, False), counts(blind, True)
    src = f"{B}:2-10 | {M}:57"
    check("blind.rows.C/T", "%s/%s" % raw, src, "Без объединения одинаковых Git-объектов")
    row("blind.unique.C/T", "3/5", "%s/%s" % unique, M+":64", src, "По SHA объектов")
    row("blind.unique.total", "8", sum(unique), M+":6", src)
    for line, name, cval, tval in [(25, "ExG", "12.2", "16.6"),
                                   (26, "green_fraction", "0.12", "0.20"),
                                   (27, "rank", "5.17", "4.10")]:
        for group, value in zip("CT", (cval, tval)):
            row("blind."+name+"."+group, value, None, f"{M}:{line}", B+":2-10",
                "Есть метки, нет оценок")
        check(name+".T-C", float(tval)-float(cval), f"{M}:{line}", "Только разность напечатанных чисел")
    row("blind.structure", "3 прохода, различий не отмечено", None, M+":37", B+":2-10", "Нет голосов")
    row("blind.circularity_pct", "+1…3", None, M+":38", "—", "Нет значений по кадрам")
    for sizes, label in [(raw, "rows"), (unique, "unique")]:
        n = sum(sizes)
        # При полном ранжировании без ничьих сумма рангов за проход равна n(n+1)/2.
        sets = [[j for j in range(4*k, 4*k*n+1) if matches(j/(4*k), v)]
                for k, v in zip(sizes, ("5.17", "4.10"))]
        pairs = [f"{i}+{j}" for i in sets[0] for j in sets[1] if i+j == 4*n*(n+1)//2]
        check("rank.sums."+label, ",".join(pairs) or "∅", M+":27 | "+src,
              "Полные целые ранги без ничьих, 4 прохода, средние C и T")
    frames = read("frames")
    fsrc = F+":3-318"
    t, c = samples(frames, "area")
    for group, claim, n in [("C", "34", len(c)), ("T", "18", len(t)), ("total", "52", len(t+c))]:
        row("frames."+group, claim, n, P+":24", fsrc)
    ps = {name: mwu(*samples(frames, name))[1] for name in METRICS}
    adjusted = holm(ps)
    for name in METRICS:
        t, c = samples(frames, name)
        u, p, delta = mwu(t, c)
        mc, mt = median(c), median(t)
        line, *claims = CLAIMS[name]
        values = [mc, mt, 100*(mt/mc-1), p, delta]
        for field, value, claim in zip(("C", "T", "change_pct", "p", "delta"), values, claims):
            row(name+"."+field, claim, value, f"{P}:{line}", fsrc, "Уровень кадров")
        threshold = min(1, len(ps)*p)
        row(name+".bonferroni", "нет" if name == "area" else "да",
            "да" if threshold < 0.05 else "нет", P+":65", fsrc, "p с поправкой < 0.05")
        if (threshold < 0.05) != (adjusted[name] < 0.05):
            row(name+".family_decision", "Bonferroni: нет", "Bonferroni: нет, Holm: да", P+":65", fsrc,
                "Анализ чувствительности аудитора, порог 0.05", "depends_on_choice")
        if name == "coherence":
            common = set(t) & set(c)
            if len(common) != 1 or len(set(t+c)) != len(t+c)-1:
                raise ValueError("Ожидалась одна межгрупповая связка")
            tied = common.pop()
            for direction, sign in [("below", -1), ("above", 1)]:
                split = [x + sign*0.00001 if x == tied else x for x in t]
                check("coherence.tie."+direction, mwu(split, c)[1], F+":139,291",
                      "Возможный порядок единственной равной пары при большей точности")
        omitted = []
        for i, frame in enumerate(frames):
            args = samples(frames[:i]+frames[i+1:], name)
            omitted.append((mwu(*args)[1], frame["line"]))
        sensitivity.append((name, fmt(u), fmt(p), fmt(exact_p(t, c)), fmt(threshold),
                            fmt(adjusted[name]), fmt(min(omitted)[0]), fmt(max(omitted)[0]),
                            sum(q >= 0.05 for q, _ in omitted), len(omitted),
                            ",".join(str(i) for q, i in omitted if q >= 0.05) or "—", fsrc, SHA))
    for i, name, ba, pval in [(42, "logreg", "0.921", "0.001"), (43, "knn", "0.767", "0.001"),
                              (44, "negative", "0.418", "0.79"), (45, "residual", "0.902", "0.001")]:
        ref = f"{P}:{i}"
        row(name+".BA", ba, None, ref, P+":27", "Нет прогнозов и разбиений")
        row(name+".permutation_p", pval, None, ref, P+":27", "Нет перестановочных результатов")
        check(name+".possible_BA", ",".join(possible_ba((len(c), len(t)), 5, ba)) or "∅",
              ref+" | "+P+":27", "Совместимость со средним по 5 стратифицированным блокам")
    for line, name, a, b, pct in [(58, "dimension", "1.234", "1.388", "12.6"),
                                  (59, "lacunarity", "5.82", "4.27", "-26.6")]:
        for label, value in [("C", a), ("T", b), ("change_pct", pct)]:
            row(name+"."+label, value, None, f"{P}:{line}", "—", "Нет значений по кадрам")
        change = 100*(float(b)/float(a)-1)
        check(name+".printed_pct", change, f"{P}:{line}", "Только напечатанные медианы")
        step = 0.5 * 10**(-len(a.split(".")[1]))
        limits = [100*((float(b)+d)/(float(a)-d)-1) for d in (-step, step)]
        check(name+".rounding_bounds_pct", "…".join(map(fmt, limits)), f"{P}:{line}",
              "Границы при округлении обеих медиан до показанного знака")
    for label, value in [("frames.C/T", "8/8"), ("passes", "6"), ("accuracy_pct", "51"),
                         ("complexity", "+4.8"), ("prominence", "+9.8"), ("top", "2/2")]:
        row("panel."+label, value, None, P+(":31" if label in ("frames.C/T", "passes") else ":68"),
            "—", "Нет таблицы оценок")
    for n in (16, 6*16):
        check("panel.hits.of."+str(n), ",".join(map(str, possible_hits(n, "51"))) or "∅",
              P+":31 | "+P+":67-68", "Целые попадания при равном весе и округлении до 51%")
    for label, value in zip("CT", ("0.514", "0.517")):
        row("g_chroma."+label, value, None, P+":71", "—", "Порядок C/T принят по таблице §3.2")
    return results, checks, sensitivity


def write_tsv(file, fields, rows):
    writer = csv.writer(file, delimiter="\t", lineterminator="\n")
    writer.writerow(fields.split())
    writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Каталог для трёх TSV")
    args = parser.parse_args()
    tables = [
        ("results", "metric claimed recomputed verdict evidence claim_ref input_ref commit note"),
        ("checks", "check value ref commit evidence assumption"),
        ("sensitivity", "metric U p_asymptotic p_exact p_bonferroni p_holm loo_min loo_max loo_ge_005 loo_n omitted_lines_ge_005 ref commit"),
    ]
    for (name, header), rows in zip(tables, audit()):
        if args.out is None:
            write_tsv(sys.stdout, header, rows)
            break
        args.out.mkdir(exist_ok=True, parents=True)
        with (args.out / (name+".tsv")).open("w", newline="", encoding="utf-8") as f:
            write_tsv(f, header, rows)


if __name__ == "__main__":
    main()
