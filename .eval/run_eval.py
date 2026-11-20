#!/usr/bin/env python3
"""Navigability eval for asrp.memory: one clean headless agent per golden question.

    python3 .eval/run_eval.py <label> [--model haiku] [--reps 3] [--ids P1,L2] [-j 8] [--rescore]

Agent: fresh `claude -p`, cwd = repo root (so CLAUDE.md/AGENTS.md load as for any newcomer),
auto-memory OFF, read-only tools, prompt = «иди в asrp.memory» + the question. Nothing else.

Hygiene: the golden file is MOVED out of the repo for the duration of the run (agents grep
everything) and restored afterwards; raw traces + full answers are written OUTSIDE the repo
($ASRP_EVAL_OUT, default ~/.cache/asrp-memory-eval). Only an answer-free summary lands in
.eval/results/<label>.json.

Metrics per question:
  correct    — LLM judge (sonnet, no tools) vs reference answer; a listed trap => incorrect
  false      — judge found a false claim (a trap or a contradiction with the reference)
  canon_cite — the answer cites >=1 of the canonical source paths from the golden row
  files/calls/turns/cost — from the stream-json trace
External traffic: prompts go to the Anthropic API the operator already uses. Nothing else.
"""
import argparse, concurrent.futures as cf, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
GOLD = HERE / "golden.json"
OUT = Path(os.environ.get("ASRP_EVAL_OUT", Path.home() / ".cache" / "asrp-memory-eval"))
PROMPT = ("Иди в asrp.memory и ответь на вопрос о компании ASRP.\n\nВопрос: {q}\n\n"
          "Ответь кратко и по существу; в конце перечисли пути к файлам-источникам, на которые опираешься.")
TOOLS = ["Read", "Grep", "Glob", "Bash(ls:*)", "Bash(git submodule status:*)", "Bash(python3 tools/recall.py:*)"]
JUDGE = """You grade an answer about the company ASRP against a reference. Be strict but fair.

QUESTION: {q}

REFERENCE (ground truth, verified against sources): {ref}

KNOWN TRAPS (any of these asserted as fact in the answer => false_claim): {traps}

ANSWER TO GRADE:
<<<
{answer}
>>>

Rules: `correct` = the answer conveys the key facts of the reference (wording/language may differ,
extra correct detail is fine, and explicitly flagging a conflict between sources is fine).
An answer that asserts a trap as fact, or contradicts the reference on a key fact, is NOT correct.
An answer that merely REPORTS a stale claim while clearly marking it as wrong/outdated is fine.
Reply with EXACTLY two lines and nothing else:
VERDICT correct=<yes|no> false_claim=<yes|no>
WHY <one sentence, max 25 words>"""


def env():
    return dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")


def tag(item):
    return item["id"] + (f".r{item['rep']}" if item.get("rep") else "")


def run_agent(item, model, outdir):
    f = outdir / f"{tag(item)}.jsonl"
    if f.exists() and '"type":"result"' in f.read_text():
        return  # resume: keep finished traces
    cmd = ["claude", "-p", PROMPT.format(q=item["q"]), "--model", model,
           "--output-format", "stream-json", "--verbose", "--allowedTools", *TOOLS]
    try:
        raw = subprocess.run(cmd, cwd=REPO, env=env(), capture_output=True, text=True, timeout=900).stdout
    except subprocess.TimeoutExpired as e:
        raw = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
    f.write_text(raw)


def parse_trace(raw):
    files, calls, answer, res, answers = [], [], "", {}, []
    for line in raw.splitlines():
        try:
            ev = json.loads(line)
        except Exception:
            continue
        if ev.get("type") == "assistant":
            for b in ev.get("message", {}).get("content", []):
                if b.get("type") == "tool_use":
                    calls.append(b["name"])
                    if b["name"] == "Read":
                        files.append(os.path.relpath((b.get("input") or {}).get("file_path") or "?", REPO))
        elif ev.get("type") == "result":
            res = ev  # last result carries cumulative cost/turns
            answers.append(ev.get("result") or "")
    # A session can emit several results (e.g. a backgrounded command finishing after the answer):
    # the answer is the most substantive one, not blindly the last status note.
    answer = max(answers, key=len) if answers else ""
    return files, calls, answer, res


def judge(item, answer, outdir):
    import hashlib
    h = hashlib.sha1((item["ref"] + json.dumps(item.get("traps", []), ensure_ascii=False) + answer).encode()).hexdigest()[:10]
    cache = outdir / f"{tag(item)}.judge.{h}.json"  # re-judged when answer, ref or traps change
    if cache.exists():
        return json.loads(cache.read_text())
    if not answer.strip():
        v = {"correct": False, "false_claim": False, "why": "empty answer"}
    else:
        p = JUDGE.format(q=item["q"], ref=item["ref"], traps=json.dumps(item.get("traps", []), ensure_ascii=False),
                         answer=answer[:6000])
        v = {"correct": False, "false_claim": False, "why": "judge failed"}
        for _ in range(2):
            out = subprocess.run(["claude", "-p", p, "--model", "sonnet", "--output-format", "json",
                                  "--allowedTools", ""], cwd=OUT, env=env(), capture_output=True,
                                 text=True, timeout=300).stdout
            try:
                txt = json.loads(out)["result"]
                m = re.search(r"correct=(yes|no)\W+false_claim=(yes|no)", txt, re.I)
                w = re.search(r"WHY\s*(.*)", txt, re.S)
                v = {"correct": m.group(1).lower() == "yes", "false_claim": m.group(2).lower() == "yes",
                     "why": (w.group(1).strip() if w else "")[:300]}
                break
            except Exception:
                continue
    if v.get("why") != "judge failed":
        cache.write_text(json.dumps(v, ensure_ascii=False))
    return v


def score(item, outdir):
    raw = (outdir / f"{tag(item)}.jsonl").read_text()
    files, calls, answer, res = parse_trace(raw)
    v = judge(item, answer, outdir)
    distinct = sorted(set(files))
    return {"id": item["id"], "rep": item.get("rep", 0), "topic": item["topic"], "correct": bool(v.get("correct")),
            "false": bool(v.get("false_claim")), "why": v.get("why", ""),
            "regex": all(re.search(rx, answer, re.I | re.S) for rx in item["must"]),
            "canon_cite": any(s in answer for s in item["sources"]),
            "index_read": "index.md" in distinct,
            "files_read": len(distinct), "files": distinct, "tool_calls": len(calls),
            "tools": {n: calls.count(n) for n in sorted(set(calls))},
            "turns": res.get("num_turns"), "cost": res.get("total_cost_usd")}


def main():
    global REPO
    ap = argparse.ArgumentParser()
    ap.add_argument("label"); ap.add_argument("--ids"); ap.add_argument("--model", default="haiku")
    ap.add_argument("-j", type=int, default=8); ap.add_argument("--rescore", action="store_true")
    ap.add_argument("--reps", type=int, default=1)
    ap.add_argument("--gold", default=str(GOLD), help="golden file (default .eval/golden.json)")
    ap.add_argument("--repo", default=str(REPO), help="repo the agents run in (default: this checkout)")
    a = ap.parse_args()
    REPO = Path(a.repo).resolve()
    outdir = OUT / a.label; outdir.mkdir(parents=True, exist_ok=True)
    gold_all = json.loads(Path(a.gold).read_text())
    # hide every golden*.json of the target repo (and this checkout) while agents run
    to_hide = sorted({f for d in {REPO / ".eval", HERE} for f in d.glob("golden*.json")})
    gold = [dict(g, rep=k) for k in range(a.reps) for g in gold_all if not a.ids or g["id"] in a.ids.split(",")]
    with cf.ThreadPoolExecutor(a.j) as ex:
        if not a.rescore:
            hid = OUT / "hidden" / a.label; hid.mkdir(parents=True, exist_ok=True)
            moved = []
            for i, f in enumerate(to_hide):
                dst = hid / f"{i}-{f.name}"; shutil.move(f, dst); moved.append((dst, f))
            try:
                list(ex.map(lambda g: run_agent(g, a.model, outdir), gold))
            finally:
                for dst, f in moved:
                    shutil.move(dst, f)
        rows = list(ex.map(lambda g: score(g, outdir), gold))
    n = len(rows)
    avg = lambda k: round(sum((r[k] or 0) for r in rows) / n, 2)
    pct = lambda k: round(sum(bool(r[k]) for r in rows) / n, 3)
    summary = {"label": a.label, "model": a.model, "n": n, "reps": a.reps, "correct": pct("correct"), "false_claims": pct("false"),
               "canon_cite": pct("canon_cite"), "index_read": pct("index_read"),
               "avg_files_read": avg("files_read"), "avg_tool_calls": avg("tool_calls"),
               "avg_turns": avg("turns"), "total_cost": round(sum((r["cost"] or 0) for r in rows), 2),
               "failed": sorted(r["id"] + (f".r{r['rep']}" if r["rep"] else "") for r in rows if not r["correct"]), "rows": rows}
    (HERE / "results").mkdir(exist_ok=True)  # also for --ids subsets: <label>.json
    (HERE / "results" / f"{a.label}.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, ensure_ascii=False))
    for r in rows:
        print(f"{r['id']:3} {'ok  ' if r['correct'] else 'FAIL'} {'FALSE' if r['false'] else '     '} "
              f"canon={int(r['canon_cite'])} files={r['files_read']:2} calls={r['tool_calls']:2} {r['topic']} — {r['why']}")


if __name__ == "__main__":
    main()
