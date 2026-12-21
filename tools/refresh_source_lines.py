#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""refresh_source_lines — rebuild the line cache behind public source links (needs `gh`, network, maintainer only).

    python3 tools/refresh_source_lines.py             # add what is missing: ext pins, nested modules, per-file line counts
    python3 tools/refresh_source_lines.py --full      # re-fetch every file
    python3 tools/refresh_source_lines.py --repin ASRP_Courses_Catalog   # move an ext pin to the current default branch head
    python3 tools/refresh_source_lines.py --report FILE   # also write the list of citations that stay closed

Reads the `source` of every public fact (docs/data/memory.json), resolves public `sources/...` and `ext/<repo>/...` paths
the way tools/source_links.py does, and writes rules/public-source-lines.yaml: per `<repo>@<sha>` the line count of each
cited file (null = file missing at that commit). tools/build_public.py reads only this file and never uses the network.
Run it after a submodule bump or after a fact starts citing a new file; `build_public --check` shows the rest as closed.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_links as SL  # noqa: E402
from closed_sources import ORG  # noqa: E402

ROOT = SL.ROOT


def gh(path, raw=False):
    cmd = ["gh", "api", path] + (["-H", "Accept: application/vnd.github.raw"] if raw else [])
    r = subprocess.run(cmd, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def count_lines(b: bytes) -> int:
    return b.count(b"\n") + (1 if b and not b.endswith(b"\n") else 0)


def sources(root):
    d = json.loads((root / "docs/data/memory.json").read_text(encoding="utf-8"))
    return [f["source"] for f in d["facts"] if str(f.get("source", "")).startswith(("sources/", "ext/"))]


def dump(path, head, data):
    path.write_text(head + yaml.safe_dump(data, sort_keys=True, allow_unicode=True, default_flow_style=False), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--repin", action="append", default=[])
    ap.add_argument("--report")
    a = ap.parse_args()
    srcs = sources(ROOT)
    lock = yaml.safe_load((ROOT / SL.LINES).read_text(encoding="utf-8")) if (ROOT / SL.LINES).exists() else {}
    lock = lock or {}
    modules, files = lock.get("modules") or {}, lock.get("files") or {}
    pinsd = yaml.safe_load((ROOT / SL.PINS).read_text(encoding="utf-8")) if (ROOT / SL.PINS).exists() else {}
    pins = (pinsd or {}).get("pins") or {}
    L = SL.Links(ROOT)
    pub = {r.lower(): r for r in L.closed_repos()}
    # 1. ext pins: current default-branch head of every referenced public ext repo (kept once chosen)
    for repo in sorted({m.group(1) for s in srcs if (m := re.match(r"ext/([A-Za-z0-9._-]+)/", s)) and m.group(1).lower() in pub}):
        if repo not in pins or repo in a.repin:
            out = gh(f"repos/{ORG}/{pub[repo.lower()]}/commits?per_page=1")
            if out:
                pins[repo] = json.loads(out)[0]["sha"]
    dump(ROOT / SL.PINS, "# Fixed commit for public `ext/<repo>/...` citations (tools/source_links.py). Chosen: head of the default branch\n"
         "# when the repo was first cited; move one with `python3 tools/refresh_source_lines.py --repin <repo>`.\n", {"pins": pins})
    # 2. nested public gitlinks inside a public submodule (studies of the research hub)
    for r in L.closed.roots:
        top = next((p for p in sorted(L.mods, key=len, reverse=True) if r.startswith(p + "/")), None)
        if top and top in L.sha:
            out = gh(f"repos/{ORG}/{L.mods[top]}/contents/{r[len(top) + 1:]}?ref={L.sha[top]}")
            j = json.loads(out) if out else {}
            m = re.search(r"/([\w.-]+?)(?:\.git)?$", j.get("submodule_git_url", "")) if isinstance(j, dict) else None
            if m and j.get("sha"):
                modules[r] = {"repo": pub.get(m.group(1).lower(), m.group(1)), "sha": j["sha"]}
    L.modules, L.pins = modules, pins
    # 3. line counts of every cited public file at its fixed commit
    need = {}
    for s in srcs:
        pr = SL.parse(s)
        r = pr and L.resolve(pr[0])
        if r:
            need[(r[0], r[1], r[2])] = 1
    keep = {f"{k[0]}@{k[1]}" for k in need}
    files = {k: v for k, v in files.items() if k in keep}
    todo = [k for k in need if a.full or k[2] not in (files.get(f"{k[0]}@{k[1]}") or {})]

    def fetch(k):
        repo, sha, rel = k
        if rel.endswith("/"):   # a folder, not a file
            return k, None
        for _ in range(3):   # a missing file stays missing; retry only transient failures
            b = gh(f"repos/{ORG}/{repo}/contents/{rel}?ref={sha}", raw=True)
            if b is not None:
                break
        return k, (None if b is None else count_lines(b))

    with ThreadPoolExecutor(8) as ex:
        for (repo, sha, rel), n in ex.map(fetch, todo):
            files.setdefault(f"{repo}@{sha}", {})[rel] = n
    dump(ROOT / SL.LINES, "# Line count of every public file a public fact cites, at the commit the link points to (null = file missing there).\n"
         "# Built by tools/refresh_source_lines.py (network); read by tools/source_links.py. A repo@sha not listed here has no links.\n",
         {"modules": dict(sorted(modules.items())), "files": {k: dict(sorted(v.items())) for k, v in sorted(files.items())}})
    # 4. counters
    L = SL.Links(ROOT)
    c, bad = Counter(), []
    for s in srcs:
        u, why = L.check(s)
        c["link" if u else "closed"] += 1
        if not u and (L.resolve(SL.parse(s)[0]) if SL.parse(s) else None):
            bad.append((s, why))
    print(f"fetched {len(todo)} files; facts citing sources/ext: link {c['link']}, closed label {c['closed']}, public but unverified {len(bad)}")
    if a.report:
        Path(a.report).write_text("# Unverified public citations\n\n" + "\n".join(f"- `{s}` — {w}" for s, w in sorted(set(bad))) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
