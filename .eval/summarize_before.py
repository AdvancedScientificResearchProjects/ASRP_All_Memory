#!/usr/bin/env python3
"""Reproduce the 52-question 'before' summary from cached traces (base2-haiku, base2-synth-haiku, base-depth-haiku)
judged against the current golden set. Writes .eval/results/before-52-haiku.json. Needs the traces in
~/.cache/asrp-memory-eval/ (local only)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import run_eval as R
gold = json.loads(R.GOLD.read_text())
src = {"core": "base2-haiku", "S": "base2-synth-haiku", "D": "base-depth-haiku"}
rs = []
for g in gold:
    lab = src.get(g["id"][0], src["core"])
    for k in range(3):
        it = dict(g, rep=k)
        if (R.OUT / lab / f"{R.tag(it)}.jsonl").exists():
            rs.append(R.score(it, R.OUT / lab))
n = len(rs)
out = {"label": "before-52-haiku", "model": "haiku", "n": n, "reps": 3,
       "sources": src, "base_commits": {"core+synth": "78fc452", "depth": "69a1472"},
       "correct": round(sum(r["correct"] for r in rs) / n, 3), "false_claims": round(sum(r["false"] for r in rs) / n, 3),
       "canon_cite": round(sum(r["canon_cite"] for r in rs) / n, 3),
       "avg_files_read": round(sum(r["files_read"] for r in rs) / n, 2), "avg_tool_calls": round(sum(r["tool_calls"] for r in rs) / n, 2)}
(Path(__file__).parent / "results" / "before-52-haiku.json").write_text(json.dumps(out, indent=1))
print(out)
