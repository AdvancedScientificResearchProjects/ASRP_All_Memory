#!/usr/bin/env python3
"""weave — find weak synapses by script (ADR-0005 D2 «поиск связей: явные ссылки, общие люди/термины»).

    python3 tools/weave.py [--main ~/Projects/asrp/asrp.memory] [--ext ~/.cache/asrp-memory-v2/ext] [--write]

Reads every readable text file of the coverage registry (no sensitive/out-of-scope files), finds mentions of
neurons (id, name, aliases; short ALLCAPS aliases case-sensitive as whole words), and for each pair of neurons
mentioned in the same file counts co-mentions. Pairs that co-occur in >= MIN_FILES files and are not already
linked become weak links of kind `co-mention` (or `shared-person` when one side is a person), weight from a
normalised PMI, evidence = up to 3 files with line numbers. Existing weak links found by other means are kept;
script-found links are replaced on each run (idempotent). Never writes strong links.
"""
import argparse, math, re, sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
MIN_FILES, MAX_PER_NODE = 3, 12
SKIP_FILE = re.compile(r"(^|/)(node_modules|vendor|dist|build|\.venv|__pycache__)/|\.(min\.js|lock)$|package-lock")


def patterns(ents):
    pats = []
    for e in ents:
        names = {e["id"].replace("-", " ")} if len(e["id"]) >= 6 else set()
        names |= {str(n) for n in [e.get("name"), e.get("name_ru")] + list(e.get("aliases") or []) if n}
        for n in names:
            n = n.strip()
            if re.fullmatch(r"[A-Z0-9][A-Z0-9\.\-]{1,6}", n):
                pats.append((re.compile(rf"(?<![\w-]){re.escape(n)}(?![\w-])"), e["id"]))
            elif len(n) >= 6 and not re.match(r"^(Course dossier|Patent dossier)", n):
                pats.append((re.compile(re.escape(n), re.I), e["id"]))
    return pats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default=str(Path.home() / "Projects/asrp/asrp.memory"))
    ap.add_argument("--ext", default=str(Path.home() / ".cache/asrp-memory-v2/ext"))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    ents = yaml.safe_load((ROOT / "entities.yaml").read_text())
    kind = {e["id"]: e.get("kind") for e in ents}
    pats = patterns(ents)
    reg = Path.home() / ".cache/asrp-memory-v2/coverage-files.tsv"
    files_of = defaultdict(set); where = defaultdict(list); nfiles = 0
    for line in reg.read_text().splitlines()[1:]:
        src, path, size, cls = line.split("\t")
        if cls not in ("text", "cited") or int(size) > 400_000 or SKIP_FILE.search(path):
            continue
        if not path.endswith((".md", ".txt", ".yaml", ".yml", ".json", ".tex", ".html", ".csv", ".rst")):
            continue
        base = Path(a.ext) / src[4:] if src.startswith("ext/") else Path(a.main) / src
        try:
            t = (base / path).read_text(errors="ignore")
        except OSError:
            continue
        nfiles += 1
        rel = f"{src}/{path}"
        found = {}
        for rx, eid in pats:
            m = rx.search(t)
            if m and eid not in found:
                found[eid] = t.count("\n", 0, m.start()) + 1
        for eid, ln in found.items():
            files_of[eid].add(rel); where[(eid, rel)].append(ln)
    strong = yaml.safe_load((ROOT / "links/strong.yaml").read_text()) or []
    linked = {frozenset((l["from"], l["to"])) for l in strong}
    pair_files = defaultdict(list)
    by_file = defaultdict(list)
    for eid, fs in files_of.items():
        for f in fs:
            by_file[f].append(eid)
    for f, ids in by_file.items():
        if len(ids) > 40:      # index/listing files mention everything — no signal
            continue
        for u, v in combinations(sorted(ids), 2):
            pair_files[(u, v)].append(f)
    cand = []
    for (u, v), fs in pair_files.items():
        if len(fs) < MIN_FILES or frozenset((u, v)) in linked:
            continue
        pu, pv, puv = len(files_of[u]) / nfiles, len(files_of[v]) / nfiles, len(fs) / nfiles
        npmi = math.log(puv / (pu * pv)) / -math.log(puv)
        if npmi <= 0.15:
            continue
        k = "shared-person" if "person" in (kind.get(u), kind.get(v)) else "co-mention"
        ev = [f"{f}:{where[(u, f)][0]}" for f in sorted(fs)[:3]]
        cand.append({"from": u, "to": v, "kind": k, "weight": round(min(0.6, 0.15 + 0.45 * npmi), 3),
                     "confidence": "low" if len(fs) < 6 else "medium",
                     "why": f"mentioned together in {len(fs)} source files (npmi {npmi:.2f})",
                     "evidence": ev, "found_by": "script:weave", "found_at": "2026-11-20"})
    deg = defaultdict(int); keep = []
    for l in sorted(cand, key=lambda l: -l["weight"]):
        if deg[l["from"]] < MAX_PER_NODE and deg[l["to"]] < MAX_PER_NODE:
            keep.append(l); deg[l["from"]] += 1; deg[l["to"]] += 1
    print(f"files scanned {nfiles}, neurons mentioned {len(files_of)}, candidate pairs {len(cand)}, kept {len(keep)}")
    for l in keep[:15]:
        print(f"  {l['weight']:.2f} {l['from']} ~ {l['to']} ({l['why']})")
    if a.write:
        p = ROOT / "links/weak.yaml"
        old = [l for l in (yaml.safe_load(p.read_text()) or [] if p.exists() else []) if l.get("found_by") != "script:weave"]
        p.write_text("# Weak synapses — hypotheses, never facts (schema/README.md §4). Weights: tools/learn.py.\n"
                     + yaml.safe_dump(old + keep, allow_unicode=True, sort_keys=False, width=120))


if __name__ == "__main__":
    sys.exit(main())
