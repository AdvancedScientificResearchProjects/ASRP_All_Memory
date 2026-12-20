#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""seed_usage — turn eval runs into brain/usage/log.jsonl lines (ADR-0005 D2: «засеять журнал прогонами eval»).

    python3 tools/seed_usage.py .eval/results/v2-w20-haiku.json [...more results] [--write]

For every graded answer: nodes = neurons whose page or facts file the agent read; helpful = the same nodes when
the answer was judged correct (else empty). Idempotent: lines are keyed by (label, question, rep).
"""
import json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def main(args):
    write = "--write" in args
    files = [a for a in args if a != "--write"]
    ents = yaml.safe_load((ROOT / "brain/entities.yaml").read_text())
    by_path = {}
    for e in ents:
        by_path[f"brain/facts/{e['id']}.yaml"] = e["id"]
        if e.get("home"):
            by_path[e["home"]] = e["id"]
    log = ROOT / "brain/usage/log.jsonl"
    have = set()
    if log.exists():
        for l in log.read_text().splitlines():
            try:
                have.add(json.loads(l).get("key"))
            except json.JSONDecodeError:
                pass
    new = []
    for f in files:
        d = json.loads(Path(f).read_text())
        for r in d["rows"]:
            key = f"{d['label']}:{r['id']}:{r.get('rep', 0)}"
            if key in have:
                continue
            nodes = sorted({by_path[p] for p in r.get("files", []) if p in by_path})
            if not nodes:
                continue
            new.append({"ts": "2026-11-20", "key": key, "task": f"eval {r['id']}: {r.get('topic', '')}",
                        "nodes": nodes, "helpful": nodes if r.get("correct") else []})
    print(f"{len(new)} new usage lines")
    if write and new:
        log.parent.mkdir(exist_ok=True)
        with log.open("a") as fh:
            for u in new:
                fh.write(json.dumps(u, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
