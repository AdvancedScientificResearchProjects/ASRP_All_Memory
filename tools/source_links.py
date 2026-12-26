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


def line_fragment(first, last):
    if first is None:
        return ""
    return f"#L{first}" + (f"-L{last}" if last != first else "")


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
        canon = {r.lower(): r for r in self.public_repos()}
        self.mods = {p: canon.get(r.lower(), r) for p, r in self.mods.items()}
        self.sha = gitlinks(self.root, list(self.mods))
        lock = _ld(self.root / LINES) or {}
        self.modules = lock.get("modules") or {}      # nested public gitlinks: path -> {repo, sha}
        self.files = lock.get("files") or {}          # "<repo>@<sha>" -> {path: line count | null}
        self.stale = set()                            # public citations with no cache entry at the current pin
        self.pins = (_ld(self.root / PINS) or {}).get("pins") or {}

    def public_repos(self):
        return (_ld(self.root / "rules/public-repos.yaml") or {}).get("public") or []

    def resolve(self, path: str):
        """(repo, sha, path inside repo) for a public path, else None."""
        public = {r.lower(): r for r in self.public_repos()}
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
        if m:
            name = m.group(1).lower()
            pins = {repo.lower(): sha for repo, sha in self.pins.items()}
            if name in public and name in pins:
                return public[name], pins[name], m.group(2)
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
        return f"https://github.com/{ORG}/{repo}/blob/{sha}/{rel}{line_fragment(a, b)}", ""

    def url(self, src):
        return self.check(src)[0]

    def also_warnings(self, fact):
        """Report unverifiable public file citations without printing their addresses."""
        for i, src in enumerate(fact.get("also") or []):
            if not str(src or "").startswith(("sources/", "ext/")) or self.closed.refs(src):
                continue
            _, reason = self.check(src)
            if reason:
                yield f"{fact['id']}.also[{i}]: public citation not verified: {reason}"


HUB_CLAIMS = "sources/research-hub/knowledge/claims.yaml"


def public_hub_claims_text(root=ROOT):
    """Text of the PUBLIC knowledge/claims.yaml at the pinned research-hub commit: the checked-out submodule file, else
    `gh api` at the gitlink sha (maintainer tool, network). None when neither is available (never guessed)."""
    root = Path(root)
    f = root / HUB_CLAIMS
    if f.exists():
        return f.read_text(encoding="utf-8")
    L = Links(root)
    repo, sha = L.mods.get("sources/research-hub"), L.sha.get("sources/research-hub")
    if not (repo and sha and repo.lower() in {r.lower() for r in L.public_repos()}):
        return None
    r = subprocess.run(["gh", "api", f"repos/{ORG}/{repo}/contents/knowledge/claims.yaml?ref={sha}",
                        "-H", "Accept: application/vnd.github.raw"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 and r.stdout else None


_REC = re.compile(r"^-\s+id:\s*['\"]?([^'\"\s]+)['\"]?\s*$")


def claim_ranges(text):
    """{claim id: (first, last line)} of each record of a claims.yaml; trailing blank lines are not part of a record."""
    ls = text.splitlines()
    starts = [(i + 1, m.group(1)) for i, l in enumerate(ls) for m in [_REC.match(l)] if m]
    out = {}
    for k, (a, cid) in enumerate(starts):
        b = (starts[k + 1][0] - 1) if k + 1 < len(starts) else len(ls)
        while b > a and not ls[b - 1].strip():
            b -= 1
        out[cid] = (a, b)
    return out


def link_range(text, cid, corners):
    """(first, last) line of claim `cid` for a link between `corners`: its `- id:` line through the `relation:` line of the
    last member that belongs to one of the corners (the rule of the hand-made links of #147)."""
    a, b = claim_ranges(text)[cid]
    ls, last, mine = text.splitlines(), a, False
    for n in range(a + 1, b + 1):
        t = ls[n - 1].strip()
        if t.startswith("- finding:"):
            mine = t.split(":", 1)[1].strip().strip("'\"").split(":", 1)[0] in corners
        elif mine and t.startswith("relation:"):
            last = n
    return a, last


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


def kc_source_error(fid, source, text=None, n_lines=None):
    """Why a `research-hub.kc-<slug>` fact's source is wrong, else None. The source must be `claims.yaml:<line>` holding
    `- id: c-<slug>`; `text` (the public file, when checked out) enables the content check, else only `n_lines` (past EOF)."""
    m = re.fullmatch(re.escape(HUB_CLAIMS) + r":(\d+)", str(source or ""))
    if not m:
        return f"source {source!r} is not {HUB_CLAIMS}:<line>"
    n = int(m.group(1))
    ls = text.splitlines() if text is not None else None
    if ls is not None:
        n_lines = len(ls)
    if n_lines is not None and n > n_lines:
        return f"line {n} is past the end of the public claims.yaml ({n_lines} lines)"
    want = "c-" + fid.split(".kc-", 1)[1]
    if ls is not None:
        mm = _REC.match(ls[n - 1])
        if not mm or not (mm.group(1) == want or (len(fid) >= 120 and mm.group(1).startswith(want))):
            return f"line {n} does not hold `- id: {want}`"
    return None


def kc_public_text(root=ROOT):
    """Public claims.yaml text for the kc check: checked-out file, else `gh api`; None (never an error) when unavailable."""
    try:
        return public_hub_claims_text(root)
    except Exception:   # no gh, no network, no token: the checker warns, it does not fail
        return None
