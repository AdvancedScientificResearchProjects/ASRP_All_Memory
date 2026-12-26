# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Пересчёт без сети, Git и сторонних библиотек. Python 3.10+."""
import argparse
import csv
import sys
from collections import Counter
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path
from statistics import correlation, mean, median, stdev

HERE = Path(__file__).resolve().parent
GROUPS = ("0", "17", "19", "21")
RANGES = {"O":"2-973","W":"2-399","M":"2-399","L":"11-10130",
          "D1":"21-358","D2":"15-328"}


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def numbers():
    rows = read("numbers.tsv")
    for q in rows:
        for k in ("O","W","M","L","D"):
            q[k] = (float(q[k]) if k=="O" else int(q[k])) if q[k] else None
    for key in ("o_line","l_line","w_line"):
        ids = [q[key] for q in rows if q[key]]
        if len(set(ids)) != len(ids):
            raise ValueError(key)
    if [int(q["o_line"]) for q in rows] != list(range(2, len(rows)+2)):
        raise ValueError("Нарушен порядок O")
    return rows


def ranks(values):
    # Средние ранги совпадающих значений.
    counts = Counter(values)
    pos, lookup = 0, {}
    for x in sorted(counts):
        lookup[x] = pos + (counts[x]+1)/2
        pos += counts[x]
    return [lookup[x] for x in values]


def rho(rows, x, y):
    return correlation(ranks([q[x] for q in rows]), ranks([q[y] for q in rows]))


def pairs(data, x, y, z=None):
    return [q for q in data if q[x] is not None and q[y] is not None
            and (not z or q["class"]==z)]


def assign(data, side="left"):
    """Альтернативные метки. Заполненные значения не становятся наблюдениями."""
    out = []
    for i, q in enumerate(data):
        if q["l_line"]:
            out.append(q)
            continue
        neighbors = [data[j] for j in (i-1,i+1) if 0 <= j < len(data)]
        if not all(r["l_line"] for r in neighbors) or len({r["block"] for r in neighbors})!=1:
            raise ValueError(q["o_line"])
        block = neighbors[0]["block"]
        group = q["d_group"] or neighbors[0 if side=="left" else -1]["group"]
        z = "A" if q["W"] is not None else "C" if block=="1" else "B"
        out.append(dict(q, group=group, block=block, **{"class":z}))
    return out


def percent(x, y):
    return (x-y)*100/y


def summaries(data):
    stats = {}
    for g in GROUPS:
        rows = [q for q in data if q["group"]==g]
        vals = [q["L"] for q in rows if q["L"] is not None]
        w = [q for q in rows if q["W"] is not None]
        counts = [q["W"] for q in w]
        stats["L.rows",g] = sum(bool(q["l_line"]) for q in rows)
        stats["L.n",g] = len(vals)
        stats["L.median",g] = median(vals)
        stats["W.n",g] = len(w)
        stats["W.mean",g] = mean(counts)
        stats["W.median",g] = median(counts)
        for block in ("2","3"):
            stats["W.block"+block,g] = mean(q["W"] for q in w if q["block"]==block)
        for z in ("A","B"):
            stats["O."+z,g] = mean(q["O"] for q in rows if q["class"]==z)
        for k, base in [("W","W.mean"),("L","L.median")]:
            stats[k+".pct",g] = percent(stats[base,g], stats[base,"0"])
    for k, base in [("W","W.mean"),("L","L.median"),("O.A","O.A"),("O.B","O.B")]:
        stats[k+".order","-"] = ">".join(sorted(GROUPS,key=lambda g: -stats[base,g]))
    return stats


def direct(data):
    out = summaries(data)
    out["L.rows","-"] = sum(bool(q["l_line"]) for q in data)
    for metric, x, y, z in [("WO","W","O",None),("OL.A","O","L","A"),
                            ("WL","W","L",None),("OL.B","O","L","B")]:
        p = pairs(data,x,y,z)
        out[metric+".n","-"] = len(p)
        out[metric+".rho","-"] = rho(p,x,y)
    for run in ("1","2"):
        prefix = "D"+run+"."
        for g in (*GROUPS,"pool"):
            subset = [q for q in data if q["run"]==run and
                      (q["d_group"]!="0" if g=="pool" else q["d_group"]==g)]
            values = [q["D"] for q in subset]
            for name, fn in [("n",len),("mean",mean),("median",median),
                             ("min",min),("max",max),("sd",stdev)]:
                out[prefix+name,g] = fn(values)
            for k, size in (("k1",3),("k2",4),("k3",3)):
                for code in range(size):
                    out[f"{prefix}{k}.{code}",g] = sum(q[k]==str(code) for q in subset)
        out[prefix+"diff","pool"] = out[prefix+"mean","pool"]-out[prefix+"mean","0"]
    return out


def matches(x, stated):
    if isinstance(x, str):
        return x == stated
    target = Decimal(stated)
    return Decimal(str(x)).quantize(target, rounding=ROUND_HALF_EVEN) == target


def fmt(x):
    return f"{x:.9f}".rstrip("0").rstrip(".") if isinstance(x, float) else str(x)


def results(data):
    sources = {s["id"]:s for s in read("sources.tsv")}
    strict = direct(data)
    left, right = [summaries(assign(data, side)) for side in ("left","right")]
    yield ("metric","group","published","exact_keys","left","right","verdict",
           "exact_match","left_match","right_match","any_primary_match","data","citation","commit")
    for claim in read("claims.tsv"):
        k,g,s = (claim[t] for t in ("metric","group","published"))
        x = strict[k,g]
        conditional = k.startswith(("W.","O."))
        a,b = (left[k,g],right[k,g]) if conditional else (None,None)
        if conditional:
            status = "depends_on_choice"
        else:
            status = "reproduces" if matches(x,s) else "does_not"
        if k.startswith("D"):
            ids = [k[:2]]
        elif conditional:
            ids = ["O","W","L","D2"]
        else:
            ids = list(k.split(".")[0])
        refs = [sources[i] for i in claim["source"].split("+")]
        cite = " | ".join(t["path"]+":"+claim["line"] for t in refs)
        yield (k,g,s,fmt(x),fmt(a) if conditional else "",fmt(b) if conditional else "",
               status,int(matches(x,s)),int(matches(a,s)) if conditional else "",
               int(matches(b,s)) if conditional else "",
               int(matches(x,s) or (conditional and (matches(a,s) or matches(b,s)))),
               " ".join(i+":"+RANGES[i] for i in ids),cite,refs[0]["commit"])


def dependence(data):
    yield ("pair","subset","n","rho","median_L_minus_D","MAE","positive","identical")
    for x,y,cls in [("W","M",None),("W","O",None),("W","L","A"),("O","L","A"),
                    ("O","L","B"),("D","L",None)]:
        p = pairs(data,x,y,cls)
        scopes = [("all",p)]
        if x=="D":
            scopes.extend(("D"+s,[q for q in p if q["run"]==s]) for s in ("1","2"))
        if x=="W" and y=="O":
            scopes.append(("L_present", [q for q in p if q["L"] is not None]))
        if x!="D" and y!="M":
            scopes.extend(("g"+g,[q for q in p if q["group"]==g]) for g in GROUPS)
        for tag, sub in scopes:
            extra = [""]*4
            if x=="D" or y=="M":
                dif = [q[y]-q[x] for q in sub]
                extra = [fmt(median(dif)) if x=="D" else "",fmt(mean(map(abs,dif))),
                         sum(d>0 for d in dif),dif.count(0)]
            yield (x+y+("."+cls if cls else ""),tag,len(sub),fmt(rho(sub,x,y)),*extra)


def standardized(rows, pooled):
    # В каждом классе сумма весов равна его общей численности во всех группах.
    counts = Counter(q["class"] for q in rows)
    half = Fraction(sum(pooled.values()),2)
    cumulative = Fraction(0)
    central = []
    for q in sorted(rows,key=lambda q:q["L"]):
        z = q["class"]
        cumulative += Fraction(pooled[z],counts[z])
        if cumulative >= half:
            central.append(q["L"])
        if cumulative > half:
            return mean(central)
    raise ValueError("Недостаточно строк")


def mix(data):
    yield ("class","group","n","median_L","pct_vs_0","common_mix_median","common_mix_pct_vs_0")
    for z in ("ABC","A","B","C","AB"):
        valid = [q for q in data if q["L"] is not None and q["class"] in z]
        pooled = Counter(q["class"] for q in valid)
        for g in GROUPS:
            subset = [q for q in valid if q["group"]==g]
            raw = median(q["L"] for q in subset)
            weighted = standardized(subset,pooled)
            if g=="0":
                base, ref = raw, weighted
            yield (z,g,len(subset),fmt(raw),fmt(percent(raw,base)),fmt(weighted),
                   fmt(percent(weighted,ref)))


def coverage(data):
    yield ("subset","n","L_rows","L_values","D1","D2","D_and_L_values","W_and_L_values")
    scenario = assign(data)
    for z in ("all","A","B","C"):
        sub = [q for q in scenario if z=="all" or q["class"]==z]
        yield (z,len(sub),sum(bool(q["l_line"]) for q in sub),
               sum(q["L"] is not None for q in sub),sum(q["run"]=="1" for q in sub),
               sum(q["run"]=="2" for q in sub),len(pairs(sub,"D","L")),len(pairs(sub,"W","L")))


def sensitivity(data):
    # Перебор по одной строке без L. Никакая строка не удаляется из основного расчёта.
    yield ("side","group","n_B","mean_O","missing_L_rows","single_omissions_matching_O_line")
    expected = {q["group"]:q["published"] for q in read("claims.tsv") if q["metric"]=="O.B"}
    for side in ("left","right"):
        scenario = assign(data,side)
        for g in GROUPS:
            rows = [q for q in scenario if q["class"]=="B" and q["group"]==g]
            missing = [q for q in rows if not q["l_line"]]
            hits = []
            for q in missing:
                value = mean(t["O"] for t in rows if t is not q)
                if matches(value,expected[g]):
                    hits.append(q["o_line"]+"="+fmt(value))
            yield (side,g,len(rows),fmt(mean(q["O"] for q in rows)),len(missing)," ".join(hits))


def audit(out=None):
    data = numbers()
    jobs = {"results":results,"dependence":dependence,"mix":mix,"sensitivity":sensitivity,
            "coverage":coverage}
    if out is None:
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(results(data))
        return
    out.mkdir(parents=True,exist_ok=True)
    for name, fn in jobs.items():
        with (out/(name+".tsv")).open("w",encoding="utf-8",newline="") as f:
            csv.writer(f,delimiter="\t",lineterminator="\n").writerows(fn(data))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,help="каталог для всех TSV")
    audit(parser.parse_args().out)
