#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""grounds — what a statement rests on: marks, pins, standing, origin (ADR-0018, rules/knowledge-standard.md §15).

    python3 tools/grounds.py check <hub clone>            # grounds-check before a merge: C1 (K26–K33) and C2 (impact)
    python3 tools/grounds.py pin <address> [...]          # the `pin` value of a target, as it stands on main now
    python3 tools/grounds.py memory                       # memory's own part: rules/repos.yaml, roots, closed keys (check.py)

Options:  --base DIR    folder with clones of the ASRP repositories; a missing one is cloned without file contents
          --memory DIR  memory clone (default: the clone this script lies in, else a fresh read-only clone)
          --cache DIR   where missing clones go (default: a temporary folder, removed at the end)
          --offline     clone nothing; what is not in --base is reported as "not checked"
          --closed      the repository under check is closed: facts of the closed module (private/) are read too, and
                        a pin on such a fact names a commit of that module; keep the report closed
          --worktree    check the files on disk instead of the last commit (while editing; not for the merge decision)

Exit code: 0 no errors; 1 errors; 2 the check could not run. An input that cannot be read is "not checked", never "ok".
The target of a link that does not resolve, or that is closed, is never printed. Only pyyaml is needed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field as dfield
from pathlib import Path

import yaml

VERSION = "1.4.0"
ORG = "AdvancedScientificResearchProjects"
HERE = Path(__file__).resolve().parent.parent
MASK = "closed ASRP materials"
SUPPORT = {"relies_on", "derived_from"}
TYPES = SUPPORT | {"qualifies", "announces", "replicates", "contradicts", "cites", "corrects", "supersedes"}
KINDS = {"claim", "teaching", "opinion", "announcement", "number"}
STAGES = {"hypothesis", "protocol", "data", "result", "publication", "announcement"}
BASIS = {"grounded", "own", "missing"}
# Relations of existing records, read by field (standard §15.2). None = no link.
RESTS = {"supports": "relies_on", "qualifies": "qualifies", "undermines": "contradicts", "hypothesis_source": "derived_from"}
MEMBER = {**RESTS, "same": "relies_on", "explains": "announces", "replicates": "replicates"}
RESEARCH = {**RESTS, "explains": "announces", "disputed_by": "contradicts", "same_topic": "cites"}
CODE = {"confirmed_by": "relies_on", "contradicted_by": "contradicts", "undecided": "cites"}
INTERNAL = {"contradicts": "contradicts", **{k: "cites" for k in ("continues", "part_of_series", "cites", "repeats_idea", "expands", "related")}}
OTHER = {"promotes": "announces", **{k: "cites" for k in ("mentions", "part_of", "cites", "same_topic")}}
WEAK = {"refuted", "retracted", "withdrawn", "superseded", "corrected", "replication_failed"}
LEVEL = {"E0": 0, "E1": 1, "E2": 2, "E3": 3, "E4": 4}

SHA = re.compile(r"h1:[0-9a-f]{64}")
COMMIT = re.compile(r"[0-9a-f]{40}")
KEY = re.compile(r"g-[0-9a-f]{12}")
ID = re.compile(r"[a-z0-9][a-z0-9.@_-]*")
RECORD_ID = re.compile(r"(?<![\w:/.-])([a-z0-9][a-z0-9-]*):((?:f|c|p|t|d|s)-[a-z0-9][a-z0-9-]*)")
OPEN = re.compile(r"<!--\s*claim:([^\s>]+)\s*-->")
CLOSE = re.compile(r"<!--\s*/claim:([^\s>]+)\s*-->")
FIRST = re.compile(r"(?m)^\s*(?:[-*+>]\s+|\d+\.\s+)*<!--\s*/?claim:")
GENERATED = re.compile(r"<!-- excerpt .*?<!-- /excerpt -->|<!-- asrp-grounds:begin .*?<!-- asrp-grounds:end -->", re.S)
CODE_SPAN = re.compile(r"(?ms)^```.*?^```|`[^`\n]+`")
LOCAL = re.compile(r"[a-z0-9][a-z0-9-]*")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
LINES = re.compile(r":p?\d+(?:-p?\d+)?$")    # `:12`, `:12-15`, a page of a PDF `:p3`, `:p3-5`
BLOCK = re.compile(r"(?m)^[ \t]*(?:(?:[-*+]|\d+[.)])[ \t]+|>[ \t]?|#{1,6}[ \t]+)+")
STEP = re.compile(r"([^.\[\]]+)|\[([^\[\]]+)\]")
OLD_FORM = re.compile(r"\((?:private finding|closed ASRP materials)\)")   # `<corner>:(…)`, replaced by `closed` with a key


# ---------------------------------------------------------------- reading

class NotChecked(Exception):
    """An input could not be read. Never treated as a deletion and never as ok."""


def _git(d, *a, text=True, env=None):
    r = subprocess.run(["git", "-C", str(d), *a], capture_output=True, text=text,
                       env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1", "GIT_TERMINAL_PROMPT": "0", **(env or {})})
    if r.returncode:
        raise NotChecked(f"git {a[0]} failed")
    return r.stdout


class Tree:
    """Files of one repository at one commit. Only ordinary files: no submodules, no symlinks, nothing under private/."""

    def __init__(self, d, ref="HEAD", worktree=False):
        self.dir, self.worktree, self._text = Path(d), worktree, {}
        self.commit = _git(d, "rev-parse", "--verify", f"{ref}^{{commit}}").strip()
        if worktree:
            names = _git(d, "ls-files", "-z", "-c", "-o", "--exclude-standard").split("\0")
            files = [n for n in names if n and (self.dir / n).is_file() and not (self.dir / n).is_symlink()]
        else:
            rows = [r.split("\t", 1) for r in _git(d, "ls-tree", "-r", "-z", self.commit).split("\0") if r]
            files = [n for meta, n in rows if meta.split()[0] in ("100644", "100755")]
        self.files = {n for n in files if not n.startswith("private/")}

    def read(self, path):
        if path not in self.files:
            return None
        if path not in self._text:
            if self.worktree:
                raw = (self.dir / path).read_bytes()
            else:
                raw = _git(self.dir, "cat-file", "blob", f"{self.commit}:{path}", text=False)
            self._text[path] = raw.decode("utf-8", errors="replace")
        return self._text[path]

    def prefetch(self, paths):
        """Read many files with one git process."""
        want = [p for p in paths if p in self.files and p not in self._text]
        if self.worktree or not want:
            return
        r = subprocess.run(["git", "-C", str(self.dir), "cat-file", "--batch"], capture_output=True,
                           input="".join(f"{self.commit}:{p}\n" for p in want if "\n" not in p).encode())
        pos, out = 0, r.stdout
        for p in (p for p in want if "\n" not in p):
            end = out.find(b"\n", pos)
            head = out[pos:end].split()
            if end < 0 or len(head) != 3 or head[1] != b"blob":
                return                          # the rest is read one by one, with its own error
            size = int(head[2])
            self._text[p] = out[end + 1:end + 1 + size].decode("utf-8", errors="replace")
            pos = end + 2 + size

    def under(self, *prefixes, suffix=".yaml"):
        return sorted(f for f in self.files if f.startswith(prefixes) and f.endswith(suffix))


_LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def load_yaml(text):
    return (yaml.load(text, _LOADER) or {}) if text else {}


def repeated_keys(text):
    """Lines of the mappings where a key is written twice: YAML keeps the last value and hides the first."""
    out, seen, todo = [], set(), list(yaml.compose_all(text or "", Loader=_LOADER))
    while todo:
        n = todo.pop()
        if n is None or id(n) in seen:
            continue
        seen.add(id(n))
        if isinstance(n, yaml.MappingNode):
            keys = [k.value for k, _ in n.value if isinstance(k, yaml.ScalarNode)]
            if len(set(keys)) != len(keys):
                out.append(n.start_mark.line + 1)
            todo += [x for pair in n.value for x in pair]
        elif isinstance(n, yaml.SequenceNode):
            todo += n.value
    return sorted(out)


# ---------------------------------------------------------------- text and hashes

def _typed(v):                                  # function H, rules/schema.md § 10
    if isinstance(v, dict):
        return {k: _typed(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_typed(x) for x in v]
    return [type(v).__name__, v.isoformat() if isinstance(v, dt.date) else v]


def norm(s):
    s = re.sub(r"<!--.*?-->", "", unicodedata.normalize("NFC", s), flags=re.S)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\(([^)]*)\)", r"\1 (\2)", s)       # the address stays: a changed DOI is a change
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()


def h1(v):
    if v is None:
        return None
    v = norm(v) if isinstance(v, str) else v
    blob = json.dumps(_typed(v), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return "h1:" + hashlib.sha256(blob.encode()).hexdigest()


def twin(path):
    if path.endswith((".ru.md", ".en.md")):
        return path[:-6] + ".ru.md"
    if path.endswith(("_en.md", "_ru.md")):
        return path[:-6] + "_ru.md"
    return path[:-3] + ".ru.md"


def shown(ident):
    """An id for the report. Anything but a plain local id may name closed material and is not printed."""
    return str(ident) if LOCAL.fullmatch(str(ident)) else "(id not printed)"


def fragments(text):
    """(id -> marked text, problems) of one Markdown file. Marks inside generated blocks are copies and are skipped."""
    text = GENERATED.sub(lambda m: "\n" * m.group().count("\n"), text)
    out, bad = {}, []
    line = lambda pos: text.count("\n", 0, pos) + 1
    for m in FIRST.finditer(text):
        bad.append(f"line {line(m.end())}: a mark first in its block breaks Markdown (write only the closing mark)")
    opened = {}
    for m in OPEN.finditer(text):
        opened[m.group(1)] = m
    for c in CLOSE.finditer(text):
        o = opened.pop(c.group(1), None)
        if o and o.end() <= c.start():
            start = o.end()
        else:                                   # no opening mark: from the beginning of the block
            start = max(text.rfind("\n\n", 0, c.start()) + 2 if "\n\n" in text[:c.start()] else 0,
                        max((m.end() for m in BLOCK.finditer(text, 0, c.start())), default=0))
        for i in c.group(1).split(","):
            if i in out:
                bad.append(f"line {line(c.start())}: mark {shown(i)} is repeated")
            out[i] = text[start:c.start()]
    bad += [f"line {line(m.start())}: mark {','.join(map(shown, i.split(',')))} is not closed" for i, m in opened.items()]
    return out, bad


def select(data, path):
    """Value of `a.b`, `list[id-or-slug].x`, `list[0]`; None when it does not exist."""
    pos = 0
    while pos < len(path):
        if path[pos] == "." and pos:
            pos += 1
        m = STEP.match(path, pos)
        if not m:
            return None
        pos = m.end()
        if m.group(1) is not None:
            if not isinstance(data, dict) or m.group(1) not in data:
                return None
            data = data[m.group(1)]
            continue
        s = m.group(2)
        if not isinstance(data, list):
            return None
        hit = [x for x in data if isinstance(x, dict) and s in (x.get("id"), x.get("slug"))]
        if len(hit) == 1:
            data = hit[0]
        elif not hit and s.isdigit() and int(s) < len(data):
            data = data[int(s)]
        else:
            return None
    return data


# ---------------------------------------------------------------- graph

@dataclass
class Node:
    key: str
    en: object = None
    ru: object = None
    kind: str = "statement"                     # finding | premise | thesis | claim | material | source | fact | statement
    own: str = "sound"                          # standing of the record itself
    level: str | None = None
    places: frozenset = frozenset()             # (corner, path) where the text stands or is quoted from
    outside: frozenset = frozenset()            # outside roots recorded on the node itself
    parents: tuple = ()                         # recorded origins (derived_from of a memory fact)
    at: str = ""
    basis: str | None = None
    aside: frozenset = frozenset()              # places cited by evidence that does not support: no origin through them

    @property
    def sha(self):
        return {"en": h1(self.en), "ru": h1(self.ru)}


@dataclass
class Edge:
    src: str
    rel: str
    dst: str                                    # key, "closed", or "" for an address that is not one of ours
    pin: dict | None = None
    home: str = ""                              # file where the link is written
    idea: bool = False                          # read from hypothesis_source: shows origin, never grounds
    checked: dict = dfield(default_factory=dict)
    key: str | None = None


class Config:
    """rules/repos.yaml, the public lists and the declared roots of memory."""

    def __init__(self, memory, closed=None):
        """`closed`: key and folder of a closed repository under check; its report is closed material too."""
        self.closed = closed[0] if closed else None
        get = lambda p: load_yaml((Path(memory) / p).read_text(encoding="utf-8")) if (Path(memory) / p).exists() else {}
        self.memory = Path(memory)
        self.corners = {c["key"]: c for c in get("rules/repos.yaml").get("corners") or []}
        if closed:
            self.corners.setdefault(closed[0], {"key": closed[0], "repo": Path(closed[1]).name, "kind": "hub"})
        self.k31 = get("rules/repos.yaml").get("closed_ids", "warn")
        self.public = set(get("rules/public-repos.yaml").get("public") or [])
        self.nested = {e["path"].rstrip("/"): e.get("nested") or [] for e in get("rules/public-sources.yaml").get("public") or []}
        ev = get("brain/evidence.yaml")
        self.roots = ev.get("roots") or []
        self.never = {str(h).lower() for h in ev.get("never_roots") or []}
        self.series = {f"series:{s}" for f in (ev.get("families") or {}).values() for s in f.get("series") or []}
        self.by_repo = {c["repo"]: k for k, c in self.corners.items()}
        self.by_repo.update({old: k for k, c in self.corners.items() for old in c.get("former") or []})
        self.mounts = sorted(((m.rstrip("/") + "/", k) for k, c in self.corners.items() for m in c.get("mounts") or []),
                             key=lambda x: -len(x[0]))
        self.works = {r["root"] for r in self.roots if r.get("doi")}
        self.dois = {r["doi"].lower(): r for r in self.roots if r.get("doi")}

    def readable(self, corner):
        c = self.corners.get(corner)
        return bool(c) and (c["repo"] in self.public or corner == self.closed)

    def place(self, ref):
        """(corner, path) of a source reference of memory, or None when it is not a path in a known corner."""
        ref = LINES.sub("", ref)
        for m, k in self.mounts:
            if ref.startswith(m):
                return k, ref[len(m):]
        m = re.match(rf"(?:ext/|https?://github\.com/{ORG}/)([\w.-]+)/?(?:(?:blob|tree)/[^/]+/)?([^#]*)", ref)
        if m and m.group(1) in self.by_repo:
            return self.by_repo[m.group(1)], m.group(2)
        return None

    def outside(self, ref):
        """Outside root of a web reference, or None: ASRP's own sites, repositories and DOIs are not outside."""
        m = re.search(r"(?:^doi:|/)(10\.\d{4,9}(?:/[^\s#?]+)?)", ref, re.I)     # a registry record of a work is that work
        if m:
            doi = re.sub(r"/(?:full|pdf|abstract|epdf)$", "", m.group(1).lower().rstrip(".,;)/"))
            if doi in self.dois:
                return self.dois[doi]["root"]
            # 10.66082 is ASRP Science; OSF, Zenodo and ResearchGate deposits may be our own, so they must be declared
            return None if doi.split("/")[0] in ("10.66082", "10.17605", "10.31219", "10.5281", "10.13140") or doi in self.own_dois \
                else f"doi:{doi}"
        m = re.match(r"https?://(?:www\.)?([^/\s:]+)([^\s#?]*)", ref)
        if not m or re.search(r"(^|\.)(asrp\.\w+|arcanum12th\.\w+|osf\.io|researchgate\.net|zenodo\.org|archive\.org)$", m.group(1), re.I) \
                or f"/{ORG}".lower() in m.group(2).lower() or m.group(1).lower().endswith("github.io") or m.group(1).lower() in self.never:
            return None                         # OSF and ResearchGate pages hold our own deposits: declare them as roots
        return f"url:{m.group(1).lower()}{m.group(2).rstrip('/')}"

    own_dois: set = frozenset()

    def declared(self, corner, path):
        return {r["root"] for r in self.roots if r.get("corner") == corner and r.get("path")
                and (path == r["path"] or r["path"].endswith("/") and path.startswith(r["path"])
                     and not Path(path).name.startswith("README"))}   # a README inside a data folder is a retelling


def covers(own, other):
    """`own` (a file, or the folder of a material) contains `other`; the language twin is the same file."""
    if own[0] != other[0]:
        return False
    base = lambda p: re.sub(r"\.(?:en|ru)\.md$", ".md", p)
    a, b = own[1].rstrip("/"), other[1].rstrip("/")
    return base(a) == base(b) or b.startswith(a + "/")


class Graph:
    def __init__(self, cfg):
        self.cfg, self.nodes, self.edges = cfg, {}, []
        self.read, self.unread = {}, {}         # corner -> commit; corner -> reason
        self.problems = []                      # (corner, rule, severity, message)
        self.disputed, self.losing, self.retired = set(), set(), {}
        self._standing = None

    def add(self, node, corner):
        if node.key in self.nodes:
            if node.kind != "source" and self.nodes[node.key].kind != "source":
                self.problems.append((corner, "K27", "error", f"{node.at}: id {node.key.split(':', 1)[1]} is used twice"))
                return
            if node.kind == "source":
                return
        self.nodes[node.key] = node
        self._standing = None

    def out(self, key):
        if getattr(self, "_n", None) != len(self.edges):
            self._out, self._n = defaultdict(list), len(self.edges)
            for e in self.edges:
                self._out[e.src].append(e)
        return self._out[key]

    # standing now, not only since the pin (ADR-0018 D7)
    def standings(self):
        if self._standing is not None and self._sn == len(self.edges):
            return self._standing
        st = {k: ("weak" if k in self.losing else n.own) for k, n in self.nodes.items()}
        tainted = {k for k, v in st.items() if v == "weak"}
        up = defaultdict(list)
        for e in self.edges:
            if e.rel in SUPPORT and not e.idea and e.dst in st and e.src in st:
                up[e.dst].append(e.src)
        todo = list(tainted)
        while todo:                             # each node enters once, so a cycle ends
            for src in up[todo.pop()]:
                if src in tainted:
                    continue
                if self.nodes[src].kind in ("claim", "thesis", "premise"):
                    base = [e.dst for e in self.out(src) if e.rel in SUPPORT and not e.idea and e.dst in st]
                    if base and all(st[b] == "weak" for b in base):
                        st[src] = "weak"
                if st[src] == "sound":
                    st[src] = "unsettled"
                tainted.add(src)
                todo.append(src)
        # a claim whose members became weak one after another
        changed = True
        while changed:
            changed = False
            for k, n in self.nodes.items():
                if n.kind in ("claim", "thesis", "premise") and st[k] != "weak":
                    base = [e.dst for e in self.out(k) if e.rel in SUPPORT and not e.idea and e.dst in st]
                    if base and all(st[b] == "weak" for b in base):
                        st[k], changed = "weak", True
        for k in self.disputed:
            if st.get(k) == "sound":
                st[k] = "unsettled"
        self._standing, self._sn = st, len(self.edges)
        return st

    def standing(self, key):
        return self.standings().get(key)

    def state(self, e):
        if e.dst == "closed":
            return "closed"
        n = self.nodes.get(e.dst)
        if n is None:
            if e.dst in self.retired:
                return "recheck"
            c = e.dst.split(":", 1)[0]
            if f"{c} grounds.yaml" in self.unread:
                return "not checked"
            return "not checked" if c in self.unread or c != "memory" and c not in self.cfg.corners else "broken"
        if not isinstance(e.pin, dict) or not isinstance(e.pin.get("sha"), dict):
            return "unpinned"
        now, was = n.sha, e.pin.get("sha") or {}
        if was.get("en") != now["en"]:
            return "recheck"
        if was.get("ru") == now["ru"]:
            return "ok"
        return "translation" if now["en"] else "recheck"    # a text that exists only in Russian is not a translation

    def unreadable(self, key):
        """The corner of a target, or its grounds.yaml, could not be read."""
        c = key.split(":", 1)[0]
        return c in self.unread or key not in self.nodes and f"{c} grounds.yaml" in self.unread

    # origin: roots reachable from the target without passing the subject or its own files (ADR-0018 D15)
    def roots(self, subject, target):
        own, found, seen, todo = self.nodes[subject].places, set(), {subject}, [target]
        while todo:
            k = todo.pop()
            if k in seen or k not in self.nodes:
                continue
            seen.add(k)
            n = self.nodes[k]
            circular = any(covers(o, p) for o in own for p in n.places)     # taken from the subject's own file
            # a declared article is a work of ours: its DOI and its file are one node, so it cannot ground its own text
            found |= {r for r in n.outside if not (circular and r in self.cfg.works)}
            for p in n.places:
                if p not in n.aside and not any(covers(o, p) for o in own):
                    found |= self.cfg.declared(*p)
            todo += [e.dst for e in self.out(k) if e.rel in SUPPORT and not e.idea]
            if not circular:
                found |= self.cfg.series & set(n.parents)
                todo += n.parents
        return found

    def flagged(self, weak):
        """Announcements on the chain above a weakened statement; stops at everything that is not support (D13)."""
        up = defaultdict(list)
        for e in self.edges:
            up[e.dst].append(e)
        seen, todo, out = {weak}, [weak], set()
        while todo:
            for e in up[todo.pop()]:
                if e.rel == "announces":
                    out.add(e.src)
                elif e.rel in SUPPORT and e.src not in seen:
                    seen.add(e.src)
                    todo.append(e.src)
        return out


# ---------------------------------------------------------------- corners and memory into the graph

def address(cfg, corner, raw):
    """Key of an address: `<corner>:<id>`, `memory:<fact>`, `asrp:fact/<fact>`, `asrp:<repo>/<path>#<id>`, local id."""
    raw = str(raw)
    if raw == "closed" or OLD_FORM.search(raw):
        return "closed"
    if raw.startswith("asrp:"):
        head, _, frag = raw[5:].partition("#")
        frag = frag.replace("%23", "#")
        if head.startswith("fact/"):
            return "memory:" + head[5:] + (f"#{frag}" if frag else "")
        repo = head.split("/", 1)[0]
        if repo == "ASRP_All_Memory":
            return "memory:" + frag
        if repo not in cfg.by_repo and not cfg.closed:
            return "closed"
        return f"{cfg.by_repo.get(repo, repo)}:{frag}"
    if ":" not in raw:
        return f"{corner}:{raw}"
    head, rest = raw.split(":", 1)
    if head in ("memory", "fact"):
        return "memory:" + rest
    if head in cfg.corners:
        return raw
    if cfg.closed:
        return raw                              # a closed report may name it; it stays "not checked"
    return "closed"                             # a corner that is not on the public list: never named again


def _line(text, ident):
    m = re.search(rf"(?m)^\s*(?:-\s+)?id:\s*['\"]?{re.escape(ident)}['\"]?\s*(?:#.*)?$", text or "")
    return text.count("\n", 0, m.start()) + 1 if m else 0


def _yes(v):
    return v is True or str(v).lower() == "yes"


def shape(gr, corner):
    """Structure of knowledge/grounds.yaml without jsonschema (CI has none). rules/knowledge/grounds.schema.json says the same."""
    bad = []

    def keys(x, where, need, may):
        if not isinstance(x, dict):
            bad.append(f"{where}: must be a mapping")
            return False
        bad.extend(f"{where}: `{k}` is missing" for k in need if k not in x)
        bad.extend(f"{where}: unknown field `{k}`" for k in x if k not in (*need, *may))
        return all(k in x for k in need)

    def items(x, name):
        if name not in x:
            return []
        v = x[name]
        if not isinstance(v, list):
            bad.append(f"{name}: must be a list")
            return []
        return v

    def ident(x):
        i = x.get("id") if isinstance(x, dict) else None
        if isinstance(x, dict) and "id" in x and not LOCAL.fullmatch(str(i)):
            bad.append("grounds.yaml: an id is a local kebab-case id of this corner; the value is not printed")
        return shown(i)

    def word(x, name, where, rx=None):
        v = x.get(name)
        if name in x and rx is DATE and type(v).__name__ == "date":
            return                              # YAML reads an unquoted 2026-12-24 as a date
        if name in x and not (isinstance(v, str) and (rx or re.compile(r".+", re.S)).fullmatch(v)):
            bad.append(f"{where}: `{name}` has a wrong value")

    def pair(x, where, rx=None):
        if not isinstance(x, dict) or not x or set(x) - {"en", "ru"}:
            bad.append(f"{where}: must be {{en, ru}}")
        elif rx and any(v is not None and not (isinstance(v, str) and rx.fullmatch(v)) for v in x.values()):
            bad.append(f"{where}: a hash is `h1:` and 64 hex digits")
        elif not rx and (not any(x.values()) or any(v is not None and not (isinstance(v, str) and v.strip()) for v in x.values())):
            bad.append(f"{where}: must be a text")

    def grounds(x, where):
        for n, g in enumerate(items(x, "grounds")):
            w = f"{where} ground {n + 1}"
            if not keys(g, w, ("rel", "target"), ("pin", "key", "checked", "note_en", "note_ru")):
                continue
            if g["rel"] not in TYPES:
                bad.append(f"{w}: unknown link type")
            if g["target"] == "closed":
                if not KEY.fullmatch(str(g.get("key"))):
                    bad.append(f"{w}: a closed target needs `key: g-<12 hex>`")
                if "pin" in g:
                    bad.append(f"{w}: a closed target carries no pin")
            elif "key" in g:
                bad.append(f"{w}: `key` is only for a closed target")
            if g.get("pin") is not None and keys(g["pin"], w + " pin", ("commit", "sha"), ()):
                if not COMMIT.fullmatch(str(g["pin"]["commit"])):
                    bad.append(f"{w}: pin.commit is 40 hex digits")
                pair(g["pin"]["sha"], w + " pin.sha", SHA)
            c = g.get("checked")
            if c is not None and keys(c, w + " checked", ("by", "at", "verdict"), ("accepts", "note_en", "note_ru")):
                word(c, "by", w + " checked")
                word(c, "at", w + " checked", DATE)
                if c["verdict"] not in ("proposed", "holds"):
                    bad.append(f"{w}: checked.verdict is proposed or holds")

    if not keys(gr, "grounds.yaml", ("standard", "corner"), ("enforce", "marks", "statements", "edges", "retired")):
        return bad
    if gr["standard"] != "asrp-knowledge/1.4":
        bad.append("grounds.yaml: standard is asrp-knowledge/1.4")
    if gr["corner"] != corner:
        bad.append("grounds.yaml: corner differs from the repository")
    if gr.get("enforce", "warn") not in ("warn", "error"):
        bad.append("grounds.yaml: enforce is warn or error")
    for m in items(gr, "marks"):
        w = f"mark {ident(m)}"
        if keys(m, w, ("id", "at", "sha"), ()):
            word(m, "at", w)
            pair(m["sha"], w, SHA)
    for s in items(gr, "statements"):
        w = f"statement {ident(s)}"
        if not keys(s, w, ("id", "at", "kind", "basis"), ("field", "text", "stage", "grounds", "note_en", "note_ru")):
            continue
        word(s, "at", w)
        if not re.fullmatch(r"s-[a-z0-9][a-z0-9-]*", str(s["id"])):
            bad.append(f"{w}: an id of a statement is s-<kebab-case>")
        if s["kind"] not in KINDS or s["basis"] not in BASIS or s.get("stage") not in (None, *STAGES):
            bad.append(f"{w}: unknown kind, basis or stage")
        f = s.get("field")
        if f is not None and not (isinstance(f, str) or isinstance(f, list) and 1 <= len(f) <= 2 and all(isinstance(x, str) for x in f)):
            bad.append(f"{w}: field is one path or [en path, ru path]")
        if "text" in s:
            pair(s["text"], w + " text")
            if f is None and not str(s["at"]).endswith(".md"):
                bad.append(f"{w}: `text` without `field` is only for a Markdown file")
        grounds(s, w)
    for e in items(gr, "edges"):
        w = f"edges {ident(e)}"
        if keys(e, w, ("id",), ("stage", "grounds", "note_en", "note_ru")):
            if e.get("stage") not in (None, *STAGES):
                bad.append(f"{w}: unknown stage")
            grounds(e, w)
    for r in items(gr, "retired"):
        w = f"retired {ident(r)}"
        if keys(r, w, ("id", "at", "reason"), ("replaced_by",)):
            word(r, "at", w, DATE)
    return bad


def add_corner(g, corner, tree, full=False):
    """Records and links of one corner. `full`: also report its own problems (the repository under check)."""
    cfg = g.cfg
    say = lambda rule, sev, msg: g.problems.append((corner, rule, sev, msg)) if full else None
    get = lambda name: [p for p in tree.under(f"knowledge/{name}/") + [f"knowledge/{name}.yaml"] if p in tree.files]
    key = lambda i: f"{corner}:{i}"
    data = {}
    tree.prefetch([p for p in tree.files if p.startswith("knowledge/") and p.endswith(".yaml") and "/runs/" not in p])
    for name in ("sources", "findings", "argument", "claims", "documents", "grounds"):
        for p in ([f"knowledge/{name}.yaml"] if f"knowledge/{name}.yaml" in tree.files else []) if name in ("argument", "claims", "grounds") else get(name):
            try:
                data[p] = (name, load_yaml(tree.read(p)))
            except yaml.YAMLError:
                raise NotChecked(f"{p} is not valid YAML")
    part = lambda name: [(p, d) for p, (n, d) in data.items() if n == name]

    def link(src, rel, target, pin, home, idea=False, **kw):
        if rel is None:
            say("K1", "error", f"{home}: unknown relation in {src.split(':', 1)[1]}")
            return
        dst = address(cfg, corner, target)
        if dst == "closed" and str(target) != "closed" and home.endswith("grounds.yaml") and not OLD_FORM.search(str(target)):
            say("K29", "error", f"{home}: {src.split(':', 1)[1]}: the corner of a target is unknown; a closed target is `closed` with a key")
        elif dst == "closed" and str(target) != "closed":
            sev = "error" if cfg.k31 == "error" else "warning"
            say("K31", sev, f"{home}: {src.split(':', 1)[1]}: id or old form of a closed claim; write `target: closed` with a key")
        g.edges.append(Edge(src, rel, dst, pin, home, idea, **kw))

    sources = {}
    for p, d in part("sources"):
        for s in d.get("sources") or []:
            sources[s["id"]] = s
            ids = {k: v for k, v in (s.get("ids") or {}).items() if v}
            own = s.get("publisher_affiliation") != "independent" or s.get("asrp_ref") or \
                s.get("kind") in ("own-publication", "internal-experiment", "asrp-study")
            ref = f"doi:{ids['doi']}" if ids.get("doi") else str(ids.get("url") or "")
            root = cfg.outside(ref) if ref else None
            if own and not (root and ids.get("doi") and str(ids["doi"]).lower() in cfg.dois):
                root = None
            elif not own and not root and not ref and s.get("kind") not in ("tradition", "personal-experience", "oral-teaching", "unspecified"):
                root = f"src:{corner}/{s['id']}"
            weak = _yes(s.get("retracted")) or (s.get("followup") or {}).get("status") in ("failed-replication", "retracted")
            text = {"title": s.get("title"), "ids": ids, "retracted": str(s.get("retracted"))}
            g.add(Node(key(s["id"]), text, None, "source", "weak" if weak else "sound",
                       outside=frozenset({root} if root else ()), at=f"{p}:{s['id']}"), corner)
    for p, d in part("findings"):
        for f in d.get("findings") or []:
            places, backed, outside, bad = set(), set(), set(), f.get("record_status") == "refuted"
            for ev in f.get("evidence") or []:
                loc = LINES.sub("", str(ev.get("locator", "")))
                if loc in tree.files:
                    places.add((corner, loc))
                    if ev.get("relation", "supports") == "supports":
                        backed.add((corner, loc))
                n = g.nodes.get(key(str(ev.get("source"))))
                if n and n.kind == "source" and ev.get("relation", "supports") == "supports":
                    outside |= n.outside
                    bad = bad or n.own == "weak"
            g.add(Node(key(f["id"]), f.get("claim_en"), f.get("claim_ru"), "finding", "weak" if bad else "sound",
                       f.get("evidence_level"), frozenset(places), frozenset(outside), at=f"{p}:{f['id']}",
                       aside=frozenset(places - backed)), corner)
    for p, a in part("argument"):
        t = a.get("thesis") or {}
        for x in [t, *(a.get("premises") or [])]:
            if not x.get("id"):
                continue
            g.add(Node(key(x["id"]), x.get("claim_en"), x.get("claim_ru"), "thesis" if x is t else "premise", at=f"{p}:{x['id']}"), corner)
            for r in x.get("rests_on") or []:
                link(key(x["id"]), RESTS.get(r["relation"]), r["finding"], r.get("pin"), p, r["relation"] == "hypothesis_source")
            if x is not t and x.get("critical"):
                g.edges.append(Edge(key(t["id"]), "relies_on", key(x["id"]), None, p + "#critical"))
    for p, d in part("claims"):
        for c in d.get("claims") or []:
            g.add(Node(key(c["id"]), c.get("claim_en"), c.get("claim_ru"), "claim", at=f"{p}:{c['id']}"), corner)
            for m in c.get("members") or []:
                link(key(c["id"]), MEMBER.get(m["relation"]), m["finding"], m.get("pin"), p, m["relation"] == "hypothesis_source", key=m.get("key"))
    docs = [(p, x) for p, d in part("documents") for x in (d.get("documents") or ([d["document"]] if d.get("document") else []))]
    by_path = {str(x.get("path", "")).rstrip("/"): x["id"] for _, x in docs}
    for p, x in docs:
        me = key(x["id"])
        g.add(Node(me, x.get("thesis_en"), x.get("thesis_ru"), "material", places=frozenset({(corner, str(x.get("path", "")))}), at=f"{p}:{x['id']}"), corner)
        for r in x.get("rests_on") or []:
            link(me, RESTS.get(r["relation"]), r["finding"], r.get("pin"), p, r["relation"] == "hypothesis_source")
        for l in x.get("links_research") or []:     # the subject is the finding; the document is only context
            link(key(l["finding"]) if l.get("finding") else me, RESEARCH.get(l["relation"]), l["target"], l.get("pin"), p,
                 l["relation"] == "hypothesis_source", key=l.get("key"))
        for l in x.get("links_internal") or []:
            t = str(l.get("document", "")).rstrip("/")
            t = by_path.get(t, t)
            if key(t) in {key(i) for i in by_path.values()}:
                link(me, INTERNAL.get(l["relation"]), t, l.get("pin"), p)
        for l in x.get("links_other_hubs") or []:
            if re.match(r"[a-z0-9][a-z0-9.-]*:\S", str(l.get("target"))) and str(l["target"]).split(":")[0] in cfg.corners:
                link(me, OTHER.get(l["relation"]), l["target"], l.get("pin"), p)
        for l in x.get("links_code") or []:
            link(me, CODE.get(l["relation"]), l["target"], l.get("pin"), p)
    for p, gr in part("grounds"):
        for n in repeated_keys(tree.read(p)) if full else ():
            say("K1", "error", f"{p}:{n}: a key is written twice in one record; the first value would be lost")
        _grounds(g, corner, tree, p, gr, link, say)
    g.read[corner] = tree.commit
    return data


def _grounds(g, corner, tree, p, gr, link, say):
    key = lambda i: f"{corner}:{i}"
    bad = shape(gr, corner)
    for b in bad:
        say("K1", "error", f"{p}: {b}")
    if bad:                                     # a malformed file is not half-read
        g.unread.setdefault(corner + " grounds.yaml", "malformed")
        return
    marks, stm = gr.get("marks") or [], gr.get("statements") or []
    files, seen_bad = {}, set()

    def text_of(at, i, sha=None):
        """[en, ru] fragments of mark `i`. A language is None, and not required, when its file does not exist or when
        marks.sha says null for it: a repository with Russian texts only is not a difference between languages."""
        got = []
        absent = [x for x in ("en", "ru") if sha is not None and sha.get(x) is None]
        only_ru = at.endswith((".ru.md", "_ru.md")) or "en" in absent
        for lang, path in (("en", at), ("ru", twin(at))):       # null is for a text that does not exist, not for one left out
            if lang in absent and twin(at) != at and twin(at) in tree.files and tree.read(path) and i in fragments(tree.read(path))[0]:
                say("K26", "error", f"{path}: mark {shown(i)} stands here, but its sha.{lang} is null")
        for lang, path in (("en", at), ("ru", at if only_ru and twin(at) not in tree.files else twin(at))):
            if lang == "en" and only_ru or lang in absent:
                got.append(None)
                continue
            if path not in files:
                t = tree.read(path)
                files[path] = None if t is None else fragments(t)
                if t is not None and path not in seen_bad:
                    seen_bad.add(path)
                    for b in files[path][1]:
                        say("K26", "error", f"{path}: {b}")
            f = files[path]
            if f is None:
                if lang == "en" or only_ru or sha:
                    say("K26", "error", f"{p}: {i}: file {path} does not exist")
                got.append(None)
            else:
                got.append(f[0].get(i))
                if i not in f[0]:
                    say("K26", "error", f"{path}: mark {i} is missing")
        return got

    ids = [x["id"] for x in stm]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        say("K27", "error", f"{p}: id {i} is used twice")
    for s in stm:
        if "field" in s or not str(s["at"]).endswith(".md"):
            en, ru = _field(tree, p, s, say)
        elif s.get("text"):                     # a file that must not carry marks (protected originals)
            en, ru = _quoted(tree, p, s, say)
        else:
            en, ru = text_of(s["at"], s["id"])
        g.add(Node(key(s["id"]), en, ru, "statement", places=frozenset({(corner, s["at"])}), at=f"{p}:{s['id']}", basis=s["basis"]), corner)
    for m in marks:
        en, ru = text_of(m["at"], m["id"], m["sha"] or {})
        if en is None and ru is None and not any((m["sha"] or {}).values()):
            say("K26", "error", f"{p}: mark {m['id']} has no hash in any language")
        n = g.nodes.get(key(m["id"]))
        if n is None:
            say("K26", "error", f"{p}: mark {m['id']} names no record of this corner")
            continue
        if (corner, m["at"]) not in n.places:   # the sentence stands here: this file neither grounds its record nor adds an origin
            n.places |= {(corner, m["at"])}
            n.aside |= {(corner, m["at"])}
        for lang, path in (("en", m["at"]), ("ru", twin(m["at"]))):
            if (m["sha"] or {}).get(lang) is None and twin(m["at"]) != m["at"] and twin(m["at"]) in tree.files:
                say("K26", "warning", f"{path}: the {lang} text exists, but {m['id']} has no mark and no sha.{lang} there")
        for lang, now in (("en", h1(en)), ("ru", h1(ru))):
            if now != (m["sha"] or {}).get(lang) and now:
                say("K32", "error", f"{m['at']}: the {lang} sentence of {m['id']} changed; compare it with its record and renew marks.sha")
    declared = {x["id"] for x in marks + stm}
    for path, f in files.items():
        for i in sorted(set(f[0]) - declared if f else ()):
            say("K26", "error", f"{path}: mark {shown(i)} is not declared in grounds.yaml")
    for s in stm + (gr.get("edges") or []):
        if key(s["id"]) not in g.nodes:
            say("K26", "error", f"{p}: edges names no record of this corner: {s['id']}")
            continue
        for x in s.get("grounds") or []:
            link(key(s["id"]), x["rel"], x["target"], x.get("pin"), p, checked=x.get("checked") or {}, key=x.get("key"))
    gone = {r["id"]: r.get("replaced_by") for r in gr.get("retired") or []}
    g.retired.update({key(i): new for i, new in gone.items()})
    for i in gone:
        if key(i) in g.nodes:
            say("K27", "error", f"{p}: retired id {i} is used again")
        seen, k = set(), i
        while k in gone and k not in seen:
            seen.add(k)
            k = gone[k]
        if k in seen:
            say("K27", "error", f"{p}: replaced_by of {i} forms a cycle")


def _quoted(tree, p, s, say):
    """`text` without `field`: a verbatim part of a Markdown file or of its language twin; no mark is needed."""
    at = s["at"]
    twins = {at, twin(at), re.sub(r"_en\.md$", "_ru.md", at), re.sub(r"_ru\.md$", "_en.md", at), re.sub(r"\.md$", "_ru.md", at),
             re.sub(r"\.ru\.md$", ".md", at), re.sub(r"\.ru\.md$", ".en.md", at), re.sub(r"/en/", "/ru/", at)}
    if at not in tree.files:
        say("K26", "error", f"{p}: {s['id']}: file does not exist")
        return None, None
    whole = [norm(tree.read(x)) for x in sorted(twins) if x in tree.files]
    out = []
    for lang in ("en", "ru"):
        part = s["text"].get(lang)
        if part is not None and not any(norm(str(part)) in w for w in whole):
            say("K26", "error", f"{p}: {s['id']}: text.{lang} does not stand in {at} or its language twin")
        out.append(part)
    return tuple(out)


def _field(tree, p, s, say):
    text = tree.read(s["at"])
    if text is None or "field" not in s:
        say("K26", "error", f"{p}: {s['id']}: " + ("file does not exist" if text is None else "a data file needs `field`"))
        return None, None
    names = s["field"] if isinstance(s["field"], list) else [s["field"]]
    try:
        data = load_yaml(text)
    except yaml.YAMLError:
        raise NotChecked(f"{s['at']} is not valid YAML")
    vals = [select(data, n) for n in names]
    for n, v in zip(names, vals):
        if v is None:
            say("K26", "error", f"{p}: {s['id']}: field {n} does not exist in {s['at']}")
    en, ru = vals[0], vals[1] if len(vals) > 1 else None
    if len(vals) == 1 and re.search(r"_ru(\[|$)", names[0]):
        en, ru = None, vals[0]
    for lang, whole in (("en", en), ("ru", ru)) if s.get("text") else ():
        part = s["text"].get(lang)
        if part is None:
            continue
        if whole is None or norm(str(part)) not in norm(str(whole)):
            say("K26", "error", f"{p}: {s['id']}: text.{lang} does not stand in the field")
        if lang == "en":
            en = part
        else:
            ru = part
    return en, ru


def add_memory(g, tree, only=None, closed=False):
    """Public facts and theses. `only`: names of fact files (an older commit needs just the cited ones).
    `closed`: the tree is the closed module; it is read only while a closed repository is checked (--closed)."""
    home = "private/" if closed else ""
    cfg = g.cfg
    tree.prefetch([p for p in tree.under("brain/facts/", "brain/vnext-theses/") if only is None or Path(p).stem in only])
    for p in tree.under("brain/facts/"):
        if only is not None and Path(p).stem not in only:
            continue
        d = load_yaml(tree.read(p))
        if not closed and d.get("visibility", "public") != "public":
            continue
        for f in d.get("facts") or []:
            if not closed and f.get("visibility", "public") != "public":
                continue
            refs = [str(r) for r in [f.get("source"), *(f.get("also") or [])] if r]
            par = [str(x) for x in f.get("derived_from") or []]
            places = {x for x in map(cfg.place, refs) if x}
            outside = {x for x in map(cfg.outside, [r for r in refs if r.startswith("http")]) if x}
            st = str(f.get("status"))
            g.add(Node("memory:" + f["id"], f.get("claim"), None, "fact", "weak" if st in WEAK else "unsettled" if st == "open" else "sound",
                       places=frozenset(places), outside=frozenset(outside),
                       parents=tuple(x if x in cfg.series else "memory:" + x for x in par if x in cfg.series or ":" not in x), at=f"{home}{p}:{f['id']}"), "memory")
    for p in tree.under("brain/vnext-theses/"):
        if only is not None and Path(p).stem not in only:
            continue
        for s in load_yaml(tree.read(p)).get("statements") or []:
            parent = g.nodes.get("memory:" + s["statement"])
            for t in s.get("theses") or [] if parent else []:
                g.add(Node("memory:" + t["id"], t.get("text_en"), None, "fact", parent.own, places=parent.places,
                           outside=parent.outside, parents=parent.parents, at=f"{p}:{t['id']}"), "memory")
    g.read["private" if closed else "memory"] = tree.commit


def heir(k, nodes, step):
    """The living record at the end of a chain of replacements; None when the chain ends nowhere or in itself."""
    seen = set()
    while k and k not in nodes:
        if k in seen:
            return None
        seen.add(k)
        k = step(k)
    return k or None


def fact_aliases(cfg, rows):
    """{retired fact: the fact that replaced it, or None} of rules/id-aliases.yaml (rules/schema.md)."""
    rows = [r for r in rows if isinstance(r, dict) and r.get("kind") == "fact" and r.get("id")] if isinstance(rows, list) else []
    by = {f"memory:{r['id']}": str(r.get("superseded_by") or "") for r in rows}
    return {k: address(cfg, "memory", v) if v else None for k, v in by.items()}


def add_registry(g, entries):
    """ADR-0016 entries: a side may name a graph address in `statement` (ADR-0018 D13)."""
    for e in entries or []:
        sides = [s for s in e.get("sides") or [] if isinstance(s, dict)]
        if any(s.get("withheld") for s in sides):
            continue                            # nothing is derived in public
        st = str(e.get("status"))
        for s in sides:
            k = address(g.cfg, "", s["statement"]) if s.get("statement") else None
            if not k or k == "closed":
                continue
            if st == "open":
                g.disputed.add(k)
            elif st in ("resolved:A", "resolved:B") and st[-1] != s.get("label"):
                g.losing.add(k)
    g._standing = None


# ---------------------------------------------------------------- inputs

class Inputs:
    PATTERNS = ("/knowledge/*.yaml", "/knowledge/findings/", "/knowledge/sources/", "/knowledge/documents/")
    MEMORY = ("/brain/facts/", "/brain/vnext-theses/", "/brain/evidence.yaml", "/brain/conflicts.yaml", "/rules/")

    def __init__(self, base=None, cache=None, offline=False):
        self.base, self.cache, self.offline = Path(base) if base else None, Path(cache), offline

    def clone(self, repo, patterns=PATTERNS):
        """Directory of a clone and the ref of its main."""
        if self.base and (self.base / repo / ".git").exists():
            d = self.base / repo
            has = subprocess.run(["git", "-C", str(d), "rev-parse", "-q", "--verify", "origin/main"], capture_output=True).returncode == 0
            return d, "origin/main" if has else "HEAD"
        if self.offline:
            raise NotChecked("no clone")
        d = self.cache / repo
        if not d.exists():
            r = subprocess.run(["git", "clone", "-q", "--filter=blob:none", "--no-checkout", f"https://github.com/{ORG}/{repo}", str(d)],
                               capture_output=True, env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1", "GIT_TERMINAL_PROMPT": "0"})
            if r.returncode:
                raise NotChecked("clone failed")
            _git(d, "sparse-checkout", "set", "--no-cone", *patterns)
            _git(d, "checkout", "-q")           # fetches the needed file contents in one request
        return d, "origin/main"


def build(cfg, inputs, under_check=None, worktree=False, corners=None):
    """Graph of memory and all public corners. `under_check`: (corner, dir) read at its HEAD instead of main."""
    g = Graph(cfg)
    want = [k for k in (corners or cfg.corners) if cfg.readable(k)]
    trees = {}

    def tree(k):
        try:
            if under_check and k == under_check[0]:
                return k, Tree(under_check[1], "HEAD", worktree)
            d, ref = inputs.clone(cfg.corners[k]["repo"])
            return k, Tree(d, ref)
        except (NotChecked, OSError) as e:
            return k, e

    with ThreadPoolExecutor(6) as ex:
        trees = dict(ex.map(tree, want))
    # DOIs of ASRP's own works, over all corners: none of them is an outside source
    own = set()
    for k, t in trees.items():
        if isinstance(t, Tree):
            for p in t.under("knowledge/sources"):
                try:
                    rows = load_yaml(t.read(p)).get("sources") or []
                    rows = [s for s in rows if isinstance(s, dict)]
                except (yaml.YAMLError, AttributeError, TypeError):
                    continue                    # add_corner reports the corner as not checked
                for s in rows:
                    if s.get("publisher_affiliation") in ("asrp-affiliated", "author-affiliated") and (s.get("ids") or {}).get("doi"):
                        own.add(str(s["ids"]["doi"]).lower())
    cfg.own_dois = own
    try:
        mem = Tree(cfg.memory, "HEAD", worktree=True)
        add_memory(g, mem)
        g.retired.update(fact_aliases(cfg, load_yaml(mem.read("rules/id-aliases.yaml"))))
        add_registry(g, load_yaml(mem.read("brain/conflicts.yaml")).get("entries"))
    except (NotChecked, OSError, yaml.YAMLError):
        g.unread["memory"] = "cannot be read"
    if cfg.closed:
        try:
            if not (cfg.memory / "private/.git").exists():      # an empty folder would answer for the repository around it
                raise NotChecked("closed module is not checked out")
            add_memory(g, Tree(cfg.memory / "private", "HEAD", worktree=True), closed=True)
        except (NotChecked, OSError, yaml.YAMLError):
            g.unread["memory"] = "the closed module cannot be read"
    for k, t in trees.items():
        try:
            if not isinstance(t, Tree):
                raise NotChecked(str(t))
            add_corner(g, k, t, full=bool(under_check) and k == under_check[0])
        except (NotChecked, AttributeError, TypeError, KeyError, ValueError) as e:   # a list instead of a mapping, a record without an id
            g.unread[k] = str(e) if isinstance(e, NotChecked) else "a record file has a wrong form"
            g.nodes = {n: v for n, v in g.nodes.items() if not n.startswith(k + ":")}       # no half-read corner
            g.edges = [x for x in g.edges if not x.src.startswith(k + ":")]
            g._standing = g._n = None
    g.trees = {k: t for k, t in trees.items() if isinstance(t, Tree)}
    return g


# ---------------------------------------------------------------- grounds-check

def corner_of(d, cfg):
    p = Path(d) / "knowledge"
    for f in [p / "grounds.yaml", *sorted(p.glob("*.yaml"))]:
        m = re.search(r"(?m)^corner:\s*['\"]?([a-z0-9-]+)", f.read_text(encoding="utf-8")) if f.exists() else None
        if m:
            return m.group(1)
    return None


def check(cfg, inputs, hub, worktree=False):
    """(errors, warnings, findings, not checked, numbers). Findings never block: they are the list for a recheck."""
    corner = corner_of(hub, cfg)
    if corner not in cfg.corners:
        raise NotChecked("the repository has no knowledge/ corner listed in rules/repos.yaml (a closed repository needs --closed)")
    g = build(cfg, inputs, (corner, hub), worktree)
    if corner in g.unread:
        raise NotChecked(g.unread[corner])
    err = [f"{r} {m}" for c, r, s, m in g.problems if c == corner and s == "error"]
    warn = [f"{r} {m}" for c, r, s, m in g.problems if c == corner and s != "error"]
    finds, skipped = [], [f"{k}: {why}" for k, why in sorted(g.unread.items())]
    tree = g.trees[corner]
    gr = load_yaml(tree.read("knowledge/grounds.yaml"))
    malformed = f"{corner} grounds.yaml" in g.unread
    if malformed:                               # its errors are already reported
        gr = {}
    strict = gr.get("enforce") == "error"
    st = g.standings()
    mine = [e for e in g.edges if e.src.startswith(corner + ":") and not e.home.endswith("#critical")]
    local = lambda k: k.split(":", 1)[1]
    where = lambda e: f"{e.home}:{_line(tree.read(e.home), local(e.src))} {local(e.src)}"

    # K28: one link, one home
    homes = defaultdict(list)
    for e in mine:
        if e.dst != "closed":
            homes[e.src, e.rel, e.dst].append(e)
    for (_, rel, _), es in homes.items():
        if len(es) > 1 and any(e.home.endswith("grounds.yaml") for e in es):
            err.append(f"K28 {where(es[-1])}: the same {rel} link is written {len(es)} times")

    used = defaultdict(int)
    for e in mine:
        if e.dst == "closed" and e.key:
            used[e.key] += 1
    err += [f"K29 knowledge: a closed key is used {n} times; a key belongs to one link" for n in used.values() if n > 1]

    # pins, state, standing
    old, unproven = {}, set()
    for e in mine:
        state, sd = g.state(e), st.get(e.dst)
        if e.dst == "closed":
            if e.rel in SUPPORT and not e.idea:
                finds.append(f"{where(e)}: {e.rel} a closed ground: it cannot be checked in public and does not count")
            continue
        if state == "broken":
            (err if e.home.endswith("grounds.yaml") else warn).append(f"K29 {where(e)}: broken")
            continue
        if state == "not checked":
            if g.unreadable(e.dst):
                skipped.append(f"K29 {where(e)}: the target could not be read")
            continue
        if e.dst not in g.nodes:
            new = heir(e.dst, g.nodes, lambda k: g.retired.get(k) and address(cfg, k.split(":", 1)[0], g.retired[k]))
            name = new if new and new.startswith("memory:") else shown(local(new) if new else g.retired.get(e.dst))
            finds.append(f"{where(e)}: recheck, {e.dst} was retired" + (f" and replaced by {name}" if g.retired.get(e.dst) else ""))
            continue
        if e.pin:
            if not isinstance(e.pin, dict) or not COMMIT.fullmatch(str(e.pin.get("commit"))) or not isinstance(e.pin.get("sha"), dict):
                err.append(f"K29 {where(e)}: malformed pin")
                continue
            why = _pin_true(g, inputs, e, old)
            if why:
                unproven.add(id(e))
                (skipped if why.startswith("not checked") else err).append(f"K29 {where(e)}: {why}")
        elif strict:
            err.append(f"K29 {where(e)}: the link has no pin")
        elif e.home.endswith("grounds.yaml"):
            warn.append(f"K29 {where(e)}: the link has no pin")
        if state == "recheck":
            finds.append(f"{where(e)}: recheck, the text of {e.dst} changed since the pin")
        elif state == "translation":
            warn.append(f"{where(e)}: only the Russian text of {e.dst} changed; compare the translation")
        if e.rel in SUPPORT and not e.idea and sd == "weak":
            finds.append(f"{where(e)}: recheck, {e.rel} a weak ground {e.dst}")
        elif e.rel in SUPPORT and not e.idea and sd == "unsettled" and e.pin:
            warn.append(f"{where(e)}: {e.dst} is unsettled")

    # K30: basis against the origin check
    numbers = defaultdict(int)
    for k, n in g.nodes.items():
        if not (k.startswith(corner + ":") and n.basis):
            continue
        numbers["statements"] += 1
        numbers[n.basis] += 1
        sup = [e for e in g.out(k) if e.rel in SUPPORT and not e.idea]
        roots = {e.dst: g.roots(k, e.dst) for e in sup if e.dst in g.nodes}
        good = [e for e in sup if roots.get(e.dst) and st.get(e.dst) != "weak" and g.state(e) == "ok" and id(e) not in unproven]
        if any(e.checked.get("verdict") == "holds" and st.get(e.dst) == "sound" for e in good):     # ADR-0018 D10
            numbers["verified"] += 1
        at = f"knowledge/grounds.yaml:{_line(tree.read('knowledge/grounds.yaml'), local(k))} {local(k)}"
        unknown = any(g.unreadable(e.dst) for e in sup)
        if n.basis == "grounded" and not any(roots.values()):
            if unknown:
                skipped.append(f"K30 {at}: a ground could not be read")
            elif all(g.retired.get(e.dst) and e.dst not in g.nodes and not e.dst.startswith(corner + ":") for e in sup) and sup:
                warn.append(f"K30 {at}: a ground was retired; it does not count until it is checked again")
            elif not sup:
                err.append(f"K30 {at}: basis is grounded, but no link supports it")
            elif all(e.dst == "closed" for e in sup):
                warn.append(f"K30 {at}: basis is grounded on closed grounds only; it is not counted")
            else:
                err.append(f"K30 {at}: basis is grounded, but no ground reaches a primary source (circular or undeclared)")
        elif n.basis != "grounded" and sup and not any(roots.values()):
            warn.append(f"K30 {at}: no ground reaches a primary source")
        elif n.basis == "missing" and good:
            warn.append(f"K30 {at}: basis is missing, but a checked ground reaches a primary source")
        for r in cfg.roots:                     # a specification is a root only at a known version
            if r.get("pin_required") and any(r["root"] in roots.get(e.dst, ()) and not e.pin for e in sup):
                err.append(f"K29 {at}: a ground on {r['root']} needs a pin")

    # K33: dates and stages come from the owner hub (ADR-0013 D1), never from a channel that announces them
    for s in gr.get("statements") or [] if isinstance(gr.get("statements"), list) else []:
        f = s.get("field") if isinstance(s, dict) else None
        names = f if isinstance(f, list) else [f or ""]
        if any(re.search(r"(?:^|[._\]])(?:date|stage|status|filed|granted|published)(?:_\w+)?$", str(n)) for n in names):
            for e in g.out(f"{corner}:{s['id']}"):
                if e.rel in SUPPORT and cfg.corners.get(e.dst.split(":", 1)[0], {}).get("kind") == "channel":
                    err.append(f"K33 {where(e)}: a date or stage rests on a channel, not on its owner hub")

    # K26, K31: the rest of the repository
    declared = {(x["id"], y) for x in (gr.get("marks") or []) + (gr.get("statements") or []) for y in (x["at"], twin(x["at"]))}
    texts_of = defaultdict(set)                 # id -> its declared texts, for copies in generated pages
    for x in (gr.get("marks") or []) + (gr.get("statements") or []):
        n = g.nodes.get(f"{corner}:{x['id']}")
        texts_of[x["id"]] |= {str(v) for v in (n.en, n.ru) if v is not None} if n and n.kind == "statement" else set()
        for y in {x["at"], twin(x["at"])} if x["at"].endswith(".md") else ():
            texts_of[x["id"]].add(fragments(tree.read(y) or "")[0].get(x["id"]))
    closed_at = defaultdict(int)
    texts = [p for p in sorted(tree.files) if p.endswith((".md", ".yaml")) and not p.startswith(("knowledge/files/", "knowledge/runs/", "tests/", "tools/"))]
    tree.prefetch(texts)
    for path in texts:
        t = tree.read(path)
        if path.endswith(".md") and "claim:" in t:
            t = CODE_SPAN.sub(lambda m: "\n" * m.group().count("\n"), t)      # an example of a mark is not a mark
            for i in sorted({i for m in OPEN.finditer(t) for i in m.group(1).split(",")} | {i for m in CLOSE.finditer(t) for i in m.group(1).split(",")}):
                if ":" in i:
                    closed_at[path, t.count("\n", 0, t.index(i)) + 1] += 1
                if malformed or (i, path) in declared:
                    continue
                if i in texts_of:               # a copy: a generated page carries the marks of its source
                    now = fragments(tree.read(path))[0].get(i)
                    if now is not None and not any(_copy(x, now) for x in texts_of[i] - {None}):
                        err.append(f"K32 {path}: the marked text of {i} differs from its declared text")
                else:
                    err.append(f"K26 {path}: mark {shown(i)} is not declared in grounds.yaml")
        for m in RECORD_ID.finditer(t):
            if m.group(1) not in cfg.corners and m.group(1) not in ("asrp", "memory", "fact", "claim"):
                closed_at[path, t.count("\n", 0, m.start()) + 1] += 1
        for m in re.finditer(r"\basrp:([\w.-]+)/[^\s#]*#", t):
            if m.group(1) not in cfg.by_repo and m.group(1) not in ("ASRP_All_Memory", "fact"):
                closed_at[path, t.count("\n", 0, m.start()) + 1] += 1
        for m in re.finditer(r"[a-z0-9]:" + OLD_FORM.pattern, t):
            closed_at[path, t.count("\n", 0, m.start()) + 1] += 1
    sev = err if cfg.k31 == "error" else warn
    sev += [] if cfg.closed else [f"K31 {p}:{n}: id or old form of a closed claim" for p, n in sorted(closed_at)]

    # C2: what this branch changes in records that others cite
    impact = _impact(g, inputs, corner, hub, tree)
    if isinstance(impact, str):
        skipped.append("C2 impact: " + impact)
    else:
        warn += impact
    numbers["links"] = len(mine)
    return sorted(set(err)), sorted(set(warn)), sorted(set(finds)), sorted(set(skipped)), dict(numbers), tree.commit


def _copy(source, text):
    """`text` is the source sentence; a template's {{NAME}} stands for any value."""
    parts = re.split(r"\{\{[^{}]*\}\}", norm(source))
    value = r"(?:[^\s.!?]|[.!?](?=\S))+(?: (?:[^\s.!?]|[.!?](?=\S))+){0,3}?"      # one to four words, `0.05` too; not a sentence
    return bool(re.fullmatch(value.join(map(re.escape, parts)), norm(text)))


def _at_commit(g, inputs, corner, commit, files=None):
    """Nodes of one corner (or of the cited fact files) at an older commit."""
    if corner in ("memory", "private"):
        d = g.cfg.memory / ("private" if corner == "private" else "")
    else:
        t = g.trees.get(corner)
        if t is None:
            raise NotChecked("no clone")
        d = t.dir
    try:
        tree = Tree(d, commit)
    except NotChecked:
        if inputs.offline or corner == "private":
            raise
        _git(d, "fetch", "-q", "--filter=blob:none", f"https://github.com/{ORG}/" +
             ("ASRP_All_Memory" if corner == "memory" else g.cfg.corners[corner]["repo"]), commit)
        tree = Tree(d, commit)
    h = Graph(g.cfg)
    if corner in ("memory", "private"):
        add_memory(h, tree, files, closed=corner == "private")
    else:
        add_corner(h, corner, tree)
    return h


def _pin_true(g, inputs, e, cache):
    """'' when the pinned commit contained the pinned text, else what is wrong."""
    corner, commit = e.dst.split(":", 1)[0], e.pin["commit"]
    n = g.nodes[e.dst]
    if n.at.startswith("private/"):             # a fact of the closed module is pinned to a commit of that module
        corner = "private"
    if commit == g.read.get(corner):
        now = n.sha
    else:
        stem = Path(n.at.split(":", 1)[0]).stem if corner in ("memory", "private") else ""
        k = (corner, commit, stem)
        if k not in cache:
            try:
                cache[k] = _at_commit(g, inputs, corner, commit, {stem} if stem else None)
            except (NotChecked, yaml.YAMLError):
                cache[k] = None
        if cache[k] is None:
            return "not checked: the pinned commit cannot be read"
        old = cache[k].nodes.get(e.dst)
        if old is None:
            return "the target did not exist at the pinned commit"
        now = old.sha
    was = e.pin["sha"]
    wrong = [x for x in ("en", "ru") if was.get(x) != now[x]]
    return f"pin.sha.{wrong[0]} is not the text of the target at the pinned commit" if wrong else ""


def _impact(g, inputs, corner, hub, tree):
    try:
        base = _git(hub, "merge-base", tree.commit, "origin/main").strip()
        before = _at_commit(g, inputs, corner, base)
    except (NotChecked, yaml.YAMLError):
        return "not checked (no base commit to compare with)"
    cited, out = defaultdict(set), []
    for e in g.edges:
        if e.dst.startswith(corner + ":") and not e.src.startswith(corner + ":"):
            cited[e.dst].add(e.src)
    for k, by in sorted(cited.items()):
        a, b = before.nodes.get(k), g.nodes.get(k)
        if a is None:
            continue
        what = "removes" if b is None else "changes the text of" if a.sha != b.sha else \
            "weakens" if g.standing(k) == "weak" and before.standing(k) != "weak" else \
            "lowers the level of" if LEVEL.get(b.level, 0) < LEVEL.get(a.level, 0) else ""
        if what:
            out.append(f"C2 this branch {what} {k}, cited by {', '.join(sorted(by))}")
    return out


# ---------------------------------------------------------------- memory's own part (check.py --schema)

def memory_part(root=HERE):
    """(errors, warnings) of rules/repos.yaml, the declared roots and, when the closed module is here, the closed keys."""
    err, warn = [], []
    root = Path(root)
    if not (root / "rules/repos.yaml").exists():
        return ["grounds: rules/repos.yaml is missing"], []
    cfg = Config(root)
    raw = load_yaml((root / "rules/repos.yaml").read_text(encoding="utf-8"))
    keys = [c.get("key") for c in raw.get("corners") or []]
    names = [n for c in raw.get("corners") or [] for n in (c.get("repo"), *(c.get("former") or []))]
    if raw.get("closed_ids", "warn") not in ("warn", "error"):
        err.append("grounds: closed_ids is warn or error")
    for c in raw.get("corners") or []:
        if set(c) - {"key", "repo", "former", "kind", "mounts", "human"} or not {"key", "repo", "kind"} <= set(c) or c.get("human", True) is not True:
            err.append(f"grounds: rules/repos.yaml: fields of {c.get('key')}")
        elif c["kind"] not in ("study", "hub", "journal", "channel"):
            err.append(f"grounds: rules/repos.yaml: kind of {c['key']}")
        elif c["repo"] not in cfg.public:           # do not repeat the name: it may be closed
            err.append("grounds: rules/repos.yaml lists a repository that is not in rules/public-repos.yaml")
        if c.get("key") in ("memory", "fact", "closed", "asrp"):
            err.append("grounds: rules/repos.yaml uses a reserved key")
    if len(set(keys)) != len(keys) or len(set(names)) != len(names):
        err.append("grounds: rules/repos.yaml: a key or a repository name is repeated")
    seen = set()
    for r in cfg.roots:
        if set(r) - {"root", "corner", "path", "doi", "pin_required", "note_en", "note_ru"} or not r.get("root") \
                or bool(r.get("path")) == bool(r.get("doi")) or bool(r.get("path")) != bool(r.get("corner")):
            err.append("grounds: brain/evidence.yaml roots: a root has `root` and either `corner` with `path`, or `doi`")
        elif str(r.get("doi", "")).startswith("10.66082"):
            err.append("grounds: brain/evidence.yaml roots: 10.66082 (ASRP Science) is our own imprint and never a root")
        elif r.get("corner") and r["corner"] not in cfg.corners:
            err.append("grounds: brain/evidence.yaml roots: unknown corner")
        elif re.search(r"(^|/)(README(\.ru)?\.md|guide|knowledge|press)(/|$)", r.get("path", "")):
            err.append(f"grounds: brain/evidence.yaml roots: {r['root']}: a README, a guide or a knowledge record is never a root")
        elif str(r["root"]).startswith("series:") and r["root"] not in cfg.series:
            err.append(f"grounds: brain/evidence.yaml roots: {r['root']} is not a series of any family")
        k = (r.get("corner"), r.get("path"), r.get("doi"))
        if k in seen:
            err.append("grounds: brain/evidence.yaml roots: a root is declared twice")
        seen.add(k)
    closed = root / "private/brain/closed-grounds.yaml"
    if closed.exists():
        for k, v in (load_yaml(closed.read_text(encoding="utf-8")).get("keys") or {}).items():
            if not KEY.fullmatch(str(k)) or not isinstance(v, dict) or not _address(v.get("address")) or not v.get("corner") or not v.get("subject"):
                err.append("grounds: closed module: a key needs corner, subject and address")   # the key itself is not printed
    return err, warn


def _address(v):
    """One address, or a list: one published link may stand for several closed ones."""
    v = v if isinstance(v, list) else [v]
    return bool(v) and all(isinstance(x, str) and x.strip() for x in v)


def closed_keys(cfg, corner, tree):
    """Closed links of a corner without an address in the closed module; None when the module is not here."""
    f = cfg.memory / "private/brain/closed-grounds.yaml"
    if not f.exists():
        return None
    known = load_yaml(f.read_text(encoding="utf-8")).get("keys") or {}
    g = Graph(cfg)
    add_corner(g, corner, tree)
    return [e for e in g.edges if e.dst == "closed" and e.key and (known.get(e.key) or {}).get("corner") != corner]


# ---------------------------------------------------------------- command line

def main(argv=None):
    ap = argparse.ArgumentParser(prog="grounds", description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("check", "pin", "memory"))
    ap.add_argument("args", nargs="*")
    for o in ("--base", "--memory", "--cache"):
        ap.add_argument(o)
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--worktree", action="store_true")
    ap.add_argument("--closed", action="store_true")
    a = ap.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="grounds-") as tmp:
        inputs = Inputs(a.base, a.cache or tmp, a.offline)
        try:
            memory = Path(a.memory) if a.memory else HERE if (HERE / "rules/repos.yaml").exists() else \
                inputs.clone("ASRP_All_Memory", Inputs.MEMORY)[0]
            if a.command == "memory":
                err, warn = memory_part(memory)
                print(*(f"ERROR {e}" for e in err), *(f"warn  {w}" for w in warn), f"grounds memory: {len(err)} errors", sep="\n")
                return bool(err)
            cfg = Config(memory, None if not a.closed or not a.args else
                         ("closed", Path(".")) if a.command == "pin" else (corner_of(a.args[0], None) or "", Path(a.args[0]).resolve()))
            if not cfg.corners:
                raise NotChecked("memory has no rules/repos.yaml")
            if a.command == "pin":
                return _pin(cfg, inputs, a.args)
            if len(a.args) != 1:
                ap.error("check needs the path of one repository")
            err, warn, finds, skipped, num, commit = check(cfg, inputs, Path(a.args[0]).resolve(), a.worktree)
            tree = Tree(Path(a.args[0]).resolve(), "HEAD", a.worktree)
            lost = closed_keys(cfg, corner_of(a.args[0], cfg), tree)
            if lost:
                warn.append(f"closed module: {len(lost)} closed links have no address there")
        except NotChecked as e:
            print(f"grounds-check {VERSION}: NOT CHECKED: {e}")
            return 2
    for title, rows in (("ERROR", err), ("RECHECK", finds), ("warn", warn), ("NOT CHECKED", skipped)):
        for r in rows:
            print(f"{title:12}{r}")
    open_ = any(r.startswith(("K29", "K30")) for r in skipped)      # unread grounds are not a passing result
    verdict = "FAILED" if err else "NOT CHECKED" if open_ else "OK"
    print(f"grounds-check {VERSION} {commit[:8]}{' (files on disk)' if a.worktree else ''}: {verdict}: {len(err)} errors, "
          f"{len(finds)} for recheck, {len(warn)} warnings, {len(skipped)} not checked · "
          + ", ".join(f"{k} {v}" for k, v in num.items()))
    return 1 if err else 2 if open_ else 0


def _pin(cfg, inputs, targets):
    keys = [address(cfg, "", t) for t in targets]
    g = build(cfg, inputs, corners={k.split(":", 1)[0] for k in keys} & set(cfg.corners))
    rc = 0
    for t, k in zip(targets, keys):
        n = g.nodes.get(k)
        if n is None:
            print(f"{t}: not found")
            rc = 1
            continue
        commit = g.read["private" if n.at.startswith("private/") else k.split(":", 1)[0]]
        s = {x: (f"'{v}'" if v else "null") for x, v in n.sha.items()}
        print(f"{t}  # {n.at} · {g.standing(k)}\n    pin: {{commit: {commit}, sha: {{en: {s['en']}, ru: {s['ru']}}}}}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
