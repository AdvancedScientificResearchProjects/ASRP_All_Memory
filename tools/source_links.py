# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Public GitHub links for `sources/...` and `ext/<repo>/...` citations of public facts.

A citation becomes a link only when (1) the path is public (rules/public-sources.yaml, same logic as check_visibility V7,
tools/closed_sources.py) or the ext repo is public (rules/public-repos.yaml), (2) the commit is fixed: the gitlink of the
submodule at HEAD, or the pin of an ext repo (rules/public-ext-pins.yaml), and (3) the file and line were verified at that
commit in the committed cache rules/public-source-lines.yaml (built by tools/refresh_source_lines.py, the only code that
touches the network). The generator itself reads files and `git ls-tree HEAD` only, so it is deterministic.
Anything not verified yields None and the caller keeps the closed label.
"""
import re
import subprocess
from pathlib import Path

import yaml

from closed_sources import Closed, ORG

ROOT = Path(__file__).resolve().parent.parent
LINES = "rules/public-source-lines.yaml"
PINS = "rules/public-ext-pins.yaml"
LINE_RE = re.compile(r"^(?P<path>[^:]+?)(?::(?:p\d+|(?P<a>\d+)(?:-(?P<b>\d+))?(?::\d+)?))?$")


def _ld(p):
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None


def parse(src: str):
    """`path`, `path:12`, `path:12-15`, `path:p14` -> (path, first, last); first/last None without a line."""
    m = LINE_RE.match(str(src or "").strip())
    if not m:
        return None
    a, b = m.group("a"), m.group("b")
    return m.group("path"), (int(a) if a else None), (int(b) if b else (int(a) if a else None))


def blank_set(spec) -> set:
    """'1,3,5-7' -> {1,3,5,6,7} (line numbers of blank lines, as stored in the cache)."""
    out = set()
    for part in str(spec or "").split(","):
        if part:
            lo, _, hi = part.partition("-")
            out.update(range(int(lo), int(hi or lo) + 1))
    return out


def gitlinks(root: Path, paths) -> dict:
    """{submodule path: sha} from the tree of HEAD (no checkout, no network)."""
    if not paths:
        return {}
    try:
        out = subprocess.run(["git", "ls-tree", "HEAD", "--", *paths], cwd=root, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}
    res = {}
    for ln in out.splitlines():
        meta, p = ln.split("\t", 1)
        mode, typ, sha = meta.split()
        if mode == "160000":
            res[p] = sha
    return res


class Links:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.closed = Closed(self.root)
        gm = self.root / ".gitmodules"
        self.mods = {}   # submodule path -> repo name
        if gm.exists():
            cur = {}
            for ln in gm.read_text(encoding="utf-8").splitlines() + ["[x]"]:
                ln = ln.strip()
                if ln.startswith("["):
                    m = re.match(r"\.\./([\w.-]+?)(?:\.git)?$", cur.get("url", ""))
                    if cur.get("path") and m:
                        self.mods[cur["path"]] = m.group(1)
                    cur = {}
                elif "=" in ln:
                    k, v = ln.split("=", 1)
                    cur[k.strip()] = v.strip()
        canon = {r.lower(): r for r in self.closed_repos()}
        self.mods = {p: canon.get(r.lower(), r) for p, r in self.mods.items()}
        self.sha = gitlinks(self.root, list(self.mods))
        lock = _ld(self.root / LINES) or {}
        self.modules = lock.get("modules") or {}      # nested public gitlinks: path -> {repo, sha}
        self.files = lock.get("files") or {}          # "<repo>@<sha>" -> {path: line count | null}
        self.stale = set()                            # public citations with no cache entry at the current pin
        self.pins = (_ld(self.root / PINS) or {}).get("pins") or {}

    def closed_repos(self):
        return (_ld(self.root / "rules/public-repos.yaml") or {}).get("public") or []

    def resolve(self, path: str):
        """(repo, sha, path inside repo) for a public path, else None."""
        public = {r.lower(): r for r in self.closed_repos()}
        if ".." in path.split("/"):
            return None
        if path.startswith("sources/"):
            if not self.closed.path_is_public(path):
                return None
            for p, v in sorted(self.modules.items(), key=lambda kv: -len(kv[0])):
                if path.startswith(p + "/"):
                    return (v["repo"], v["sha"], path[len(p) + 1:]) if v["repo"].lower() in public else None
            for p in sorted(self.mods, key=len, reverse=True):
                if path.startswith(p + "/") and p in self.sha:
                    repo = self.mods[p]
                    return (repo, self.sha[p], path[len(p) + 1:]) if repo.lower() in public else None
            return None
        m = re.match(r"ext/([A-Za-z0-9._-]+)/(.+)$", path)
        if m and m.group(1).lower() in public and m.group(1) in self.pins:
            return public[m.group(1).lower()], self.pins[m.group(1)], m.group(2)
        return None

    def check(self, src):
        """(url | None, reason). reason: '' when the link is verified, else why not."""
        pr = parse(src)
        if not pr or not str(src).startswith(("sources/", "ext/")):
            return None, "not a source path"
        path, a, b = pr
        r = self.resolve(path)
        if not r:
            return None, "not public or no pinned commit"
        repo, sha, rel = r
        files = self.files.get(f"{repo}@{sha}") or {}
        if rel not in files:
            self.stale.add(str(src))
            return None, "not in line cache"
        n = files[rel]
        blank = set()
        if isinstance(n, dict):
            n, blank = n["n"], blank_set(n.get("blank"))
        if n is None:
            return None, "file missing at commit"
        if a is not None and not (1 <= a <= b <= n):
            return None, f"line beyond EOF ({b} > {n})" if b > n else "bad line range"
        if a is not None and all(i in blank for i in range(a, b + 1)):
            return None, "cited line(s) blank"
        url = f"https://github.com/{ORG}/{repo}/blob/{sha}/{rel}"
        if a is not None:
            url += f"#L{a}" + (f"-L{b}" if b != a else "")
        return url, ""

    def url(self, src):
        return self.check(src)[0]


HUB_CLAIMS = "sources/research-hub/knowledge/claims.yaml"


def hub_claim_public(cid, line, root=ROOT, text=None):
    """Is hub claim `cid` at `line` of the PUBLIC knowledge/claims.yaml (the pinned research-hub)? A claim that lives only
    in the closed registry (ASRP_Research_Hub_Sensitive) must not be cited with this public path (ADR-0009 D9).
    `text` is the public file when the caller has it; else the checked-out submodule file; else only the line cache
    (rules/public-source-lines.yaml) is used: public iff the line is inside the file (None cache entry = unknown = public)."""
    root = Path(root)
    if text is None:
        f = root / HUB_CLAIMS
        text = f.read_text(encoding="utf-8") if f.exists() else None
    if text is not None:
        ls = text.splitlines()
        return 1 <= line <= len(ls) and bool(re.search(r"\bid:\s*['\"]?" + re.escape(cid) + r"['\"]?\s*$", ls[line - 1]))
    why = Links(root).check(f"{HUB_CLAIMS}:{line}")[1]
    return not why.startswith("line beyond EOF")


def export_errors(root, citations):
    """Check pinned public citations against committed exports before CI regenerates views.

    citations maps public fact IDs to (neuron, source) from the brain, never from
    the exports under test. Keep paths and quoted material out of diagnostics.
    """
    import json
    from collections import defaultdict

    data = root / "docs/data"
    facts = json.loads((data / "memory.json").read_text(encoding="utf-8"))["facts"]
    nodes = json.loads((data / "memory.jsonld").read_text(encoding="utf-8"))["@graph"]
    urls, refs = defaultdict(list), defaultdict(list)
    for x in facts:
        urls[x["id"]].append(x.get("source_url"))
    for node in nodes:
        if node.get("@type") == "Claim":
            refs[node["identifier"]].append(node.get("citation"))
    links = Links(root)
    cards = {}
    for fid, (neuron, src) in citations.items():
        url = links.url(src)
        if not url:
            # Never print the path or interpolate a resolver error into CI output.
            yield f"{fid}: public citation cannot be verified at committed pin"
            continue
        if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", str(neuron)):
            yield f"{fid}: invalid citation target"
            continue
        if neuron not in cards:
            path = root / "docs/facts" / (neuron + ".md")
            cards[neuron] = path.read_text(encoding="utf-8") if path.is_file() else ""
        section = cards[neuron].partition("### `" + fid + "`\n")[2].split("\n### `", 1)[0]
        if (urls[fid] != [url] or refs[fid] != [url] or
                f"- **Source:** {url}" not in section.splitlines()):
            yield f"{fid}: stale public citation, regenerate exports after committing pins"
