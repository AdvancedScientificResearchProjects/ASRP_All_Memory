#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""learn — the brain's plasticity: re-weight weak synapses from brain/usage/log.jsonl.

    python3 tools/learn.py            # dry run: print changes + promotion candidates
    python3 tools/learn.py --write    # write brain/links/weak.yaml (+ usage-born links), owner/proposals/promote-links.yaml

Model (ADR-0005 D2):
- every usage line names the neurons that were actually helpful together (`helpful`, fallback `nodes`);
- each co-helpful pair (u, v) is one "firing": weak link weight += lr * (1 - weight)  (Hebbian, saturating);
- every weak link decays toward its floor with half-life HALF_LIFE days since its last firing
  (never deleted: floor = 0.05);
- pairs that co-fired >= MIN_FIRE times and have no link yet become new weak links (kind `usage`);
- weak links that fired >= PROMOTE times are proposed for promotion to strong (verifier / owner accepts);
- strong (curated) links are never changed here.
"""
import argparse, datetime as dt, itertools, json, sys
from collections import defaultdict
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
LR, HALF_LIFE, FLOOR, MIN_FIRE, PROMOTE = 0.15, 60, 0.05, 2, 3


def day(s):
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return dt.date.today()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--write", action="store_true"); a = ap.parse_args()
    weak_p, strong_p = ROOT / "brain/links/weak.yaml", ROOT / "brain/links/strong.yaml"
    weak = yaml.safe_load(weak_p.read_text()) or [] if weak_p.exists() else []
    strong = yaml.safe_load(strong_p.read_text()) or [] if strong_p.exists() else []
    ents = {e["id"] for e in yaml.safe_load((ROOT / "brain/entities.yaml").read_text()) or []}
    strong_pairs = {frozenset((l["from"], l["to"])) for l in strong}
    fires, last = defaultdict(int), {}
    log = ROOT / "brain/usage/log.jsonl"
    for line in (log.read_text().splitlines() if log.exists() else []):
        try:
            u = json.loads(line)
        except json.JSONDecodeError:
            continue
        nodes = sorted({n for n in (u.get("helpful") or u.get("nodes") or []) if n in ents})
        for p in itertools.combinations(nodes, 2):
            k = frozenset(p); fires[k] += 1; last[k] = max(last.get(k, dt.date.min), day(u.get("ts")))
    today, by_pair, changes = dt.date.today(), {}, []
    for l in weak:
        k = frozenset((l["from"], l["to"])); by_pair[k] = l
        w0 = float(l.get("weight", 0.3)); w = w0
        for _ in range(fires.get(k, 0)):
            w += LR * (1 - w)
        ref = last.get(k) or day(l.get("last_fired") or l.get("found_at"))
        w = FLOOR + (w - FLOOR) * 0.5 ** (max(0, (today - ref).days) / HALF_LIFE) if w > FLOOR else w
        l["weight"] = round(w, 3); l["fired"] = int(l.get("fired", 0)) + fires.get(k, 0)
        if k in last:
            l["last_fired"] = str(last[k])
        if abs(w - w0) > 0.005:
            changes.append((l["from"], l["to"], w0, round(w, 3)))
    born = []
    for k, n in fires.items():
        if n >= MIN_FIRE and k not in by_pair and k not in strong_pairs:
            u, v = sorted(k)
            l = {"from": u, "to": v, "kind": "usage", "weight": round(1 - (1 - 0.2) * (1 - LR) ** n, 3),
                 "confidence": "low", "why": f"co-helpful in {n} agent tasks (brain/usage/log.jsonl)", "evidence": [],
                 "found_by": "usage", "found_at": str(today), "fired": n, "last_fired": str(last[k])}
            weak.append(l); born.append(l)
    promote = [l for l in weak if int(l.get("fired", 0)) >= PROMOTE and frozenset((l["from"], l["to"])) not in strong_pairs]
    print(f"weak links: {len(weak)}  re-weighted: {len(changes)}  born from usage: {len(born)}  promotion candidates: {len(promote)}")
    for c in changes[:20]:
        print(f"  {c[0]} ~ {c[1]}: {c[2]} -> {c[3]}")
    if a.write:
        weak_p.parent.mkdir(exist_ok=True)
        weak_p.write_text("# Weak synapses — hypotheses, never facts (rules/schema.md §4). Weights: tools/learn.py.\n"
                          + yaml.safe_dump(weak, allow_unicode=True, sort_keys=False, width=120))
        if promote:
            (ROOT / "owner/proposals").mkdir(parents=True, exist_ok=True)
            (ROOT / "owner/proposals/promote-links.yaml").write_text(
                "# weak -> strong candidates (fired >= %d). Verifier checks evidence, picks a strong `type`.\n" % PROMOTE
                + yaml.safe_dump(promote, allow_unicode=True, sort_keys=False, width=120))


if __name__ == "__main__":
    sys.exit(main())
