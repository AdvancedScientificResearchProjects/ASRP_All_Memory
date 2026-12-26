#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""refresh_source_lines — rebuild the line cache behind public source links (needs `gh`, network, maintainer only).

    python3 tools/refresh_source_lines.py             # add what is missing: ext pins, nested modules, per-file line counts
    python3 tools/refresh_source_lines.py --full      # re-fetch every file
    python3 tools/refresh_source_lines.py --repin ASRP_Courses_Catalog   # move an ext pin to the current default branch head
    python3 tools/refresh_source_lines.py --report FILE   # also write the public citations that could not be verified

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
from urllib.parse import quote

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import source_links as SL  # noqa: E402
from closed_sources import Closed, ORG  # noqa: E402

ROOT = SL.ROOT


def gh(path, raw=False):
    cmd = ["gh", "api", path] + (["-H", "Accept: application/vnd.github.raw"] if raw else [])
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode == 0:
        return r.stdout
    if b"404" in r.stderr or b"Not Found" in r.stderr:
        return None
    raise RuntimeError(f"gh api {path}: {r.stderr.decode()[:200]}")   # transient: never cached as 'missing'


def count_lines(b: bytes):
    """Line count, or {n, blank} when some lines are blank (blank = '1,3,5-7'), so a link never lands on an empty line."""
    ls = b.decode("utf-8", "replace").split("\n")
    if ls and ls[-1] == "":
        ls.pop()
    blank, i = [], 1
    for i, t in enumerate(ls, 1):
        if not t.strip():
            blank.append(i)
    rng, k = [], 0
    while k < len(blank):
        j = k
        while j + 1 < len(blank) and blank[j + 1] == blank[j] + 1:
            j += 1
        rng.append(str(blank[k]) if j == k else f"{blank[k]}-{blank[j]}")
        k = j + 1
    return {"n": len(ls), "blank": ",".join(rng)} if rng else len(ls)


def citation_facts(root):
    d = json.loads((root / "docs/data/memory.json").read_text(encoding="utf-8"))
    facts = d["facts"]
    public = {f["id"]: f for f in facts if "id" in f}
    closed = Closed(root)
    for path in sorted((root / "brain/facts").glob("*.yaml")):
        for fact in (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("facts") or []:
            if fact["id"] in public:
                public[fact["id"]]["also"] = [s for s in fact.get("also") or [] if not closed.refs(s)]
    return facts


def sources(root, *, facts=None):
    facts = citation_facts(root) if facts is None else facts
    return [s for f in facts for s in [f.get("source"), *(f.get("also") or [])]
            if str(s or "").startswith(("sources/", "ext/"))]


def ext_citation_facts(facts, public):
    cited = {}
    for f in facts:
        repos = {}
        for src in [f.get("source"), *(f.get("also") or [])]:
            m = re.match(r"ext/([A-Za-z0-9._-]+)/", str(src or ""))
            if m and m.group(1).lower() in public:
                repo = public[m.group(1).lower()]
                repos[repo] = None
        for repo in repos:
            cited.setdefault(repo, []).append(f)
    return cited


def dump(path, head, data):
    path.write_text(head + yaml.safe_dump(data, sort_keys=True, allow_unicode=True, default_flow_style=False), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--repin", action="append", default=[], help="repo name or `all`; prints the facts affected")
    ap.add_argument("--report")
    a = ap.parse_args()
    facts = citation_facts(ROOT)
    srcs = sources(ROOT, facts=facts)
    lock = yaml.safe_load((ROOT / SL.LINES).read_text(encoding="utf-8")) if (ROOT / SL.LINES).exists() else {}
    lock = lock or {}
    modules, files = lock.get("modules") or {}, lock.get("files") or {}
    pinsd = yaml.safe_load((ROOT / SL.PINS).read_text(encoding="utf-8")) if (ROOT / SL.PINS).exists() else {}
    pins = (pinsd or {}).get("pins") or {}
    L = SL.Links(ROOT)
    pub = {r.lower(): r for r in L.public_repos()}
    # 1. ext pins: the commit the facts were checked at. Not recorded per fact, so the rule is the newest commit dated
    #    <= the end of the latest `checked` day of the facts citing the repo; a manual pin (basis: manual ...) wins.
    basis = (pinsd or {}).get("basis") or {}
    cited = ext_citation_facts(facts, pub)
    requested = {r.lower() for r in a.repin}
    repin = {r.lower() for r in cited} if "all" in requested else requested
    pin_names = {r.lower(): r for r in pins}
    basis_names = {r.lower(): r for r in basis}
    for repo, fs in sorted(cited.items()):
        name = repo.lower()
        pin = pin_names.get(name, repo)
        basis_key = basis_names.get(name, pin)
        if pin in pins and name not in repin:
            continue
        if str(basis.get(basis_key, "")).startswith("manual") and name not in requested:
            continue
        last = max((str(f["checked"]) for f in fs if f.get("checked")), default=None)
        if last is None:
            continue
        out = gh(f"repos/{ORG}/{repo}/commits?per_page=1&until={last}T23:59:59Z")
        j = json.loads(out) if out else []
        if j:
            if pin in pins and pins[pin] != j[0]["sha"]:
                print(f"repin {repo}: {pins[pin][:7]} -> {j[0]['sha'][:7]}; affects {len(fs)} facts: " + ", ".join(sorted(f["id"] for f in fs)))
            pins[pin] = j[0]["sha"]
            basis[basis_key] = f"rule: newest commit <= end of {last} (latest `checked` of the {len(fs)} facts citing it)"
    dump(ROOT / SL.PINS, "# Fixed commit for public `ext/<repo>/...` citations (tools/source_links.py): the commit the facts were checked at.\n"
         "# Derived by tools/refresh_source_lines.py (newest commit dated <= the latest `checked` day of the citing facts) unless `basis`\n"
         "# says manual. Move one with `python3 tools/refresh_source_lines.py --repin <repo|all>` (prints the facts it affects).\n",
         {"pins": dict(sorted(pins.items())), "basis": dict(sorted(basis.items()))})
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
    todo = [k for k in need if a.full or (files.get(f"{k[0]}@{k[1]}") or {}).get(k[2]) is None]   # new or null entries

    def fetch(k):
        repo, sha, rel = k
        if rel.endswith("/"):   # a folder, not a file
            return k, None
        b = gh(f"repos/{ORG}/{repo}/contents/{rel}?ref={sha}", raw=True)   # None = 404; other errors raise, nothing is cached
        if b and b.startswith(b"version https://git-lfs.github.com/spec/v1\n"):
            url = f"https://media.githubusercontent.com/media/{ORG}/{repo}/{sha}/{quote(rel)}"
            b = subprocess.run(["curl", "-fsSL", "--max-time", "30", url], check=True, stdout=subprocess.PIPE).stdout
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
