#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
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

def _excluded_re():
    """rules/excluded.yaml → one regex over source paths (owner rulings: never in memory)."""
    import yaml as _y
    items = _y.safe_load((Path(__file__).resolve().parent.parent / "rules/excluded.yaml").read_text()) or []
    alts = [re.escape(i["prefix"]) for i in items]
    alts += ["AdvancedScientificResearchProjects/" + re.escape(i["prefix"][4:]) for i in items if i["prefix"].count("/") == 1 and i["prefix"].startswith("ext/")]
    return re.compile(r"(^|/)(" + "|".join(alts) + r")(/|:|\.git|$)")


EXCLUDED = _excluded_re()


ROOT = Path(__file__).resolve().parent.parent
MIN_FILES, MIN_SOURCES, MAX_PER_NODE = 3, 2, 8
EXCLUDE = set()  # client work lives in private/ (ADR-0009); was out of scope by ADR-0005 D5
SKIP_FILE = re.compile(r"(^|/)(node_modules|vendor|dist|build|\.venv|__pycache__|backups)/|\.(min\.js|lock)$|package-lock")


def patterns(ents):
    """→ (caps: [(regex, id)], plain: [(lowercase name, id)])"""
    caps, plain = [], []
    for e in ents:
        names = {e["id"].replace("-", " ")} if len(e["id"]) >= 6 else set()
        names |= {str(n) for n in [e.get("name"), e.get("name_ru")] + list(e.get("aliases") or []) if n}
        for n in names:
            n = n.strip()
            if re.fullmatch(r"[A-Z0-9][A-Z0-9\.\-]{1,6}", n):
                caps.append((re.compile(rf"(?<![\w-]){re.escape(n)}(?![\w-])"), e["id"]))
            elif len(n) >= 6 and not re.match(r"^(Course dossier|Patent dossier)", n):
                plain.append((n.lower(), e["id"]))
    return caps, plain


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default=str(Path.home() / "Projects/asrp/asrp.memory"))
    ap.add_argument("--ext", default=str(Path.home() / ".cache/asrp-memory-v2/ext"))
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    ents = yaml.safe_load((ROOT / "brain/entities.yaml").read_text())
    kind = {e["id"]: e.get("kind") for e in ents}
    caps, plain = patterns(ents)
    reg = Path.home() / ".cache/asrp-memory-v2/coverage-files.tsv"
    files_of = defaultdict(set); where = defaultdict(list); nfiles = 0
    for line in reg.read_text().splitlines()[1:]:
        src, path, size, cls = line.split("\t")
        if cls not in ("text", "cited") or int(size) > 400_000 or SKIP_FILE.search(path) or EXCLUDED.search(f"{src}/{path}"):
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
        low = t.lower()
        for n, eid in plain:
            if eid not in found:
                i = low.find(n)
                if i >= 0:
                    found[eid] = low.count("\n", 0, i) + 1
        for rx, eid in caps:
            if eid not in found:
                m = rx.search(t)
                if m:
                    found[eid] = t.count("\n", 0, m.start()) + 1
        for eid, ln in found.items():
            files_of[eid].add(rel); where[(eid, rel)].append(ln)
    strong = yaml.safe_load((ROOT / "brain/links/strong.yaml").read_text()) or []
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
        if len(fs) < MIN_FILES or frozenset((u, v)) in linked or u in EXCLUDE or v in EXCLUDE:
            continue
        srcs = {f.split("/")[1] if f.startswith("ext/") else "/".join(f.split("/")[:4]) for f in fs}
        if len(srcs) < MIN_SOURCES:
            continue
        pu, pv, puv = len(files_of[u]) / nfiles, len(files_of[v]) / nfiles, len(fs) / nfiles
        npmi = math.log(puv / (pu * pv)) / -math.log(puv)
        if npmi <= 0.15:
            continue
        k = "shared-person" if "person" in (kind.get(u), kind.get(v)) else "co-mention"
        seen_src, ev = set(), []
        for f in sorted(fs):
            sk = f.split("/")[1] if f.startswith("ext/") else "/".join(f.split("/")[:4])
            if sk not in seen_src and len(ev) < 3:
                seen_src.add(sk); ev.append(f"{f}:{where[(u, f)][0]}")
        cand.append({"from": u, "to": v, "kind": k, "weight": round(min(0.6, 0.1 + 0.3 * npmi + 0.05 * min(len(srcs), 4)), 3),
                     "confidence": "low" if len(srcs) < 3 else "medium",
                     "why": f"mentioned together in {len(fs)} files across {len(srcs)} sources (npmi {npmi:.2f})",
                     "evidence": ev, "found_by": "script:weave", "found_at": "2026-11-20"})
    deg = defaultdict(int); keep = []
    for l in sorted(cand, key=lambda l: -l["weight"]):
        if deg[l["from"]] < MAX_PER_NODE and deg[l["to"]] < MAX_PER_NODE:
            keep.append(l); deg[l["from"]] += 1; deg[l["to"]] += 1
    print(f"files scanned {nfiles}, neurons mentioned {len(files_of)}, candidate pairs {len(cand)}, kept {len(keep)}")
    for l in keep[:15]:
        print(f"  {l['weight']:.2f} {l['from']} ~ {l['to']} ({l['why']})")
    if a.write:
        p = ROOT / "brain/links/weak.yaml"
        old = [l for l in (yaml.safe_load(p.read_text()) or [] if p.exists() else []) if l.get("found_by") != "script:weave"]
        p.write_text("# Weak synapses — hypotheses, never facts (rules/schema.md §4). Weights: tools/learn.py.\n"
                     + yaml.safe_dump(old + keep, allow_unicode=True, sort_keys=False, width=120))


if __name__ == "__main__":
    sys.exit(main())
