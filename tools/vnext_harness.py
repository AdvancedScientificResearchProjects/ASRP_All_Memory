#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014 step 5: consumer stand. Every consumer of brain/facts on the v2 tree and on the tree whose brain/facts is emit(copy).

  python3 tools/vnext_harness.py [--only NAME[,NAME]] [--skip NAME[,NAME]] [--source REL=PATH ...] [--hub SLUG=PATH ...] [--keep] [--json]

Local only, not in CI (two build_public runs, two unittest runs, 2 x 52 recall queries). Read-only for the repository: it works in two
temporary `git clone --shared` copies (full history, so conflicts_index finds its commits) with the tracked working-tree files laid over
them (no private/); sources/ is empty unless `--source REL=PATH` copies a read-only checkout (REL under sources/, e.g.
science-documents=/path/to/clone at its pinned SHA; never init submodules in the memory clone). `--hub SLUG=PATH` adds import_corners --content,
which writes brain/facts: it needs the generated-block markers that emit does not keep (YAML comments are lost).
The second copy gets `vnext_corpus.py --emit --out` over brain/facts. Each consumer runs in both copies; compared byte for byte:
stdout+stderr (copy root masked), exit code, and every file the consumer created or changed (brain/facts is out of the comparison).
A row says "identical" only as a comparison; it adds "not exercised" when the consumer failed or did no work on the v2 side (exit code shown).
Exit 0 when every consumer is identical, 1 on any diff. Consumers that read raw YAML bytes show up as diffs: that is the point.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUERIES = "tests/adversarial/queries.json"
SKIP_DIRS = {".git", "__pycache__"}
# name -> (argv, extra env); {py} is replaced by the interpreter. recall is added per query below.
CONSUMERS = [
    ("build_public", ["tools/build_public.py"], {}),
    ("build_public --check", ["tools/build_public.py", "--check"], {}),
    ("gen_views", ["tools/gen_views.py"], {}),
    ("check --schema", ["tools/check.py", "--schema"], {"ASRP_CHECK_IN_PYTEST": "1"}),
    ("check_visibility --enforce", ["tools/check_visibility.py", "--enforce"], {}),
    ("conflicts_index --check", ["tools/conflicts_index.py", "--check"], {}),
    ("page_drift HEAD --detail", ["tools/page_drift.py", "HEAD", "--detail"], {}),
    ("coverage", ["tools/coverage.py", "--ext", "{tmp}/noext"], {"HOME": "{tmp}/home"}),
    ("recall (queries)", None, {}),
    ("unittest", [sys.executable, "-m", "unittest", "discover", "-s", "tests"], {}),
]


def mask(text: str, *roots) -> str:
    for r in roots:
        text = text.replace(str(r), "<ROOT>")
    return re.sub(r"\b(in|took) \d+(\.\d+)?s\b", r"\1 <T>s", text)  # timings differ between runs


def snapshot(tree: Path) -> dict:
    """path -> sha256 of every file under tree, minus .git and __pycache__. brain/facts is included: each side is diffed against its own start."""
    out = {}
    for dp, dn, fn in os.walk(tree):
        dn[:] = sorted(d for d in dn if d not in SKIP_DIRS)
        for f in sorted(fn):
            p = Path(dp) / f
            rel = p.relative_to(tree).as_posix()
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def delta(before: dict, after: dict) -> dict:
    """Files created or changed (hash) or removed (None) by one consumer."""
    d = {k: v for k, v in after.items() if before.get(k) != v}
    d.update({k: None for k in before if k not in after})
    return d


def unittest_summary(text: str) -> str:
    """Pass/fail view of a unittest run: no timings, failed test names kept."""
    keep = [ln for ln in text.splitlines() if re.match(r"(FAIL|ERROR):|OK|FAILED|Ran \d+ tests?", ln)]
    return "\n".join(re.sub(r" in [\d.]+s", "", ln) for ln in keep)


EMPTY = {"coverage": re.compile(r"files=0\b")}  # consumers whose output shows they looked at nothing


def exercised(name: str, r: dict) -> str:
    """'' when the consumer really ran on the v2 side, else the reason it did not."""
    if r["rc"] != 0:
        return f"v2 exit {r['rc']}"
    if name in EMPTY and EMPTY[name].search(r["out"]):
        return "no input found (files=0)"
    return ""


def env_errors(r: dict) -> list:
    """FAIL/ERROR lines of a unittest summary (other consumers print none, or the same on both sides)."""
    return sorted(x for x in r["out"].splitlines() if x.startswith(("FAIL:", "ERROR:")))


def compare(base: dict, emit: dict) -> list:
    """base/emit: consumer -> {"rc", "out", "files"}. Returns rows (consumer, 'identical' | first difference), with a not-exercised note."""
    rows = []
    for name, v, note in _compare(base, emit):
        rows.append((name, v + (f" (NOT EXERCISED: {note})" if note and v == "identical" else (f" [v2 side: {note}]" if note else ""))))
    return rows


def _compare(base: dict, emit: dict) -> list:
    rows = []
    for name in base:
        a, b = base[name], emit.get(name)
        note = exercised(name, a)
        if name == "unittest" and a["rc"] != 0 and env_errors(a) == env_errors(b or {"out": ""}):
            note += f"; failing on both sides: {env_errors(a)}"
        if b is None:
            rows.append((name, "not run on the emitted tree", note))
        elif set(env_errors(a)) != set(env_errors(b)):  # unittest: name the tests that fail on one side only
            fa, fb = set(env_errors(a)), set(env_errors(b))
            rows.append((name, f"exit code {a['rc']} vs {b['rc']}; failing tests differ; only v2: {sorted(fa - fb)}; only emit: {sorted(fb - fa)}", note))
        elif a["rc"] != b["rc"]:
            rows.append((name, f"exit code {a['rc']} vs {b['rc']}", note))
        elif a["out"] != b["out"]:
            la, lb = a["out"].splitlines(), b["out"].splitlines()
            i = next((i for i in range(max(len(la), len(lb))) if (la[i:i + 1] != lb[i:i + 1])), 0)
            rows.append((name, f"stdout differs at line {i + 1}: {(la[i:i + 1] or ['<eof>'])[0][:80]!r} vs {(lb[i:i + 1] or ['<eof>'])[0][:80]!r}", note))
        elif a["files"] != b["files"]:
            bad = sorted(k for k in set(a["files"]) | set(b["files"]) if a["files"].get(k, "-") != b["files"].get(k, "-"))
            rows.append((name, f"{len(bad)} file(s) differ, first: {bad[0]}", note))
        else:
            rows.append((name, "identical", note))
    return rows


def make_tree(dst: Path, sources: dict):
    """`git clone --shared` of ROOT (history present), the tracked working-tree files of ROOT laid over it (no private/, no submodule
    contents), copies of read-only source checkouts under sources/, one commit "stand" on top so that HEAD is the starting state."""
    subprocess.run(["git", "clone", "-q", "--shared", "--no-checkout", str(ROOT), str(dst)], check=True, capture_output=True)
    names = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True, check=True).stdout.split(b"\0")
    for n in filter(None, names):
        rel = n.decode()
        if rel.startswith("private/") or rel.startswith("sources/"):
            continue
        src = ROOT / rel
        if src.is_file() and not src.is_symlink():
            (dst / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst / rel)
    for rel, path in sources.items():
        target = dst / "sources" / rel   # a copy: git refuses a symlink where a submodule path is expected
        shutil.copytree(Path(path).resolve(), target, ignore=shutil.ignore_patterns(".git"))
    g = ["git", "-C", str(dst), "-c", "user.name=harness", "-c", "user.email=harness@localhost"]
    subprocess.run([*g, "read-tree", "HEAD"], check=True)
    subprocess.run([*g, "add", "-A", "--", ".", ":!sources", ":!private"], check=True)
    subprocess.run([*g, "commit", "-q", "--allow-empty", "-m", "stand"], check=True, capture_output=True)


def run(argv, tree: Path, tmp: Path, env_extra: dict):
    env = {**os.environ, **{k: v.replace("{tmp}", str(tmp)) for k, v in env_extra.items()}}
    argv = [a.replace("{tmp}", str(tmp)) for a in argv]
    if argv[0].endswith(".py"):
        argv = [sys.executable, *argv]
    r = subprocess.run(argv, cwd=tree, env=env, capture_output=True, text=True, errors="replace", stdin=subprocess.DEVNULL)
    return r.returncode, mask(r.stdout + r.stderr, tree, tmp)


def run_consumer(name, argv, env_extra, tree: Path, tmp: Path) -> dict:
    before = snapshot(tree)
    if argv is None:  # recall: one process per query, stdout concatenated
        qs = json.loads((ROOT / QUERIES).read_text())
        rc, out = 0, []
        for q in qs:
            c, o = run(["tools/recall.py", q["question"]], tree, tmp, env_extra)
            rc = rc or c
            out.append(f"## {q['id']}\n{o}")
        text = "\n".join(out)
    else:
        rc, text = run(argv, tree, tmp, env_extra)
    if name == "unittest":
        text = unittest_summary(text)
    return {"rc": rc, "out": text, "files": delta(before, snapshot(tree))}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--only", default="")
    ap.add_argument("--skip", default="")
    ap.add_argument("--source", action="append", default=[], metavar="REL=PATH", help="read-only checkout copied to sources/REL (pinned SHA, not a submodule of the memory clone)")
    ap.add_argument("--hub", action="append", default=[], metavar="SLUG=PATH", help="also run import_corners --content SLUG=PATH (writes brain/facts)")
    ap.add_argument("--keep", action="store_true", help="keep the temporary trees and print their path")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    only = {x for x in a.only.split(",") if x}
    skip = {x for x in a.skip.split(",") if x}
    consumers = CONSUMERS + ([("import_corners --content", ["tools/import_corners.py", "--content", *[f"{k}={Path(v).resolve()}" for k, v in (x.split("=", 1) for x in a.hub)]], {})] if a.hub else [])
    sources = dict(x.split("=", 1) for x in a.source)
    todo = [c for c in consumers if (not only or c[0] in only) and c[0] not in skip]
    tmp = Path(tempfile.mkdtemp(prefix="vnext-harness-"))
    try:
        (tmp / "home").mkdir()
        trees = {"v2": tmp / "v2", "emit": tmp / "emit"}
        for t in trees.values():
            t.mkdir()
            make_tree(t, sources)
        out = tmp / "emitted"
        r = subprocess.run([sys.executable, "tools/vnext_corpus.py", "--emit", "--out", str(out)], cwd=ROOT, capture_output=True, text=True)
        print("emit:", (r.stdout.strip().splitlines() or [r.stderr.strip()])[-1], file=sys.stderr)
        emitted = out / "brain" / "facts"
        if not emitted.is_dir():
            print("emit wrote no brain/facts:", r.stdout, r.stderr, file=sys.stderr)
            return 1
        shutil.rmtree(trees["emit"] / "brain" / "facts")
        shutil.copytree(emitted, trees["emit"] / "brain" / "facts")
        raw = sum(1 for p in (ROOT / "brain" / "facts").glob("*.yaml") if p.read_bytes() != (emitted / p.name).read_bytes()) if (emitted).is_dir() else 0
        res = {"v2": {}, "emit": {}}
        for name, argv_, env_ in todo:
            for label, t in trees.items():
                res[label][name] = run_consumer(name, argv_, env_, t, tmp)
            print(f"  {name}: done", file=sys.stderr)
        rows = compare(res["v2"], res["emit"])
        if a.json:
            print(json.dumps(rows, ensure_ascii=False, indent=1))
        else:
            print(f"brain/facts files with different bytes after emit: {raw}")
            print("| consumer | result |\n|---|---|")
            for n, v in rows:
                print(f"| {n} | {v} |")
        if a.keep:
            print("kept:", tmp, file=sys.stderr)
        return 0 if all(v == "identical" for _, v in rows) else 1
    finally:
        if not a.keep:
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
