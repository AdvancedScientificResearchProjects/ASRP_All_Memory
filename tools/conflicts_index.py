#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""conflicts_index — which memory facts a registry permalink covers (ADR-0016).

    python3 tools/conflicts_index.py          # rewrite rules/conflicts-fact-lines.yaml from brain/conflicts.yaml
    python3 tools/conflicts_index.py --check  # exit 1 if the committed index differs from a fresh build

A permalink into ASRP_All_Memory (a fact file, a page, a view, a card, any path) at a commit says nothing by itself about the facts on
those lines. The generator reads the file at that commit with `git show` (local history only, no network) and records the fact ids
on the cited lines (the fact entries of brain/facts files; `[f:id]`, `[[f:id]]`, `docs/facts/<entity>.md#id` and bare fact ids elsewhere)
and the `external` value each had at the pin (`nonpublic:<class>` if its file was not public). tools/check.py reads only the committed index (no git).
Only the registry's `source_sha` / `legacy_sha` and commits that are ancestors of HEAD are accepted. Output is deterministic.
"""
import html, re, subprocess, sys, unicodedata
from urllib.parse import unquote
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "rules/conflicts-fact-lines.yaml"
ORG = "AdvancedScientificResearchProjects"
# anything that looks like a link to GitHub (any scheme, host spelling, query or anchor)
# start of anything link-like: a scheme, a GitHub-family host (github.com/.dev, raw.githubusercontent.com, jsdelivr) or a path through ASRP_All_Memory;
# the token then runs to white space or `<` as in GFM autolinks (so text after `'`, `,`, `;` or `]` stays part of the token)
URL_ANY = re.compile(r"(?i)(?:\b[a-z][a-z0-9+.\-]*://|\b(?:www\.)?(?:raw\.)?github(?:usercontent)?\.(?:com|dev)\b|\bcdn\.jsdelivr\.net\b|\bASRP_All_Memory[@/\\])[^\s<]*")
HOST_OF = re.compile(r"(?i)\b[a-z][a-z0-9+.\-]*://([^/?#\s<]*)")
DOTS = {0x3002: ".", 0xFF61: ".", 0xFF0E: "."}
CANON = re.compile(rf"^https://github\.com/{ORG}/([^/?#\s]+)/(blob|tree)/([0-9a-f]{{40}})/([^?#\s]+?)/?(?:#(L\d+(?:-L\d+)?))?$")
MEM_FACTS = re.compile(r"^brain/facts/[\w.\-]+\.yaml$")


def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from walk(k)
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, str):
        yield o


def _clean(t):
    """NFKC text with ideographic full stops mapped to '.' and invisible format characters (category Cf, soft hyphen) removed."""
    t = unicodedata.normalize("NFKC", t).translate(DOTS)
    return "".join(c for c in t if unicodedata.category(c) != "Cf")


def _views(s):
    n = unicodedata.normalize("NFKC", s)
    return [n, unquote(n), unquote(unquote(n)), html.unescape(n)]


def _trim(u):
    """GFM-style trailing punctuation: . , : ; ! ? * _ ~ ' \" ` > ] and an unbalanced )."""
    while True:
        v = u.rstrip(".,:;!?*_~'\"`>]")
        while v.endswith(")") and v.count(")") > v.count("("):
            v = v[:-1]
        if v == u:
            return v
        u = v


def urls(s):
    """Every link-like token of a string, read as written, NFKC-normalised and percent-decoded (twice), with invisible characters removed."""
    out = []
    for t in _views(s):
        t = _clean(t).replace("](", " (")  # markdown `[text](url)`: the url is a token of its own
        out += [_trim(u) for u in URL_ANY.findall(t)]
    return sorted(set(out), key=out.index)


def odd_hosts(s):
    """Every link host that holds a non-ASCII character or `%` (invisible characters included)."""
    bad = []
    for t in _views(s):
        for m in HOST_OF.finditer(t):
            h = m.group(1)
            if not h.isascii() or "%" in h:  # any non-ASCII or % in a host: a WHATWG parser may turn it into another host
                bad.append(h)
    return bad


def canonical(u):
    """(repo, kind, sha, path, anchor) of a canonical pinned link, else None. Dot segments, queries and column anchors are not canonical."""
    m = CANON.match(u)
    if not m or "%" in u or "\\" in u or not u.isascii() or any(seg in ("", ".", "..") for seg in m.group(4).split("/")):
        return None
    return m.groups()


def key(sha, path, anchor):
    return f"{sha}:{path}#{anchor}" if anchor else f"{sha}:{path}"


def memory_keys(doc):
    """Index keys of all permalinks into ASRP_All_Memory (any path) anywhere in the registry."""
    out = set()
    for s in walk(doc):
        for u in urls(s):
            c = canonical(u)
            if c and c[0] == "ASRP_All_Memory":
                out.add(key(c[2], c[3], c[4]))
    return out


def _git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)


FACT_REF = re.compile(r"(?<![\w.\-])([a-z0-9][a-z0-9\-]*\.[a-z0-9][a-z0-9\-.]*[a-z0-9])(?![\w\-])")


def _tree(sha, cache):
    """Fact id -> external at `sha` ({id: ext}) and the facts files' visibility."""
    if sha not in cache:
        r = _git("ls-tree", "-r", "--name-only", sha, "brain/facts/")
        if r.returncode:
            sys.exit(f"conflicts_index: {sha} is not in local git history")
        ext = {}
        for f in sorted(r.stdout.split()):
            if not f.endswith(".yaml"):
                continue
            d = yaml.safe_load(_git("show", f"{sha}:{f}").stdout) or {}
            vis = d.get("visibility") or "public"
            for x in d.get("facts") or []:
                if isinstance(x, dict) and x.get("id"):
                    ext[x["id"]] = str(x.get("external")) if vis == "public" else f"nonpublic:{vis}"
        cache[sha] = ext
    return cache[sha]


def _facts_at(sha, path, anchor, kind, cache):
    ext = _tree(sha, cache)
    r = _git("show", f"{sha}:{path}")
    if r.returncode:
        sys.exit(f"conflicts_index: {sha}:{path} is not in local git history")
    lines = r.stdout.splitlines()
    if anchor:
        lo, _, hi = anchor[1:].partition("-L")
        lo, hi = int(lo), int(hi or lo)
    else:
        lo, hi = 1, 10 ** 9
    vis = "public"
    if MEM_FACTS.match(path) and kind == "blob":
        d = yaml.safe_load(r.stdout) or {}
        vis = d.get("visibility") or "public"
        starts = [(n, re.match(r"- id: (\S+)", l).group(1)) for n, l in enumerate(lines, 1) if re.match(r"- id: \S+", l)]
        ids = {i for j, (n, i) in enumerate(starts) if n <= hi and (starts[j + 1][0] - 1 if j + 1 < len(starts) else len(lines)) >= lo}
        ids |= {m for l in lines[lo - 1:hi] for m in FACT_REF.findall(l) if m in ext}  # fact ids written anywhere on the cited lines
        if not ids:
            sys.exit(f"conflicts_index: {sha}:{path}#{anchor} covers no fact")
    else:
        ids = {m for l in lines[lo - 1:hi] for m in FACT_REF.findall(l) if m in ext}
    return {"file_visibility": vis, "facts": {i: ext.get(i, "None") for i in sorted(ids)}}


def build(doc):
    ok = {str(doc.get("source_sha")), str(doc.get("legacy_sha"))}
    out, cache = {}, {}
    for k in sorted(memory_keys(doc)):
        sha, rest = k.split(":", 1)
        path, _, anchor = rest.partition("#")
        if sha not in ok and _git("merge-base", "--is-ancestor", sha, "HEAD").returncode:
            sys.exit(f"conflicts_index: {sha} is neither source_sha/legacy_sha nor an ancestor of HEAD")
        kind = "tree" if _git("cat-file", "-t", f"{sha}:{path}").stdout.strip() == "tree" else "blob"
        out[k] = _facts_at(sha, path, anchor, kind, cache)
    return out


HEADER = ("# Generated by tools/conflicts_index.py from brain/conflicts.yaml (ADR-0016): fact ids on the lines of every memory permalink,\n"
          "# with `external` as it was at the pinned commit. tools/check.py --schema reads this file instead of git.\n")


def render(doc):
    return HEADER + yaml.safe_dump({"version": 1, "links": build(doc)}, allow_unicode=True, sort_keys=True, width=120)


if __name__ == "__main__":
    doc = yaml.safe_load((ROOT / "brain/conflicts.yaml").read_text()) or {}
    text = render(doc)
    if "--check" in sys.argv:
        sys.exit(0 if INDEX.exists() and INDEX.read_text() == text else "rules/conflicts-fact-lines.yaml is out of date: run tools/conflicts_index.py")
    INDEX.write_text(text)
    print(f"{INDEX.relative_to(ROOT)}: {len(yaml.safe_load(text)['links'])} permalinks")
