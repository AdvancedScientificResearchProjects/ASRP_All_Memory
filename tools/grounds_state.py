#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""grounds_state — the accepted state of the grounds graph, its history and its issues (ADR-0018 D7–D11, D13).

    python3 tools/grounds_state.py snapshot   # first state: brain/grounds-snapshot.json and docs/data/grounds.json
    python3 tools/grounds_state.py refresh    # after a merge: new events in brain/grounds-events.jsonl, new snapshot
    python3 tools/grounds_state.py sync       # prints which issues would be opened and closed; --apply does it with gh
    python3 tools/grounds_state.py verify     # check C3: the committed snapshot agrees with this repository; offline

Options:  --base DIR     folder with clones of the ASRP repositories; a missing one is cloned without file contents
          --memory DIR   memory clone (default: the one this script lies in); --cache DIR  where missing clones go
          --offline      clone nothing; an input that is not there is "not checked" and keeps its last known records
          --only CORNER  refresh: read only this corner (repeatable; `memory` = nothing but memory itself)
          --out DIR      read and write the three files under DIR instead of the memory clone
          --removed CORNER  refresh: a file of records of this corner is gone on purpose (else the corner is "not checked")
          --author LOGIN sync: count the issues of this account too (repeatable; the account of gh always counts)
          --force        snapshot: replace an existing state without recording events

Exit code: 0 done; 1 verify found errors, or an issue failed; 2 stopped, nothing written.
Nothing closed is ever written or printed: a closed target is `closed` with its key, an unresolvable one is `broken`
without its target, and a text hash is written only when the text was read in a public repository.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import closed_sources  # noqa: E402
import grounds as G  # noqa: E402

HERE = Path(__file__).resolve().parent.parent
SNAPSHOT, EVENTS, PUBLIC = "brain/grounds-snapshot.json", "brain/grounds-events.jsonl", "docs/data/grounds.json"
FORMAT, PUBLIC_FORMAT = "asrp.grounds-snapshot/1", "asrp.grounds/1"
MEMORY_INPUT = ("brain/facts", "brain/vnext-theses", "brain/conflicts.yaml", "brain/evidence.yaml", "rules/repos.yaml",
                "rules/public-repos.yaml", "rules/public-sources.yaml", "rules/id-aliases.yaml")
NC = "not checked"
SILENT = {"cites", "corrects", "supersedes"}                # a change of the target raises no recheck (standard §15.2)
FACT_STATUS = G.WEAK
REASONS = FACT_STATUS | {"record_refuted", "source_weak", "registry"}
EVENT = {"linked", "changed", "weakened", "rechecked", "unlinked", "retired", "closed"}
WHAT = {"text", "translation", "level", "standing", "broken"}
ROW = ("id", "event", "date", "commit", "source", "rel", "idea", "target", "key", "what", "reason", "from", "to", "replaced_by",
       "verdict", "accepts", "human", "redacted")
EID = re.compile(r"ge-\d{6}")
DAY = re.compile(r"\d{4}-\d\d-\d\d")
ROLE = re.compile(r"[a-z]+:[A-Za-z0-9._-]{1,60}")
# Q8: a person closes a recheck about health, patents or money. The words err on the side of a person.
HUMAN = {
    "health": re.compile(
        r"health|medic|clinic|disease|illness|disorder|patient|therap|\btreat|diagnos|symptom|syndrome|patholog|\bcur(?:e|es|ed|ing|able)\b|\bheal(?:s|ed|ing|er)?\b"
        r"|blood|plasma|coagul|cancer|tumou?r|depress|anxiety|insomnia|epilep|pregnan|dosage|\bdos(?:e|es|ing)\b|\bdrugs?\b|pharma|contraindic|adverse|side effect"
        r"|breath|body-building|virus|viral|infect|bacteri|vaccin|\bpain|doctor|physician|nurse|hospital|surg(?:ery|ical|eon)|heart|cardi|stress|mortality|\bdeaths?\b|suicid"
        r"|ptsd|trauma|injur|wound|diabet|insulin|glucose|cholesterol|hormon|covid|pandemic|epidemi|immun|allerg|inflamm|toxic|fever|psychiatr|mental|dementia|alzheimer|parkinson"
        r"|autis|stroke|\beeg\b|electroencephalogra|kidney|\bliver\b|\blungs?\b|nutrition|\bdiets?\b"
        r"|здоров|медиц|клини[кч]|болезн|заболев|расстройств|пациент|терапи|лечен|лечеб|лечит|вылеч|излеч|исцел|диагно|симптом|синдром|патолог|кров|плазм|коагул|онколог|опухол"
        r"|\bрак(?:а|ом|у|е)?\b|депресс|тревожн|бессонниц|эпилеп|беремен|дозиров|\bдоз[аыуе]?\b|препарат|лекарств|фарма|противопоказ|побочн|дыхан|дыхат|бодибилдинг|вирус|инфекц|инфицир"
        r"|заражен|бактери|вакцин|\bбол(?:ь|и|ью|ей|ям|ями|ях|ит|ят)\b|болев|\bбольн(?:ой|ого|ому|ым|ые|ых|ая|иц)|врач|доктор|госпитал|хирург|сердц|сердеч|кардио|стресс|смертн|\bсмерт[ьи]"
        r"|суицид|птср|травм|ранени|диабет|инсулин|глюкоз|холестерин|гормон|ковид|пандеми|эпидеми|иммун|аллерг|воспал|токсич|психиатр|психическ|деменц|аутизм|инсульт|\bээг\b|электроэнцефал|питани|диет", re.I),
    "patents": re.compile(
        r"patent|\bpct\b|\bwipo\b|application:|invention|inventor|licen[cs]|royalt|intellectual property|trademark|copyright|utility model|\bfiled\b|\bfilings?\b"
        r"|патент|изобрет|лиценз|роялти|заявк|заявок|интеллектуальн\w* собственн|товарн\w* знак|полезн\w* модел|авторск\w* прав|правообладател", re.I),
    "money": re.compile(
        r"[$€₸£¥₽]|\b(?:usd|eur|kzt|rub|rubles?|dollars?|euros?|tenge|pric(?:e|es|ed|ing)|costs?|fees?|paid|pay|pays|paying|payments?|salar(?:y|ies)|wages?|invest\w*|fund\w*|grants?"
        r"|budget\w*|revenue\w*|income|earn\w*|donat\w*|discount\w*|financ\w*|tariff\w*|money|cash|profit\w*|sales|loans?|debts?|expens\w*|sponsor\w*|subsid\w*|commerc\w*|tax(?:es)?|banks?)\b"
        r"|\bцен(?:а|ы|е|у|ой|ам|ами|ах)?\b|стоимост|\bстоит \d|оплат|плат[её]ж|плата\b|платн|рубл|\bруб\b|тенге|доллар|\bевро\b|инвест|финанс|\bгрант|бюджет|выручк|донат|скидк|деньг|денеж"
        r"|зарплат|прибыл|кредит|\bзайм|\bдолг(?:а|и|ов|ом)?\b|налог|субсид|спонсор|доход|расход|валют|\bбанк|коммер[чц]", re.I),
}
CLASSES = {*HUMAN, "corner", "unknown"}
NOCLASS = "none"


class Stop(Exception):
    """A message that is safe to print."""


# ---------------------------------------------------------------- files

def dumps(d):
    """JSON with one node or link per line: the same data give the same bytes, and a change is a short diff."""
    one = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    out = []
    for k, v in d.items():
        if isinstance(v, dict) and v:
            v = "{\n" + ",\n".join(f"  {json.dumps(x, ensure_ascii=False)}: {one(v[x])}" for x in sorted(v)) + "\n }"
        elif isinstance(v, list) and v:
            v = "[\n" + ",\n".join("  " + one(x) for x in v) + "\n ]"
        else:
            v = one(v)
        out.append(f' {json.dumps(k)}: {v}')
    return "{\n" + ",\n".join(out) + "\n}\n"


def row_text(r):
    return json.dumps({k: r[k] for k in ROW if k in r}, ensure_ascii=False, separators=(",", ":"))


def load_state(root):
    p = Path(root) / SNAPSHOT
    if not p.exists():
        return None
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        raise Stop("the snapshot is not valid JSON")
    if not isinstance(d, dict) or d.get("format") != FORMAT:
        raise Stop("the snapshot has another format")
    return d


def load_journal(root):
    p = Path(root) / EVENTS
    try:
        return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines()] if p.exists() else []
    except ValueError:
        raise Stop("the event journal is not valid JSON")


# ---------------------------------------------------------------- rules/ and what may be named

class Config(G.Config):
    """G.Config that also remembers the DOIs of ASRP's own works seen earlier: a corner that is not read today must not
    turn its articles into outside sources."""

    def __init__(self, memory):
        self._own, self.known_dois = set(), set()
        super().__init__(memory)
        self.lists = closed_sources.Closed(self.memory)

    @property
    def own_dois(self):
        return self._own | self.known_dois

    @own_dois.setter
    def own_dois(self, v):
        self._own = set(v)

    def public_place(self, corner, path):
        """May the place a memory fact cites be named? (rules/public-sources.yaml; a study inside a hub may be closed)"""
        if not self.readable(corner) or path.startswith("private/"):
            return False
        return all(self.lists.path_is_public(m.rstrip("/") + "/" + path) for m in self.corners[corner].get("mounts") or []
                   if m.startswith("sources/"))


def corner_of(key):
    return key.split(":", 1)[0]


# ---------------------------------------------------------------- one corner at one commit

def _find(data, ident):
    todo = [data]
    while todo:
        x = todo.pop()
        if isinstance(x, dict):
            if str(x.get("id")) == ident:
                return x
            todo += x.values()
        elif isinstance(x, list):
            todo += x
    return {}


class Lines:
    """Line numbers of ids, one pass per file."""

    def __init__(self, tree):
        self.tree, self.ids = tree, {}

    def count(self, path):
        self.of(path, "")
        return len(self.ids[path][0]) - ("" in self.ids[path][0])

    def of(self, path, ident):
        if path not in self.ids:
            got, text = {}, self.tree.read(path) or ""
            for n, line in enumerate(text.splitlines(), 1):
                m = re.match(r"\s*(?:-\s+)?(?:\{\s*)?id:\s*['\"]?([^\s'\",}#]+(?:#t\d+)?)", line)
                if m:
                    got.setdefault(m.group(1), n)
            self.ids[path] = got, text
        got, text = self.ids[path]
        if ident and ident not in got:          # a subject that is only named here
            m = re.search(rf"(?<![\w.:-]){re.escape(ident)}(?![\w-])", text)
            got[ident] = text.count("\n", 0, m.start()) + 1 if m else 0
        return got.get(ident, 0)


def _checked(c):
    """Only the parts of `checked` that have a known form: no free text goes into the state."""
    c = c if isinstance(c, dict) else {}
    out = {}
    for k, rx in (("by", ROLE), ("at", DAY), ("verdict", re.compile("proposed|holds")), ("accepts", EID)):
        if rx.fullmatch(str(c.get(k))):
            out[k] = str(c[k])
    return out


def _reason(cache, tree, n):
    """Why a record is weak: a public mark must say what happened (ADR-0018 D7, D13)."""
    if n.own != "weak":
        return None
    path, ident = n.at.rsplit(":", 1)
    if path not in cache:
        cache[path] = G.load_yaml(tree.read(path))
    if n.kind == "fact":
        rec = _find(cache[path], ident)
        if "#t" in ident:                       # a thesis follows its fact
            fact = f"brain/facts/{Path(path).name}"
            if fact not in cache:
                cache[fact] = G.load_yaml(tree.read(fact))
            rec = _find(cache[fact], ident.split("#", 1)[0])
        return str(rec.get("status")) if str(rec.get("status")) in FACT_STATUS else "refuted"
    return "record_refuted" if n.kind == "finding" and _find(cache[path], ident).get("record_status") == "refuted" else "source_weak"


def fragment(cfg, g, corner, tree):
    """Records, links and retired ids of one corner in the form of the snapshot. Targets are still real here: this form is
    kept in memory only; `raw_state` hides what may not be named."""
    pre, lines, cache = corner + ":", Lines(tree), {}
    folders = set()
    for f in tree.files:
        while "/" in f:
            f = f.rsplit("/", 1)[0]
            if f in folders:
                break
            folders.add(f)
    here = lambda p: p in tree.files or p.rstrip("/") in folders
    nodes, edges = {}, {}
    if corner == "memory":
        records = tree.under("brain/facts/")
    else:
        names = ("sources", "findings", "argument", "claims", "documents", "grounds")
        records = [p for p in tree.under("knowledge/") if p.startswith(tuple(f"knowledge/{x}{y}" for x in names for y in ("/", ".yaml")))]
    for k, n in g.nodes.items():
        if not k.startswith(pre):
            continue
        path, ident = n.at.rsplit(":", 1)
        ok = cfg.public_place if corner == "memory" else lambda c, p: here(p)
        x = {"kind": n.kind, "path": path, "line": lines.of(path, ident), "sha": n.sha, "own": n.own, "level": n.level if n.level in G.LEVEL else None, "basis": n.basis,
             "reason": _reason(cache, tree, n), "places": sorted([c, p] for c, p in n.places if ok(c, p)),
             "aside": sorted([c, p] for c, p in n.aside if ok(c, p)), "human": _human(k, n),
             "outside": sorted(n.outside), "parents": sorted(n.parents)}
        nodes[k] = {a: b for a, b in x.items() if b not in (None, [], ())}
    for e in g.edges:
        if not e.src.startswith(pre):
            continue
        home, _, critical = e.home.partition("#")
        good = isinstance(e.pin, dict) and G.COMMIT.fullmatch(str(e.pin.get("commit"))) and isinstance(e.pin.get("sha"), dict) \
            and not set(e.pin["sha"]) - {"en", "ru"} and all(v is None or G.SHA.fullmatch(str(v)) for v in e.pin["sha"].values())
        x = {"source": e.src, "rel": e.rel, "target": e.dst, "path": home, "line": lines.of(home, e.src.split(":", 1)[1]),
             "idea": e.idea or None, "critical": bool(critical) or None, "checked": _checked(e.checked) or None,
             "key": e.key if e.dst == "closed" and G.KEY.fullmatch(str(e.key)) else None,
             "pin": {"commit": e.pin["commit"], "sha": {k: e.pin["sha"].get(k) for k in ("en", "ru")}} if good else None,
             "pin_problem": "malformed" if e.pin and not good else None}
        x = {a: b for a, b in x.items() if b is not None}
        old = edges.get(link_id(x))
        if old is None or "pin" in x and "pin" not in old:      # one link written in two records is one link
            edges[link_id(x)] = x
    data = G.load_yaml(tree.read("rules/id-aliases.yaml" if corner == "memory" else "knowledge/grounds.yaml"))
    retired = G.fact_aliases(cfg, data) if corner == "memory" else \
        {pre + str(r["id"]): G.address(cfg, corner, r["replaced_by"]) if r.get("replaced_by") else None for r in data.get("retired") or []}
    return {"nodes": nodes, "edges": edges, "retired": retired, "files": [p for p in records if lines.count(p)]}


def lost_records(old, new):
    """Did a file of records disappear or become empty? That is an accident until somebody says that it is not (`--removed`):
    the corner is then not checked. Records that moved to another file are not lost."""
    gone = set(old.get("files") or []) - set(new["files"])
    kind = lambda p: re.split(r"[/.]", p)[1]
    fresh = {kind(p) for p in set(new["files"]) - set(old.get("files") or [])}
    return any(kind(p) not in fresh or any(n["path"] == p and k not in new["nodes"] and k not in new["retired"] for k, n in old["nodes"].items()) for p in gone)


def link_id(e):
    return e["source"], e["rel"], bool(e.get("idea")), e.get("target") or "", e.get("key") or ""


def tree_at(cfg, inputs, corner, commit):
    try:
        return G.Tree(cfg.memory if corner == "memory" else inputs.clone(cfg.corners[corner]["repo"])[0], commit)
    except (G.NotChecked, OSError):
        return None


def at_commit(cfg, inputs, corner, commit, stems):
    """Fragment of a corner at an older commit; None when it cannot be read (never an empty one)."""
    tree = tree_at(cfg, inputs, corner, commit)
    if tree is None:
        return None
    g = G.Graph(cfg)
    try:
        if corner == "memory":
            G.add_memory(g, tree, stems)
            return {**fragment(cfg, g, corner, tree), "registry": registry(cfg, tree)}
        G.add_corner(g, corner, tree)
        return None if g.unread else fragment(cfg, g, corner, tree)
    except Exception:                           # a malformed old state is unread, not empty; its text is not shown
        return None


def registry(cfg, tree):
    g = G.Graph(cfg)
    G.add_registry(g, G.load_yaml(tree.read("brain/conflicts.yaml")).get("entries"))
    return {"disputed": sorted(g.disputed), "losing": sorted(g.losing)}


def _commit(d, commit):
    epoch, day = G._git(d, "show", "-s", "--format=%ct %cs", commit).split()
    return int(epoch), day


# ---------------------------------------------------------------- materials that are marked up completely (D10)

def _bare(text):
    text = G.GENERATED.sub("", re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S))
    return re.sub(r"(?ms)^```.*?^```", "", text)


def prose(text):
    """Paragraphs and list items; headings, tables, images, code and generated blocks need no mark."""
    out = []
    for block in re.split(r"\n\s*\n", _bare(text)):
        for item in re.split(r"(?m)^(?=[ \t]*(?:[-*+]|\d+[.)])[ \t]+)", block):
            plain = G.norm(re.sub(r"<[^>]+>", "", item))
            if plain and not re.match(r"\s*(#|\||[-=]{3,}\s*$)", item) and re.search(r"\w", re.sub(r"\(\S*\)", "", plain)):
                out.append(item)
    return out


def marked_up(tree, nodes):
    """{material: hash of its text} for the materials of which every paragraph carries a mark."""
    gr = G.load_yaml(tree.read("knowledge/grounds.yaml"))
    at = {str(x.get("at")) for x in (gr.get("marks") or []) + (gr.get("statements") or [])}
    said = [G.norm(str(t)) for s in gr.get("statements") or [] if "field" not in s for t in (s.get("text") or {}).values() if t]
    out = {}
    for k, n in nodes.items():
        for _, p in n.get("places") or [] if n["kind"] == "material" else []:
            files = [p] if p in tree.files else sorted(f for f in tree.files if f.startswith(p.rstrip("/") + "/"))
            files = [f for f in files if f.endswith(".md")]
            if not files or not any(f in at for f in files):
                continue
            texts = [tree.read(f) for f in files]
            if all(G.CLOSE.search(b) or any(s in G.norm(b) for s in said) for t in texts for b in prose(t)):
                out[k] = G.h1("\n\n".join(_bare(t) for t in texts))
    return out


# ---------------------------------------------------------------- the state: public form, then everything computed from it

def _human(key, n):
    """Which of the subjects of Q8 a record touches: a property of the record, so that it is known when its corner is not read."""
    texts = [str(x) for x in (n.en, n.ru) if x is not None and str(x).strip()]
    blob = " ".join([key, *texts]).replace("_", " ")
    out = {k for k, rx in HUMAN.items() if rx.search(blob)}
    return sorted(out if texts else out | {"unknown"})      # without a text nobody can say that it is none of them


def _classes(cfg, raw, e):
    """Classes of a link: both ends, their corners and the text that was pinned."""
    t = e["target"] if e["target"] in raw["nodes"] else raw["retired"].get(e["target"])
    out = set(e.get("pin_human") or [])
    for k in (e["source"], t):
        n = raw["nodes"].get(k)
        out |= set(n.get("human") or []) if n else {"unknown"}
        if n and (cfg.corners.get(corner_of(k)) or {}).get("human"):
            out.add("corner")
    return out


def raw_state(cfg, frags, inputs, pins=None):
    """The public form of the state, without anything computed. Only what is linked or is a statement is kept."""
    nodes, retired, edges, keep = {}, {}, [], set()
    for f in frags.values():
        nodes.update(f["nodes"])
        retired.update(f["retired"])
    retired = {k: G.heir(k, nodes, retired.get) for k in retired}      # a replacement may be replaced as well
    for c, f in frags.items():
        for e in f["edges"].values():
            e, t = dict(e), e.get("target")
            if e["source"] not in nodes:        # the subject is no record of its corner; `grounds.py check` reports it
                continue
            k = corner_of(t) if t else ""
            if t is None:                       # kept from the last state, already without its target
                pass
            elif t == "closed" or k != "memory" and not cfg.readable(k):
                e = {**e, "target": "closed"}
            elif t in nodes:
                pass
            elif t in retired and retired[t] in nodes:
                pass
            elif not inputs.get(k, {}).get("read", False):
                e.update(target=None, unresolved=NC)
            else:
                e.update(target=None, unresolved="broken")
            t = e["target"]
            if t in (None, "closed"):
                e = {x: v for x, v in e.items() if x not in ("pin", "pin_level", "pin_problem", "pin_human") and (x != "key" or t == "closed")}
            else:
                e.pop("key", None)
                e.pop("unresolved", None)
                if pins:
                    pins(e)
                keep.add(t if t in nodes else retired[t])
            keep.add(e["source"])
            edges.append(e)
    keep |= {k for k, n in nodes.items() if n.get("basis")}
    todo = list(keep)
    while todo:                                 # recorded origins of a fact
        for p in nodes[todo.pop()].get("parents") or []:
            if p in nodes and p not in keep:
                keep.add(p)
                todo.append(p)
    out = {}
    for k in keep:
        n = dict(nodes[k])
        n["parents"] = [p for p in n.get("parents") or [] if p in keep or p in cfg.series]     # an id that is not public is not named
        out[k] = {a: b for a, b in n.items() if b not in (None, [])}
    if "memory" in frags and "files" in frags["memory"]:
        cited = {n["path"] for k, n in out.items() if k.startswith("memory:")}
        inputs["memory"]["files"] = [p for p in frags["memory"]["files"] if p in cited]
    named = {e["target"] for e in edges} - set(out) - {None, "closed"}
    reg = (frags.get("memory") or {}).get("registry") or {}
    return {"format": FORMAT, "inputs": inputs,
            "registry": {k: [x for x in reg.get(k) or [] if x in out] for k in ("disputed", "losing")},
            "retired": {k: retired[k] for k in named}, "nodes": out,
            "edges": sorted(edges, key=lambda e: (link_id(e), e["path"], e["line"]))}


class Known(G.Node):
    """A node of the snapshot: it has hashes, not texts."""

    @property
    def sha(self):
        return self.en


def graph_of(cfg, raw):
    h = G.Graph(cfg)
    for k, n in raw["nodes"].items():
        h.nodes[k] = Known(k, n["sha"], None, n["kind"], n["own"], n.get("level"), frozenset(map(tuple, n.get("places") or [])),
                           frozenset(n.get("outside") or []), tuple(n.get("parents") or []), "", n.get("basis"),
                           frozenset(map(tuple, n.get("aside") or [])))
    for e in raw["edges"]:
        h.edges.append(G.Edge(e["source"], e["rel"], e["target"] or "", e.get("pin"), e["path"], bool(e.get("idea")), e.get("checked") or {}, e.get("key")))
    h.disputed, h.losing = set(raw["registry"]["disputed"]), set(raw["registry"]["losing"])
    return h


def weak_reason(raw, k):
    """Why the target itself is weak; None when it is not, or is weak only through what it rests on."""
    n = raw["nodes"].get(k)
    return None if n is None else n.get("reason") if n["own"] == "weak" else "registry" if k in raw["registry"]["losing"] else None


def _state(raw, h, e, ge):
    """(state of the text, why)."""
    t, read = e["target"], lambda k: raw["inputs"].get(corner_of(k), {}).get("read", False)
    if t is None:
        return e["unresolved"] if read(e["source"]) else NC, []
    if t == "closed":
        return "closed", []
    if not read(t) or not read(e["source"]) or e.get("pin_problem") == NC:
        return NC, []
    if e.get("pin_problem"):
        return "recheck", ["pin"]
    if t in raw["retired"]:
        return "recheck", ["retired"]
    st = h.state(ge)
    if st in ("ok", "translation") and G.LEVEL.get(raw["nodes"][t].get("level"), 0) < G.LEVEL.get(e.get("pin_level"), 0):
        return "recheck", ["level"]
    return st, ["text"] if st == "recheck" else []


class Journal:
    """Events by target and by link."""

    def __init__(self, rows):
        self.by_target, self.by_link, self.by_id = defaultdict(list), defaultdict(list), {}
        for r in rows:
            if r.get("redacted"):
                continue
            self.by_id[r["id"]] = r
            if "source" in r:
                self.by_link[link_id(r)].append(r)
            elif r.get("target"):
                self.by_target[r["target"]].append(r)

    def link(self, e):
        return self.by_link.get(link_id(e), [])

    def accepted(self, e, ground=None):
        """Id of the event that this link accepts: a checked one, of the ground itself, from the journal. Anything else accepts nothing."""
        c = e.get("checked") or {}
        r = self.by_id.get(c.get("accepts")) if c.get("verdict") == "holds" else None
        return r["id"] if r and "source" not in r and r.get("target") == (ground or e["target"]) else ""

    def target(self, e, kind):
        rows = self.by_target.get(e["target"] or "", [])
        return [r for r in rows if (r["event"] == "weakened") == (kind == "weak") and
                (kind == "weak" or r["event"] == "retired" or {"text", "level"} & set(r.get("what") or []))]


def _open(raw, j, e, state, why):
    """Ids of the events after which this link still waits for a recheck (D7, D13)."""
    if e["rel"] in SILENT or state == NC:
        return []
    mine = j.link(e)
    if state == "broken":
        return [r["id"] for r in mine if "broken" in (r.get("what") or [])][-1:]
    if e["target"] in (None, "closed"):
        return []
    since = max((r["id"] for r in mine if r["event"] == "linked" or r["event"] == "rechecked" and r.get("verdict") == "holds"), default="")
    accepted = j.accepted(e)
    out = []
    if set(why) & {"text", "level", "retired"}:
        rows = [r["id"] for r in j.target(e, "text")]
        out += [i for i in rows if i > since] or rows[-1:]
    if e["rel"] != "contradicts":
        rows = [r["id"] for r in j.target(e, "weak")]
        hot = [i for i in rows if i > max(since, accepted)]      # a later good event does not end the recheck
        if weak_reason(raw, e["target"]) and rows and not hot and rows[-1] > accepted:
            hot = rows[-1:]                     # still weak: only `checked.accepts` ends it
        out += hot
    return sorted(set(out))


def _marks(raw, h, j, rows):
    """Announcements above a weakened statement: {announcement: [mark]} (D13). A mark stays until the announcement itself is
    rechecked, also when the ground recovers."""
    up, out = defaultdict(list), defaultdict(list)
    for e in raw["edges"]:
        if e["target"] not in (None, "closed") and not e.get("idea"):
            up[e["target"]].append(e)
    for r in rows:
        k = r.get("target")
        if r.get("event") != "weakened" or r.get("redacted") or k not in raw["nodes"]:
            continue
        still, seen, todo = weak_reason(raw, k), {k}, [k]
        while todo:
            for e in up[todo.pop()]:
                if e["rel"] == "announces":
                    mine = j.link(e)
                    done = max([x["id"] for x in mine if x["event"] == "rechecked" and x.get("verdict") == "holds"] +
                               [j.accepted(e, k)])
                    old = r["id"] > max((x["id"] for x in mine if x["event"] == "linked"), default="")
                    if done < r["id"] and (still or old):
                        m = {"event": r["id"], "ground": k, "reason": r["reason"]}
                        if m not in out[e["source"]]:
                            out[e["source"]].append(m)
                elif e["rel"] in G.SUPPORT and e["source"] not in seen:
                    seen.add(e["source"])
                    todo.append(e["source"])
    # an earlier event of the same ground is covered by its last one
    return {a: sorted({m["ground"]: m for m in sorted(ms, key=lambda m: m["event"])}.values(), key=lambda m: m["event"]) for a, ms in out.items()}


def compute(cfg, raw, rows):
    """State, standing, roots, marks and coverage from the public form alone: `verify` runs the same function."""
    h, j = graph_of(cfg, raw), Journal(rows)
    st = h.standings()
    read = lambda k: raw["inputs"].get(corner_of(k), {}).get("read", False)
    marks = _marks(raw, h, j, rows)
    edges, roots_of, verified = [], defaultdict(set), set()
    for e, ge in zip(raw["edges"], h.edges):
        e = {k: v for k, v in e.items() if k not in ("state", "why", "standing", "roots", "open", "event", "verified", "human")}
        state, why = _state(raw, h, e, ge)
        e["state"] = state
        if why:
            e["why"] = why
        t = e["target"]
        if t in raw["nodes"]:
            e["standing"] = st[t] if read(t) else NC
        if t in raw["nodes"] and e["rel"] in G.SUPPORT and not e.get("idea"):
            got = h.roots(e["source"], t)
            if got:
                e["roots"] = sorted(got)
            roots_of[e["source"]] |= got
        opened = _open(raw, j, e, state, why)
        if opened:
            e["open"] = opened
        if t != "closed":
            human = _classes(cfg, raw, e).union(*(j.by_id[i].get("human") or [] for i in opened))
            if human:
                e["human"] = sorted(human)
        last = [r["id"] for r in j.link(e)] + [r["id"] for r in j.by_target.get(t or "", [])]
        if last:
            e["event"] = max(last)
        if e.get("roots") and state == "ok" and e["standing"] == "sound" and not opened and (e.get("checked") or {}).get("verdict") == "holds":
            e["verified"] = True
            verified.add(e["source"])
        edges.append(e)
    nodes = {}
    for k, n in raw["nodes"].items():
        n = {a: b for a, b in n.items() if a not in ("standing", "roots", "marks", "disputed")}
        n["standing"] = st[k] if read(k) else NC
        if roots_of.get(k):
            n["roots"] = sorted(roots_of[k])
        if marks.get(k):
            n["marks"] = marks[k]
        if k in h.disputed:
            n["disputed"] = True
        nodes[k] = n
    coverage = {}
    for c, i in raw["inputs"].items():
        if c == "memory":
            continue
        if not i["read"]:
            coverage[c] = None                  # not checked
            continue
        mine = {k: n["basis"] for k, n in nodes.items() if corner_of(k) == c and n.get("basis")}
        need = [k for k, b in mine.items() if b != "own"]
        coverage[c] = {"marked_up": {"n": len(i.get("marked_up") or {}), "of": i.get("materials", 0)},
                       "declared": {"n": sum(b != "missing" for b in mine.values()), "of": len(mine)},
                       "verified": {"n": sum(k in verified for k in need), "of": len(need)}}
    return {"format": FORMAT, "inputs": raw["inputs"], "registry": raw["registry"], "retired": raw["retired"], "nodes": nodes, "edges": edges, "coverage": coverage}


def carried(old, corner):
    """What the last state knows of a corner that is not read now."""
    pre = corner + ":"
    drop_n, drop_e = ("standing", "roots", "marks", "disputed"), ("state", "why", "standing", "roots", "open", "event", "verified", "human")
    edges = {}
    for n, e in enumerate(e for e in old["edges"] if e["source"].startswith(pre)):
        edges[(*link_id(e), n)] = {a: b for a, b in e.items() if a not in drop_e}
    return {"nodes": {k: {a: b for a, b in n.items() if a not in drop_n} for k, n in old["nodes"].items() if k.startswith(pre)},
            "edges": edges, "retired": {k: v for k, v in old["retired"].items() if k.startswith(pre)},
            "files": (old["inputs"].get(corner) or {}).get("files") or []}


# ---------------------------------------------------------------- history

def _standing(node, reg, k):
    if node["own"] == "weak":
        return "weak", node.get("reason")
    if k in reg["losing"]:
        return "weak", "registry"
    return ("unsettled" if node["own"] == "unsettled" or k in reg["disputed"] else "sound"), None


NOREG = {"disputed": [], "losing": []}


def _event(event, base, k, *nodes, **more):
    """An event of a target, with its classes before and after: a health word that was deleted stays in the history."""
    human = sorted({x for n in nodes if n for x in n.get("human") or []})
    return {"event": event, **base, "target": k, **more, **({"human": human} if human else {})}


def differences(frags, corner, new, when):
    """Events of one step: `corner` moves from its fragment in `frags` to `new`; every other corner stands still."""
    old, out = frags[corner], []
    regs = [(f.get("registry") or NOREG) if corner == "memory" else (frags.get("memory") or {}).get("registry") or NOREG
            for f in (old, new)]
    day, commit = when
    base = {"date": day, "commit": commit}
    dsts = lambda fs: {e["target"] for f in fs for e in f["edges"].values() if e.get("target") not in (None, "closed")}
    rest = [f for c, f in frags.items() if c != corner]
    cited = dsts([*rest, old]) & dsts([*rest, new])
    moved = {k for k in cited if k in old["nodes"] or k in new["nodes"]}
    if corner == "memory":
        moved |= cited & (set(regs[0]["losing"]) ^ set(regs[1]["losing"]) | set(regs[0]["disputed"]) ^ set(regs[1]["disputed"]))
    for k in sorted(moved):
        find = lambda f: f["nodes"].get(k) or next((x["nodes"][k] for x in rest if k in x["nodes"]), None)
        a, b = find(old), find(new)
        if a is None:
            continue
        if b is None:
            if k in new["retired"]:
                by = new["retired"][k]
                out.append(_event("retired", base, k, a, by and (new["nodes"].get(by) or next((x["nodes"][by] for x in rest if by in x["nodes"]), None)), replaced_by=by))
            continue                            # otherwise the link is broken: see `complete`
        what, more = [], {}
        if a["sha"]["en"] != b["sha"]["en"]:
            what.append("text")
        elif a["sha"]["ru"] != b["sha"]["ru"]:
            what.append("translation")
        if G.LEVEL.get(b.get("level"), 0) < G.LEVEL.get(a.get("level"), 0):
            what.append("level")
        (s0, r0), (s1, r1) = _standing(a, regs[0], k), _standing(b, regs[1], k)
        if s0 != s1 and s1 != "weak":
            what.append("standing")
            more = {"from": s0, "to": s1}
        if what:
            out.append(_event("changed", base, k, a, b, what=what, **more))
        if s1 == "weak" and (s0, r0) != (s1, r1):
            out.append(_event("weakened", base, k, a, b, reason=r1))
    name = lambda e: {k: e[k] for k in ("source", "rel", "idea", "target", "key") if k in e}
    by_id = lambda f: {link_id(e): e for e in f["edges"].values()}
    was, now = by_id(old), by_id(new)
    fresh = {i: e for i, e in now.items() if i not in was}
    for i, e in sorted(was.items()):
        if i in now:
            c0, c1 = e.get("checked") or {}, now[i].get("checked") or {}
            if (e.get("pin"), c0) != (now[i].get("pin"), c1) and c1.get("verdict"):
                out.append({"event": "rechecked", **base, **name(e), "verdict": c1["verdict"], **({"accepts": c1["accepts"]} if "accepts" in c1 else {})})
            continue
        to = next((x for x in sorted(fresh) if x[:3] == i[:3] and x[3] == "closed" and i[3] != "closed"), None)
        if to:
            out.append({"event": "closed", **base, **name(fresh.pop(to))})
        else:
            out.append({"event": "unlinked", **base, **name(e)})
    out += [{"event": "linked", **base, **name(e)} for _, e in sorted(fresh.items())]
    return out


def steps_of(cfg, inputs, corner, old, new, frag):
    """[(epoch, day, commit)] of main between two commits, or None when the history is not here. Commits that change neither
    records nor a file with a cited sentence are left out."""
    try:
        d = cfg.memory if corner == "memory" else inputs.clone(cfg.corners[corner]["repo"])[0]
        G._git(d, "cat-file", "-e", f"{old}^{{commit}}")
        rows = [r.split() for r in G._git(d, "log", "--first-parent", "--reverse", "--format=%H %ct %cs", f"{old}..{new}").splitlines()]
        base = lambda p: re.sub(r"[._](?:en|ru)\.md$", ".md", p)
        texts = {base(p) for n in frag["nodes"].values() for c, p in n.get("places") or [] if c == corner}
        out, prev = [], old
        for commit, epoch, day in rows:
            names = [x for x in G._git(d, "diff", "--name-only", "--no-renames", "-z", prev, commit).split("\0") if x]
            prev = commit
            if corner == "memory":
                hit = any(x.startswith(("brain/facts/", "brain/vnext-theses/")) or x in ("brain/conflicts.yaml", "rules/id-aliases.yaml") for x in names)
            else:
                hit = any(x.startswith("knowledge/") and not x.startswith(("knowledge/files/", "knowledge/runs/")) or base(x) in texts for x in names)
            if hit or commit == new:
                out.append((int(epoch), day, commit))
        return out
    except (G.NotChecked, OSError, ValueError):
        return None


def walk(cfg, inputs, old, frags, state_inputs, fresh, stems, notes, removed=()):
    """Events between the last state and now, commit by commit over all inputs in the order of their dates."""
    world, queue, blind = {}, {}, set()
    for c, new in frags.items():
        was = old["inputs"].get(c) or {}
        if c not in fresh or not was.get("commit"):
            world[c] = new                      # not read now, or a new input: nothing to compare
            continue
        here = state_inputs[c]
        if was["commit"] == here["commit"]:
            world[c] = new
            continue
        steps = steps_of(cfg, inputs, c, was["commit"], here["commit"], new)
        start = at_commit(cfg, inputs, c, was["commit"], stems) if steps is not None else None
        if start is None:
            notes.append(f"{c}: history between the two states: only the two ends were compared")
            start, steps = carried(old, c), None
            blind.add(c)
            if c == "memory":
                start["registry"] = old["registry"]
        for k, n in old["nodes"].items():       # the files of that commit do not say which classes were kept until then
            if corner_of(k) == c:
                stick({c: start}, k, n)
        world[c] = start
        queue[c] = steps or [(*_commit(cfg.memory if c == "memory" else inputs.clone(cfg.corners[c]["repo"])[0], here["commit"]), here["commit"])]
    out, moved = [], set()
    while any(queue.values()):
        c = min((q[0][0], c) for c, q in queue.items() if q)[1]
        _, day, commit = queue[c].pop(0)
        new = at_commit(cfg, inputs, c, commit, stems) if queue[c] else frags[c]
        if new is None:
            notes.append(f"{c}: commit {commit[:8]} could not be read")
            continue
        if c not in removed and queue[c] and lost_records(world[c], new):
            notes.append(f"{c}: a file of records is missing or empty at commit {commit[:8]}; that commit was left out")
            continue
        for k, n in world[c]["nodes"].items():  # before the comparison: its events and the next step need the kept classes
            stick({**world, c: new}, k, n)
        got = differences(world, c, new, (day, commit))
        if c in blind:                          # the last state holds linked records only: which links came or went is not known
            got = [r for r in got if r["event"] not in ("linked", "unlinked")]
        for k, n in new["nodes"].items():       # a class is kept, also of a wording between the two states
            stick(frags, k, n)
        if got:
            moved.add(c)
        out += got
        world[c] = new
    return out, moved


def stick(frags, k, n):
    """Add the classes of an earlier wording of a record to the present one, or to the record that replaced it. A record that
    names no subject any more may still be about it. `unknown` is not kept: it only says that there was no text."""
    more, seen = set(n.get("human") or []) - {"unknown"}, set()
    while more and k and k not in seen:
        seen.add(k)
        f = frags.get(corner_of(k)) or {"nodes": {}, "retired": {}}
        now = f["nodes"].get(k)
        if now is not None:
            if more - set(now.get("human") or []):
                now["human"] = sorted(more | set(now.get("human") or []))
            return
        k = f["retired"].get(k)


def complete(cfg, raw, rows, broken=None):
    """A link that needs a recheck always has an event to name, also when its ground was weak before the first state.
    `broken`: links that were broken in the last state; another one gets an event of its own."""
    state = compute(cfg, raw, rows)
    j, new, seen = Journal(rows), [], set()
    for e in state["edges"]:
        t = e["target"]
        if e["rel"] in SILENT or e["state"] in (NC, "closed"):
            continue
        where = raw["inputs"][corner_of(t if t else e["source"])]
        base = {"date": where["date"], "commit": where["commit"]}
        if e["state"] == "broken":
            r = {"event": "changed", **base, **{k: e[k] for k in ("source", "rel", "idea", "target") if k in e}, "what": ["broken"]}
            if (not e.get("open") or broken is not None and link_id(r) not in broken) and link_id(r) not in seen:
                seen.add(link_id(r))
                new.append(r)
            continue
        what = [w for w in e.get("why") or [] if w in ("text", "level")]
        if (what or "retired" in (e.get("why") or [])) and not j.target(e, "text") and (t, "text") not in seen:
            seen.add((t, "text"))
            n = raw["nodes"].get(t) or raw["nodes"][raw["retired"][t]]
            new.append(_event("changed", base, t, n, {"human": e.get("pin_human")}, what=what) if what else
                       _event("retired", base, t, n, {"human": e.get("pin_human")}, replaced_by=raw["retired"][t]))
        reason = weak_reason(raw, t)
        if reason and e["rel"] != "contradicts" and not j.target(e, "weak") and (t, "weak") not in seen:
            seen.add((t, "weak"))
            new.append(_event("weakened", base, t, raw["nodes"][t], reason=reason))
    return new


def redact(rows, known):
    """Rows that name something that is not public any more keep their id, date and type only (ADR-0018 D5)."""
    out = []
    for r in rows:
        names = [r.get(k) for k in ("source", "target", "replaced_by")]
        ok = r.get("redacted") or all(n in (None, "closed") or known(n) for n in names)
        out.append(r if ok else {**{k: r[k] for k in ("id", "event", "date") if k in r}, "redacted": True})
    return out


def number(rows, new):
    n = len(rows)
    return rows + [{"id": f"ge-{n + i:06d}", **r} for i, r in enumerate(new, 1)]


# ---------------------------------------------------------------- reading everything

def pin_checker(g, inputs, old):
    """`refresh` checks that the pinned commit exists and held the pinned text (D7). A hash that was not found in a public
    text is not published: nobody knows what it is the hash of."""
    cache, past, proven = {}, {}, {}
    for e in (old or {}).get("edges") or []:
        if e.get("pin"):
            proven[link_id(e), json.dumps(e["pin"], sort_keys=True)] = e.get("pin_level"), e.get("pin_human")

    def check(e):
        if not e.get("pin") or "pin_level" in e:
            return
        k = link_id(e), json.dumps(e["pin"], sort_keys=True)
        if k in proven:
            level, human = proven[k]
        else:
            n, corner = g.nodes.get(e["target"]), corner_of(e["target"])
            if n is None and corner in g.read:                                  # retired: its text is in the past only
                try:
                    if (corner, e["pin"]["commit"]) not in past:
                        past[corner, e["pin"]["commit"]] = G._at_commit(g, inputs, corner, e["pin"]["commit"])
                    n = past[corner, e["pin"]["commit"]].nodes.get(e["target"])
                    why = "" if n and n.sha == e["pin"]["sha"] else "false"
                except Exception:
                    why = NC
            elif n is None:
                why = NC
            else:
                try:
                    why = G._pin_true(g, inputs, G.Edge(e["source"], e["rel"], e["target"], e["pin"]), cache)
                except Exception:
                    why = NC
            if why:
                e["pin_problem"] = NC if why.startswith(NC) else "false"
                del e["pin"]
                return
            if e["target"] in g.nodes and e["pin"]["commit"] != g.read.get(corner):
                stem = Path(n.at.split(":", 1)[0]).stem if corner == "memory" else ""
                n = cache[corner, e["pin"]["commit"], stem].nodes[e["target"]]
            level, human = n.level if n.level in G.LEVEL else None, [x for x in _human(e["target"], n) if x != "unknown"]
        if level:
            e["pin_level"] = level
        if human:
            e["pin_human"] = human
    return check


def read_all(cfg, inputs, old=None, only=None, removed=()):
    """(fragments, inputs block, graph, corners read now, notes)."""
    dirty = G._git(cfg.memory, "status", "--porcelain", "--", *MEMORY_INPUT).strip()
    if dirty:
        raise Stop("memory has uncommitted changes in facts or rules: commit them first, an event names a commit")
    for i in (old or {}).get("inputs", {}).values():
        cfg.known_dois |= set(i.get("own_dois") or [])
    corners = [c for c in cfg.corners if cfg.readable(c)]
    want = corners if not only else [c for c in corners if c in only]
    if (set(only or ()) | set(removed)) - set(corners) - {"memory"}:
        raise Stop("--only or --removed names a corner that is not a public input")
    g = G.build(cfg, inputs, corners=want or ["memory"])
    unread = {k.split()[0] for k in g.unread}
    if "memory" in unread:
        raise Stop("memory cannot be read")
    mem = G.Tree(cfg.memory, "HEAD", worktree=True)
    frags = {"memory": {**fragment(cfg, g, "memory", mem), "registry": registry(cfg, mem)}}
    state = {"memory": {"commit": mem.commit, "date": _commit(cfg.memory, mem.commit)[1], "read": True}}
    fresh, notes = {"memory"}, []
    if old and "memory" not in removed and lost_records(carried(old, "memory"), frags["memory"]):
        raise Stop("a file of cited facts is missing or empty; if that is meant, run again with --removed memory")
    for c in corners:
        if c in want and c not in unread and c in g.trees:
            tree = g.trees[c]
            try:
                got = fragment(cfg, g, c, tree)
            except Exception:                   # a record of an unexpected form: this corner only
                got = None
            if got and c in (old or {}).get("inputs", {}) and c not in removed and lost_records(carried(old, c), got):
                notes.append(f"{c}: a file of records that was there is missing or empty; if that is meant, run again with --removed {c}")
                got = None
        else:
            got = None
        if got:
            frags[c] = got
            dois = {str(s["ids"]["doi"]).lower() for p in tree.under("knowledge/sources") for s in G.load_yaml(tree.read(p)).get("sources") or []
                    if s.get("publisher_affiliation") in ("asrp-affiliated", "author-affiliated") and (s.get("ids") or {}).get("doi")}
            full = marked_up(tree, frags[c]["nodes"])
            state[c] = {"commit": tree.commit, "date": _commit(tree.dir, tree.commit)[1], "read": True,
                        "files": got["files"], "materials": sum(n["kind"] == "material" for n in frags[c]["nodes"].values()),
                        **({"own_dois": sorted(dois)} if dois else {}), **({"marked_up": full} if full else {})}
            fresh.add(c)
            continue
        was = (old or {}).get("inputs", {}).get(c)
        frags[c] = carried(old, c) if was else {"nodes": {}, "edges": {}, "retired": {}}
        state[c] = {**(was or {"commit": None, "date": None}), "read": bool(was) and was["read"] and c not in want}
        if c in want:
            notes.append(f"{c}: could not be read; its last known records are kept")
    return frags, state, g, fresh, notes


def gate(cfg, state, texts):
    """The last look before anything is written: no web address of a closed repository, and, when the closed module is here,
    none of its addresses. (Paths need no look: they were found in the tree of a public repository.)"""
    refs = sum(len(cfg.lists.refs(x)) for n in state["nodes"].values() for x in n.get("outside") or [])
    public_ids = {k.split(":", 1)[1] for k in state["nodes"]}
    public_ids |= {Path(p).stem for p in state["inputs"].get("memory", {}).get("files") or [] if p.startswith("brain/facts/")}  # neurons with public facts
    f = cfg.memory / "private/brain/closed-grounds.yaml"
    if f.exists():
        for v in (G.load_yaml(f.read_text(encoding="utf-8")).get("keys") or {}).values():
            a = v.get("address") if isinstance(v, dict) else None
            for x in map(str, a if isinstance(a, list) else [a] if a else []):
                for y in {x, re.split("[:#]", x)[-1]} - public_ids - {""}:
                    refs += any(re.search(rf"(?<![\w-]){re.escape(y)}(?![\w-])", t) for t in texts)
    if refs:
        raise Stop(f"the result would name closed material in {refs} places; nothing was written")


def write(cfg, out, state, rows, journal=True):
    texts = {SNAPSHOT: dumps(state), PUBLIC: dumps(public(state, cfg))}
    if journal and (rows or (out / EVENTS).exists()):
        texts[EVENTS] = "".join(row_text(r) + "\n" for r in rows)
    gate(cfg, state, texts.values())
    for p, t in texts.items():
        (out / p).parent.mkdir(parents=True, exist_ok=True)
        if not (out / p).exists() or (out / p).read_text(encoding="utf-8") != t:
            (out / p).write_text(t, encoding="utf-8")


def snapshot(cfg, inputs, out, force=False):
    """The present state, without events."""
    old = load_state(out)
    frags, state_inputs, g, _, notes = read_all(cfg, inputs)
    rows = load_journal(out)
    for k, n in (old or {"nodes": {}})["nodes"].items():
        stick(frags, k, n)
    raw = raw_state(cfg, frags, state_inputs, pin_checker(g, inputs, None))
    names = {k for f in frags.values() for x in ("nodes", "retired") for k in f[x]}
    if complete(cfg, raw, rows) or redact(rows, names.__contains__) != rows:
        raise Stop("this state needs events (a ground is weak or changed): run refresh")
    new = compute(cfg, raw, rows)
    if (out / SNAPSHOT).exists() and not force and (out / SNAPSHOT).read_text(encoding="utf-8") != dumps(new):
        raise Stop("a state exists and differs: run refresh, which also records the events (or snapshot --force)")
    write(cfg, out, new, rows, journal=False)
    return new, [], notes


def refresh(cfg, inputs, out, only=None, removed=()):
    old, rows = load_state(out), load_journal(out)
    if only and not old:                        # the other corners are taken from the last state: without it they would vanish
        raise Stop("--only needs the accepted state, and brain/grounds-snapshot.json is not here: merge main into the branch first (with --out: run a full refresh there first)")
    frags, state_inputs, g, fresh, notes = read_all(cfg, inputs, old, only, removed)
    if not old and not any(i.get("read") for c, i in state_inputs.items() if c != "memory"):
        raise Stop("no repository could be read and there is no accepted state: an empty state is never written")
    events, moved = [], set()
    if old:
        cited = {e["target"] for f in frags.values() for e in f["edges"].values()} | {e["target"] for e in old["edges"]}
        paths = [n["path"] for src in (frags["memory"]["nodes"], old["nodes"]) for k, n in src.items() if k in cited and k.startswith("memory:")]
        for k, n in old["nodes"].items():
            stick(frags, k, n)
        events, moved = walk(cfg, inputs, old, frags, state_inputs, fresh, {Path(p).stem for p in paths}, notes, removed)
    raw = raw_state(cfg, frags, state_inputs, pin_checker(g, inputs, old))

    names = {k for f in frags.values() for x in ("nodes", "retired") for k in f[x]}
    kept = redact(rows, lambda k: k in names or corner_of(k) in frags and corner_of(k) not in fresh)    # a corner not read now keeps its old rows
    allrows = number(kept, redact(events, lambda k: k in names))
    ids = {r["id"] for r in kept}
    allrows = [r if r.get("accepts") in (None, *ids) else {k: v for k, v in r.items() if k != "accepts"} for r in allrows]
    broken = {link_id(e) for e in old["edges"] if e["state"] == "broken"} if old else None
    allrows = number(allrows, complete(cfg, raw, allrows, broken))
    new = compute(cfg, raw, allrows)
    if old:                                     # an input without news keeps its commit, so a refresh does not call for the next one
        part = lambda s, c: ({k: v for k, v in s["inputs"][c].items() if k not in ("commit", "date")}, {k: n for k, n in s["nodes"].items() if corner_of(k) == c},
                             [e for e in s["edges"] if corner_of(e["source"]) == c])
        same = {c for c in fresh - moved if (old["inputs"].get(c) or {}).get("commit") and part(new, c) == part(old, c)}
        new["inputs"] = {c: old["inputs"][c] if c in same else i for c, i in new["inputs"].items()}
    write(cfg, out, new, allrows)
    return new, allrows[len(rows):], notes


# ---------------------------------------------------------------- docs/data/grounds.json (D8)

def public(state, cfg):
    """The published graph: everything a site or a page needs, nothing that only the checker needs. A function of the snapshot."""
    repo = lambda c: "ASRP_All_Memory" if c == "memory" else cfg.corners[c]["repo"]
    nodes = {}
    for k, n in state["nodes"].items():
        c, i = k.split(":", 1)
        nodes[k] = {"address": f"asrp:{repo(c)}/{n['path']}#{i}", **{a: n[a] for a in ("kind", "path", "line", "level", "basis", "standing", "reason", "disputed", "roots", "marks") if a in n}}
    edges = [{a: e[a] for a in ("source", "rel", "idea", "target", "key", "path", "line", "state", "why", "standing", "roots", "verified", "checked", "open", "event") if a in e}
             for e in state["edges"]]
    return {"format": PUBLIC_FORMAT, "source": SNAPSHOT,
            "inputs": {c: {"repo": repo(c), "commit": i["commit"], "date": i["date"], "read": i["read"]} for c, i in state["inputs"].items()},
            "nodes": nodes, "edges": edges, "coverage": state["coverage"]}


def public_files(root=HERE):
    """For tools/build_public.py: {path: text}, empty while there is no snapshot."""
    state = load_state(root)
    return {Path(root) / PUBLIC: dumps(public(state, Config(root)))} if state else {}


# ---------------------------------------------------------------- verify (check C3)

_INPUT = {"commit", "date", "read", "files", "materials", "own_dois", "marked_up"}
_NODE = {"kind", "path", "line", "sha", "own", "level", "basis", "reason", "places", "aside", "outside", "parents", "standing", "roots", "marks", "disputed", "human"}
_EDGE = {"source", "rel", "target", "path", "line", "idea", "critical", "checked", "key", "pin", "pin_level", "pin_problem", "pin_human", "unresolved", "human", "state",
         "why", "standing", "roots", "open", "event", "verified"}


def _form(s, cfg):
    """Problems of form. No value is repeated in a message: a wrong value may be a closed one."""
    bad = []
    if list(s) != ["format", "inputs", "registry", "retired", "nodes", "edges", "coverage"]:
        return ["the top level has other fields"]
    sha = lambda v: isinstance(v, dict) and set(v) == {"en", "ru"} and all(x is None or G.SHA.fullmatch(str(x)) for x in v.values())
    if any(c != "memory" and not cfg.readable(c) for c in s["inputs"]):
        bad.append("an input is not a public corner")
    if any(set(i) - _INPUT or not {"commit", "date", "read"} <= set(i) or i["commit"] is not None and not G.COMMIT.fullmatch(str(i["commit"])) for i in s["inputs"].values()):
        bad.append("an input has a wrong form")
    for k, n in s["nodes"].items():
        if corner_of(k) not in s["inputs"]:
            bad.append("a node belongs to no input")
        if set(n) - _NODE or not {"kind", "path", "line", "sha", "own", "standing"} <= set(n) or not sha(n["sha"]) or n.get("reason") not in (None, *REASONS) or set(n.get("human") or []) - CLASSES \
                or n["path"].startswith("private/"):
            bad.append("a node has a wrong form")
    for e in s["edges"]:
        t = e.get("target")
        ok = not set(e) - _EDGE and {"source", "rel", "target", "path", "line", "state"} <= set(e) and e["rel"] in G.TYPES and e["source"] in s["nodes"]
        ok = ok and (t is None and e.get("unresolved") in ("broken", NC) or t == "closed" or t in s["nodes"] or t in s["retired"])
        ok = ok and ("key" not in e or t == "closed" and G.KEY.fullmatch(e["key"])) and not (t in (None, "closed") and {"pin", "pin_level"} & set(e))
        ok = ok and ("pin" not in e or G.COMMIT.fullmatch(str(e["pin"].get("commit"))) and sha(e["pin"].get("sha")))
        if not ok:
            bad.append("a link has a wrong form")
    return sorted(set(bad))


def _journal_form(rows):
    bad = []
    for n, r in enumerate(rows, 1):
        ok = isinstance(r, dict) and r.get("id") == f"ge-{n:06d}" and r.get("event") in EVENT and not set(r) - set(ROW) and DAY.fullmatch(str(r.get("date")))
        if ok and r.get("redacted"):
            ok = set(r) == {"id", "event", "date", "redacted"}
        elif ok:
            ok = not set(r.get("what") or []) - WHAT and r.get("reason") in (None, *REASONS) and not set(r.get("human") or []) - CLASSES and ("source" in r or r.get("target"))
        if not ok:
            bad.append(f"{EVENTS}:{n}: the event has a wrong form or number")
    return bad


def _append_only(root, rows):
    """(errors, warnings): old lines are unchanged, except those that became a stub."""
    ref = None
    for cand in ("origin/main", "HEAD^1"):
        try:
            ref = G._git(root, "merge-base", "HEAD", cand).strip()
            break
        except (G.NotChecked, OSError):
            continue
    if not ref:
        return [], ["grounds state: append-only check of the journal skipped (no base commit here)"]
    try:
        before = [json.loads(x) for x in G._git(root, "show", f"{ref}:{EVENTS}").splitlines()]
    except (G.NotChecked, ValueError):
        return [], []                           # the journal is new
    stub = lambda r: {k: r.get(k) for k in ("id", "event", "date")} | {"redacted": True}
    if len(before) > len(rows) or any(b != a and a != stub(b) for a, b in zip(rows, before)):
        return [f"{EVENTS}: old lines were changed or removed; the journal is append-only"], []
    return [], []


def verify(root=HERE):
    """(errors, warnings). Offline: other repositories are not read, so their commits cannot fail a change of memory."""
    root = Path(root)
    have = {p: (root / p).exists() for p in (SNAPSHOT, EVENTS, PUBLIC)}
    if not have[SNAPSHOT]:
        return [f"grounds state: {p} exists without {SNAPSHOT}" for p in (EVENTS, PUBLIC) if have[p]], []
    try:
        return _verify(root)
    except Stop as e:
        return [f"grounds state: {e}"], []
    except Exception as e:                      # the text of the error may hold a value of the file
        return [f"grounds state: the snapshot cannot be checked ({type(e).__name__})"], []


def _verify(root):
    cfg, s, rows = Config(root), load_state(root), load_journal(root)
    say = lambda xs: [f"grounds state: {x}" for x in xs]
    err = _form(s, cfg) + _journal_form(rows)
    if err:
        return say(err), []
    text = (root / SNAPSHOT).read_text(encoding="utf-8")
    if dumps(s) != text:
        err.append(f"{SNAPSHOT} was edited by hand (other order or spacing)")
    for i in s["inputs"].values():
        cfg.known_dois |= set(i.get("own_dois") or [])
    # memory's own part as it is now
    tree = G.Tree(root, "HEAD", worktree=True)
    g = G.Graph(cfg)
    G.add_memory(g, tree)                       # all facts: a new origin of a cited fact may stand in any file
    mem = fragment(cfg, g, "memory", tree)
    now = mem["nodes"]
    raw = {**s, "nodes": dict(s["nodes"]), "registry": registry(cfg, tree)}
    raw["registry"] = {k: [x for x in v if x in s["nodes"]] for k, v in raw["registry"].items()}
    lost = 0
    for k, n in s["nodes"].items():
        if not k.startswith("memory:"):
            continue
        if k not in now:
            lost += 1
            continue
        m = {**now[k], "path": n["path"], "line": n["line"]}        # a moved line is not a change
        m["parents"] = [p for p in m.get("parents") or [] if p in now or p in cfg.series]       # a new public origin is a difference
        m["human"] = sorted(set(m.get("human") or []) | set(n.get("human") or []) - {"unknown"})
        raw["nodes"][k] = {a: b for a, b in m.items() if b not in (None, [])}
    fix = "commit the change, then run: python3 tools/grounds_state.py refresh --only memory"
    if lost:
        err.append(f"{lost} cited memory facts are not public any more; {fix}")
    else:
        fresh = compute(cfg, raw, rows)
        for part in ("registry", "nodes", "coverage"):
            for k in sorted(set(fresh[part]) | set(s[part])):
                if fresh[part].get(k) != s[part].get(k):
                    err.append(f"{k}: the snapshot differs from the present state of memory; {fix}")
        if fresh["edges"] != s["edges"]:
            n = sum(a != b for a, b in zip(fresh["edges"], s["edges"]))
            err.append(f"{n} links of the snapshot differ from the present state of memory; {fix}")
        if complete(cfg, raw, rows):
            err.append(f"a link waits for a recheck without an event; {fix}")
    names = {r[k] for r in rows for k in ("source", "target", "replaced_by") if r.get(k)}
    if any(corner_of(k) == "memory" and k not in now and k not in mem["retired"] for k in names):
        err.append(f"{EVENTS} names a fact that is not public; {fix}")
    if any(corner_of(r[k]) not in s["inputs"] for r in rows for k in ("source", "target") if r.get(k) not in (None, "closed")):
        err.append(f"{EVENTS} names a corner that is not public; {fix}")
    pub = root / PUBLIC
    if not pub.exists() or pub.read_text(encoding="utf-8") != dumps(public(s, cfg)):
        err.append(f"{PUBLIC} does not follow from the snapshot; run: python3 tools/build_public.py")
    try:
        gate(cfg, s, [text, *map(row_text, rows)])
    except Stop:
        err.append("the state names closed material")
    e, w = _append_only(root, rows)
    return say(err + e)[:20], w


# ---------------------------------------------------------------- sync: issues for direct dependents

CLASS = re.compile(r"<!-- asrp-grounds-class: ([a-z, ]+) -->")
MARK = re.compile(r"<!-- asrp-grounds-issue: (\S+ [a-z_]+(?: idea)? \S+ ge-\d{6}) -->")


def issue_key(e, event):
    return f"{e['source']} {e['rel']}{' idea' if e.get('idea') else ''} {e['target'] or 'broken'} {event}"


def plan(state, rows):
    """(issues to exist, the same for a person, keys that are still open, links that were not checked)."""
    by = {r["id"]: r for r in rows}
    up = defaultdict(list)
    for e in state["edges"]:
        if e["target"] in state["nodes"] and not e.get("idea"):
            up[e["target"]].append(e)
    want, human, still, unchecked = {}, {}, set(), set()
    for e in state["edges"]:
        if e["state"] == NC:
            unchecked.add(issue_key(e, "").strip())
        opened = [by[i] for i in e.get("open") or []]
        still |= {issue_key(e, r["id"]) for r in opened}
        last = {("weak" if r["event"] == "weakened" else "text"): r for r in opened}    # an older event keeps its issue, a new one is for the last
        for r in last.values():
            chain, seen, todo = [], {e["source"]}, [e["source"]]
            while todo:                         # the rest of the chain is listed, it gets no issue of its own (Q5)
                for x in up[todo.pop(0)]:
                    if x["source"] not in seen and x["rel"] in G.SUPPORT | {"announces"}:
                        seen.add(x["source"])
                        chain.append((x["source"], x["rel"]))
                        if x["rel"] != "announces":
                            todo.append(x["source"])
            why = e.get("human") or []
            (human if why else want)[issue_key(e, r["id"])] = {"edge": e, "event": r, "chain": chain, "why": why}
    return want, human, still, unchecked


HAPPENED = {"text": "its wording changed", "level": "its evidence level fell", "broken": "the link does not resolve"}


def issue_text(cfg, state, key, item):
    e, r = item["edge"], item["event"]
    c, ident = e["source"].split(":", 1)
    inp = state["inputs"][c]
    line = f"https://github.com/{G.ORG}/{cfg.corners[c]['repo']}/blob/{inp['commit']}/{e['path']}" + (f"#L{e['line']}" if e["line"] else "")
    if r["event"] == "weakened":
        what = f"it is now weak: {r['reason'].replace('_', ' ')}"
        if r["reason"] == "record_refuted":
            what += " (the record misreports its source; the claim itself is not disproved by this)"
    elif r["event"] == "retired":
        what = "it was retired" + (f" and replaced by `{r['replaced_by']}`" if r.get("replaced_by") else "")
    else:
        what = " and ".join(HAPPENED[w] for w in r["what"] if w in HAPPENED)
    ground = f"`{e['target']}`" if e["target"] else "broken"
    body = [f"The statement [`{ident}`]({line}) rests on or refers to a ground that needs a new look.", "",
            f"- Link: `{e['rel']}` → {ground}", f"- What happened: {what}", f"- Event: `{r['id']}`, {r['date']}, `{EVENTS}` in ASRP_All_Memory", ""]
    if item["chain"]:
        body += ["Further on the chain (no separate issue):", *[f"- `{k}` ({rel})" for k, rel in item["chain"][:30]]]
        body += [f"- and {len(item['chain']) - 30} more"] * (len(item["chain"]) > 30) + [""]
    body += ["This ends with a pull request that renews the pin (`checked.verdict: holds`), changes the statement or the link, or removes the link. "
             "If the ground is weak and the link still holds, `checked.accepts` names the event. The checker is not the author of the change (ADR-0018 D7).",
             "", f"<!-- asrp-grounds-issue: {key} -->", f"<!-- asrp-grounds-class: {', '.join(item['why']) or NOCLASS} -->"]
    return f"Recheck {ident}: " + (f"{e['rel']} {e['target']}" if e["target"] else "broken link"), "\n".join(body) + "\n"


def _gh(*a, body=None):
    try:
        r = subprocess.run(["gh", *a], capture_output=True, text=True, input=body)
    except OSError:
        return None
    return r.stdout if r.returncode == 0 else None      # its error text is not shown


def sync(cfg, out, apply=False, authors=()):
    """Print the plan; with `apply` carry it out. The second result is False when something failed."""
    state, rows = load_state(out), load_journal(out)
    if not state:
        raise Stop("there is no snapshot; run refresh first")
    if apply:                                   # issues follow the accepted state only, so that runs queue up behind it
        for p in (SNAPSHOT, EVENTS):
            try:
                main = G._git(cfg.memory, "show", f"origin/main:{p}")
            except G.NotChecked:
                main = None
            if main is None or not (out / p).exists() or main != (out / p).read_text(encoding="utf-8"):
                raise Stop("--apply works on the state merged into main only; run git fetch, or merge the refresh first")
    want, human, still, unchecked = plan(state, rows)
    lines, ok, have, failed, others = [], True, {}, set(), defaultdict(int)
    me = (_gh("api", "user", "--jq", ".login") or "").strip()
    ours = {x.lower() for x in (me, *authors) if x}      # anybody can write a mark into an issue of a public repository
    for c in sorted(set(state["inputs"]) - {"memory"}):
        got = me and _gh("issue", "list", "-R", f"{G.ORG}/{cfg.corners[c]['repo']}", "--state", "all", "--limit", "10000", "--json", "number,state,body,author") or None
        try:
            for i in json.loads(got) if got is not None else failed.add(c) or []:
                if str((i.get("author") or {}).get("login")).lower() not in ours:
                    others[c] += any(corner_of(k) == c for k in MARK.findall(i.get("body") or ""))
                    continue
                kind = CLASS.search(i.get("body") or "")
                for k in MARK.findall(i.get("body") or ""):
                    if corner_of(k) == c:
                        old = have.get(k)
                        if old is None or old[2] != "OPEN":
                            have[k] = c, int(i["number"]), str(i["state"]).upper(), kind and kind.group(1)
        except (ValueError, KeyError, TypeError):
            failed.add(c)
    for c in sorted(failed):
        lines.append(f"NOT CHECKED  {c}: its issues could not be listed; nothing is opened or closed there")
    for c, n in sorted(others.items()):         # the number only: a stranger wrote the rest
        if n:
            lines.append(f"not counted  {c}: {n} issue{'s' * (n > 1)} with our mark by other authors; there may be duplicates (see --author)")
    for k, item in sorted(want.items()):
        c = corner_of(k)
        if c in failed or k in have:
            continue
        done = "would open"
        if apply:
            title, body = issue_text(cfg, state, k, item)
            done = "opened" if _gh("issue", "create", "-R", f"{G.ORG}/{cfg.corners[c]['repo']}", "--title", title, "--body-file", "-", body=body) is not None else "FAILED to open"
            ok = ok and done == "opened"
        lines.append(f"{done:12} {k}")
    in_doubt = lambda k: k.rsplit(" ", 1)[0] in unchecked or not state["inputs"][corner_of(k)]["read"]
    links = {issue_key(e, "").strip(): e for e in state["edges"]}
    plainly = {r["id"] for r in rows if not r.get("redacted") and not r.get("human")}
    for k, (c, n, st, kind) in sorted(have.items()):
        if st != "OPEN" or k in still or in_doubt(k):
            continue
        link, event = k.rsplit(" ", 1)
        e = links.get(link)
        if e is None or e.get("human") or kind != NOCLASS or event not in plainly:      # a class, or nobody knows the class
            lines.append(f"{'a person':12} closes issue {n} in {c}: {k if e else event}")   # a link that is gone may name what is not public now
            continue
        done = "would close"
        if apply:
            done = "closed" if _gh("issue", "close", str(n), "-R", f"{G.ORG}/{cfg.corners[c]['repo']}", "--comment",
                                   "The link was rechecked (ADR-0018 D7).") is not None else "FAILED to close"
            ok = ok and done == "closed"
        lines.append(f"{done:12} issue {n} in {c}: {k}")
    lines += [f"{'needs a human':13} {k} ({', '.join(item['why'])})" for k, item in sorted(human.items())]
    return lines, ok


# ---------------------------------------------------------------- command line

def _summary(state):
    n = defaultdict(int)
    for e in state["edges"]:
        n[e["state"]] += 1
    return f"{len(state['nodes'])} nodes, {len(state['edges'])} links (" + ", ".join(f"{k} {v}" for k, v in sorted(n.items())) + ")"


def run(a):
    cfg = Config(a.memory or HERE)
    if not cfg.corners:
        raise Stop("memory has no rules/repos.yaml")
    out = Path(a.out or cfg.memory)
    if a.command == "verify":
        err, warn = verify(out)
        print(*(f"ERROR {e}" for e in err), *(f"warn  {w}" for w in warn), f"grounds state: {len(err)} errors", sep="\n")
        return int(bool(err))
    if a.command == "sync":
        lines, ok = sync(cfg, out, a.apply, a.author or ())
        print(*lines, f"grounds sync{'' if a.apply else ' (plan, nothing changed)'}: {len(lines)} lines", sep="\n")
        return 0 if ok else 1
    with tempfile.TemporaryDirectory(prefix="grounds-") as tmp:
        inputs = G.Inputs(a.base, a.cache or tmp, a.offline)
        state, events, notes = snapshot(cfg, inputs, out, a.force) if a.command == "snapshot" else refresh(cfg, inputs, out, set(a.only or ()), set(a.removed or ()))
    print(*(f"NOT CHECKED  {n}" for n in notes), *(f"event  {row_text(r)}" for r in events),
          f"grounds {a.command}: {_summary(state)}, {len(events)} new events", sep="\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="grounds_state", description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("snapshot", "refresh", "sync", "verify"))
    for o in ("--base", "--memory", "--cache", "--out"):
        ap.add_argument(o)
    for o in ("--only", "--removed", "--author"):
        ap.add_argument(o, action="append")
    for o in ("--offline", "--force", "--apply"):
        ap.add_argument(o, action="store_true")
    a = ap.parse_args(argv)
    try:
        return run(a)
    except Stop as e:
        print(f"grounds {a.command}: STOPPED: {e}")
    except Exception as e:                      # its text may hold an id or a path that is not public
        print(f"grounds {a.command}: STOPPED: {type(e).__name__}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
