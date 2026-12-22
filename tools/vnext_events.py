#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014: edge verdict journal brain/vnext-edge-events.jsonl (rules/schema.md § 10 "Журнал рёбер").

    python3 tools/vnext_events.py             # validate the journal, print counts
    python3 tools/vnext_events.py --orphans   # list events that no longer match an edge; exit 0

validate(rows) -> errors; verify_prefix(raw) -> errors (append-only via CHECKPOINTS);
replay(rows, index, aliases) -> (state, orphans). A missing or empty journal is valid.
Reads only the public tree (brain/vnext/, rules/id-aliases.yaml). private/ is never opened.
Also called from tools/check.py --schema (validation only; the journal does not affect levels or ranks).
"""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from migrate_vnext import digest  # noqa: E402
from vnext_support import AVAIL, JUDGED_BY, NEAR_NOTE, NOTE_MAX, SLOTS, SUPPORT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
JOURNAL = "brain/vnext-edge-events.jsonl"
COPY = "brain/vnext"
THESES = "brain/vnext-theses"
ALIASES = "rules/id-aliases.yaml"
EVENTS = {"reviewed"}
KEYS = {"id", "claim", "event", "slot", "position", "occurrence", "occurrences", "source_id", "revision", "claim_sha",
        "support", "availability", "inferred", "by", "date", "recorded", "source", "link", "note", "thesis", "thesis_sha"}
REQUIRED = KEYS - {"note"}
ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
THESIS_ID = re.compile(r"^(?P<claim>.+)#t(?P<n>[1-9][0-9]*)$")
SHA = re.compile(r"^[0-9a-f]{64}$")
SOURCE_ID = re.compile(r"^s-[0-9a-f]{64}$")
SOURCE = re.compile(r"^(?P<path>brain/(?:vnext-support|vnext)/(?!.*\.\.)[^\s:#]+):(?P<line>[1-9][0-9]*)$")
LINK = re.compile(r"^https://github\.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/[0-9a-f]{40}/"
                  r"(?P<path>brain/(?:vnext-support|vnext)/(?!.*\.\.)[^\s#]+)#L(?P<line>[1-9][0-9]*)$")

# Append a checkpoint (byte length, SHA-256) for each accepted batch, as in tools/evolution.py. Older prefixes must still match.
CHECKPOINTS = []


def _date(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d\d-\d\d", value):
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def validate_row(r, today=None):
    """Errors for one event (a decoded JSON object)."""
    today = today or datetime.date.today()
    if not isinstance(r, dict):
        return ["event must be an object"]
    if set(r) - KEYS or REQUIRED - set(r):
        return [f"keys unknown {sorted(set(r) - KEYS)} missing {sorted(REQUIRED - set(r))}"]
    errs = []
    for k in ("id", "claim", "revision"):
        if not isinstance(r[k], str) or not r[k].strip():
            errs.append(f"{k} must be a non-empty string")
    if isinstance(r["id"], str) and r["id"].strip() and not ID.fullmatch(r["id"]):
        errs.append("id must match [A-Za-z0-9][A-Za-z0-9._-]*")
    if not isinstance(r["event"], str) or r["event"] not in EVENTS:
        errs.append(f"event {r['event']!r} not in {sorted(EVENTS)}")
    slot, pos, occ = r["slot"], r["position"], r["occurrence"]
    isint = lambda v: isinstance(v, int) and not isinstance(v, bool)  # noqa: E731
    if not isinstance(slot, str) or slot not in SLOTS:
        errs.append("slot must be source or also")
    if not isint(pos) or pos < 0:
        errs.append("position must be an integer >= 0")
    if not isint(occ) or occ < 1:
        errs.append("occurrence must be an integer >= 1")
    if slot == "source" and (pos != 0 or occ != 1):
        errs.append("slot source needs position 0 and occurrence 1")
    if isint(pos) and isint(occ) and occ > pos + 1:
        errs.append("occurrence cannot exceed position + 1")
    total = r["occurrences"]
    if not isint(total) or total < 1:
        errs.append("occurrences must be an integer >= 1")
    elif isint(occ) and occ > total:
        errs.append("occurrence cannot exceed occurrences")
    elif slot == "source" and total != 1:
        errs.append("slot source needs occurrences 1")
    if not isinstance(r["source_id"], str) or not SOURCE_ID.fullmatch(r["source_id"]):
        errs.append("source_id must be s- plus 64 hex characters")
    if not isinstance(r["claim_sha"], str) or not SHA.fullmatch(r["claim_sha"]):
        errs.append("claim_sha must be 64 hex characters")
    sup, av = r["support"], r["availability"]
    if not isinstance(sup, str) or sup not in SUPPORT:
        errs.append(f"support {sup!r} not in {sorted(SUPPORT)}")
    if not isinstance(av, str) or av not in AVAIL:
        errs.append(f"availability {av!r} not in {sorted(AVAIL)}")
    if isinstance(sup, str) and isinstance(av, str) and sup in SUPPORT and av in AVAIL \
            and av != "available" and sup not in ("unknown", "not_applicable"):
        errs.append(f"availability {av} allows only support unknown or not_applicable, got {sup}")
    if r["inferred"] is not None and not isinstance(r["inferred"], bool):
        errs.append("inferred must be true, false or null")
    if not isinstance(r["by"], str) or not JUDGED_BY.fullmatch(r["by"]):
        errs.append("by must look like agent:label")
    d, rec = _date(r["date"]), _date(r["recorded"])
    for k, v in (("date", d), ("recorded", rec)):
        if v is None:
            errs.append(f"{k} must be a valid YYYY-MM-DD date")
        elif v > today:
            errs.append(f"{k} is in the future")
    if d and rec and d > rec:
        errs.append("date is later than recorded")
    src, link = r["source"], r["link"]
    m = SOURCE.fullmatch(src) if isinstance(src, str) else None
    if not m:
        errs.append("source must be path:line")
    lm = LINK.fullmatch(link) if isinstance(link, str) else None
    if not lm:
        errs.append("link must be a pinned blob/<40 hex sha>/path#L<line> URL of this repository")
    if m and lm and (m["path"], m["line"]) != (lm["path"], lm["line"]):
        errs.append("link path and line must equal source")
    th, tsha = r["thesis"], r["thesis_sha"]
    if th is None:
        if tsha is not None:
            errs.append("thesis_sha must be null when thesis is null")
    else:
        m = THESIS_ID.fullmatch(th) if isinstance(th, str) else None
        if not m:
            errs.append("thesis must be null or '<claim>#t<n>' with n >= 1")
        elif isinstance(r["claim"], str) and m["claim"] != r["claim"]:
            errs.append("thesis prefix must equal claim")
        if not isinstance(tsha, str) or not SHA.fullmatch(tsha):
            errs.append("thesis_sha must be 64 hex characters when thesis is set")
    note = r.get("note")
    if "note" in r:
        if not isinstance(note, str) or len(note) > NOTE_MAX:
            errs.append(f"note must be a string of at most {NOTE_MAX} characters")
        elif note.startswith("pointer off") and not NEAR_NOTE.match(note):
            errs.append("note starting 'pointer off' must match 'pointer off: line N' or 'line N-M'")
    return errs


def parse(raw):
    """bytes -> (rows, errors). Every line is one JSON object, the file ends with a newline."""
    if not raw:
        return [], []
    errs = []
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return [], ["journal is not valid UTF-8"]
    if not text.endswith("\n"):
        errs.append("journal must end with a newline")
    rows = []
    for n, line in enumerate(text.split("\n")[:-1] if text.endswith("\n") else text.split("\n"), 1):
        if not line.strip():
            errs.append(f"line {n}: blank line")
            continue
        try:
            rows.append((n, json.loads(line)))
        except ValueError:
            errs.append(f"line {n}: not valid JSON")
    return rows, errs


def validate(rows, today=None):
    """rows: [(line, event)] -> errors: row rules, unique id, recorded non-decreasing."""
    errs, seen, last, kinds = [], set(), None, {}
    for n, r in rows:
        errs.extend(f"line {n}: {m}" for m in validate_row(r, today))
        if not isinstance(r, dict):
            continue
        if isinstance(r.get("id"), str):
            if r["id"] in seen:
                errs.append(f"line {n}: duplicate id {r['id']}")
            seen.add(r["id"])
        try:
            edge = (r["claim"], r["slot"], r["source_id"], r["occurrence"], r["occurrences"])
            kinds.setdefault(edge, {}).setdefault(r["thesis"] is None, n)
        except (KeyError, TypeError):
            pass
        rec = r.get("recorded")
        if _date(rec):
            if last is not None and rec < last:
                errs.append(f"line {n}: recorded {rec} is earlier than the previous row's {last}")
            last = max(last or rec, rec)
    for edge, k in kinds.items():
        if len(k) == 2:
            errs.append(f"line {max(k.values())}: edge {edge[0]} {edge[1]} {edge[3]} mixes thesis-null and thesis verdicts")
    return errs


def mixed(rows, index, aliases=None):
    """Errors for edges (resolved through aliases) whose applicable events mix thesis null and thesis rows."""
    kinds = {}
    for e in rows:
        key, _ = resolve(e, index, aliases)
        if key is not None:
            kinds.setdefault(key[:3], set()).add(key[3] is None)
    return [f"edge {k[0]} {k[1]} {k[2]} mixes thesis-null and thesis verdicts" for k, v in sorted(kinds.items(), key=str)
            if len(v) == 2]


def verify_prefix(raw, checkpoints=None):
    """Append-only: every accepted prefix keeps its hash, the file ends at the last checkpoint."""
    cps = CHECKPOINTS if checkpoints is None else checkpoints
    errs = []
    for length, expected in cps:
        if hashlib.sha256(raw[:length]).hexdigest() != expected:
            errs.append("accepted edge event history changed")
            break
    else:
        last = cps[-1][0] if cps else 0
        if len(raw) != last:
            errs.append("append a checkpoint for the new batch" if len(raw) > last else "accepted edge event history changed")
    return errs


def edge_index(docs, theses=None):
    """docs: [v-next copy documents]; theses: {statement id: {thesis id: text_en}} (brain/vnext-theses)
    -> {statement id: {'sha', 'revision', 'edges': {slot: [(position, source_id)]}, 'theses': {thesis id: H(text_en)}}}."""
    theses = theses or {}
    out = {}
    for doc in docs:
        for s in doc.get("statements") or []:
            ev = s.get("evidence") or {}
            edges = {"source": [], "also": []}
            if isinstance(ev.get("source"), dict):
                edges["source"].append((0, ev["source"].get("source_id")))
            for i, e in enumerate(ev.get("also") or []):
                if isinstance(e, dict):
                    edges["also"].append((i, e.get("source_id")))
            out[s.get("id")] = {"sha": digest((s.get("assertion") or {}).get("claim")),
                                "revision": s.get("revision"), "edges": edges,
                                "theses": {t: digest(x) for t, x in (theses.get(s.get("id")) or {}).items()}}
    return out


def resolve(event, index, aliases=None):
    """-> ((statement id, slot, position, thesis id or None), None) or (None, reason). The edge is found by slot, source_id and occurrence."""
    sid = event["claim"]
    seen = set()
    while sid not in index and aliases and sid in aliases and sid not in seen:
        seen.add(sid)
        sid = aliases[sid]
    if sid not in index:
        return None, "statement is gone"
    st = index[sid]
    if event["claim_sha"] != st["sha"]:
        return None, "claim text changed"
    hits = [p for p, s in st["edges"][event["slot"]] if s == event["source_id"]]
    if not hits:
        return None, "edge locator changed or removed"
    if len(hits) != event["occurrences"]:
        return None, "occurrence count changed"
    thesis = None
    if event["thesis"] is not None:
        thesis = sid + "#t" + event["thesis"].rsplit("#t", 1)[1]   # fact aliases carry the thesis prefix along
        if thesis not in st["theses"]:
            return None, "thesis removed"
        if st["theses"][thesis] != event["thesis_sha"]:
            return None, "thesis text changed"
    return (sid, event["slot"], hits[event["occurrence"] - 1], thesis), None


def replay(rows, index, aliases=None, at=None):
    """rows: validated events in file order -> (state, orphans).

    state: {(statement id, slot, position, thesis id or None): {support, availability, inferred, event, by, date, note?}}.
    An event applies when the statement (through fact id aliases), the claim text (claim_sha), the slot and the
    occurrence of source_id still match; a thesis event also needs the thesis in brain/vnext-theses with the same
    thesis_sha (H(text_en)), otherwise it is an orphan (thesis removed / thesis text changed). Among applicable events the last by (recorded, file order) wins.
    Edges with no applicable event are absent (unknown). orphans: [(event, reason)], never dropped.
    revision and the other history keys do not take part. at: ignore events recorded after that date."""
    state, orphans, order = {}, [], sorted(enumerate(rows), key=lambda t: (t[1]["recorded"], t[0]))
    for _, e in order:
        if at is not None and e["recorded"] > at:
            continue
        key, why = resolve(e, index, aliases)
        if key is None:
            orphans.append((e, why))
            continue
        v = {k: e[k] for k in ("support", "availability", "inferred", "by", "date")}
        v["event"] = e["id"]
        if "note" in e:
            v["note"] = e["note"]
        state[key] = v
    # An applicable event overwritten by a later one is history, not an orphan.
    return state, orphans


def load_aliases(root):
    p = Path(root) / ALIASES
    if not p.is_file():
        return {}
    data = yaml.safe_load(p.read_text(encoding="utf-8")) or []
    return {a["id"]: a["folded_into"] for a in data if isinstance(a, dict) and a.get("kind") == "fact"
            and isinstance(a.get("id"), str) and isinstance(a.get("folded_into"), str)}


def load_index(root):
    d = Path(root) / COPY
    docs = [yaml.safe_load(p.read_text(encoding="utf-8")) for p in sorted(d.glob("*.yaml"))] if d.is_dir() else []
    return edge_index([x for x in docs if isinstance(x, dict)], load_theses(root))


def load_theses(root):
    """{statement id: {thesis id: text_en}} from brain/vnext-theses/*.yaml (best effort, no validation)."""
    d, out = Path(root) / THESES, {}
    for p in sorted(d.glob("*.yaml")) if d.is_dir() else []:
        try:
            data = yaml.safe_load(p.read_text(encoding="utf-8"))
        except (yaml.YAMLError, OSError, UnicodeDecodeError):
            continue
        for s in (data.get("statements") if isinstance(data, dict) else None) or []:
            if isinstance(s, dict) and isinstance(s.get("theses"), list):
                out[s.get("statement")] = {t["id"]: t["text_en"] for t in s["theses"]
                                           if isinstance(t, dict) and isinstance(t.get("id"), str) and isinstance(t.get("text_en"), str)}
    return out


def check(root=ROOT, today=None):
    """-> errors. A missing or empty journal is valid."""
    p = Path(root) / JOURNAL
    if not p.is_file():
        return []
    raw = p.read_bytes()
    rows, errs = parse(raw)
    errs = errs + validate(rows, today) + verify_prefix(raw)
    if not errs:
        errs += mixed([r for _, r in rows], load_index(root), load_aliases(root))
    return [f"{JOURNAL}: {m}" for m in errs]


if __name__ == "__main__":
    errs = check(ROOT)
    for m in errs:
        print("ERROR", m)
    p = ROOT / JOURNAL
    rows = [r for _, r in parse(p.read_bytes())[0]] if p.is_file() else []
    if not errs and "--orphans" in sys.argv:
        state, orphans = replay(rows, load_index(ROOT), load_aliases(ROOT))
        for e, why in orphans:
            print(f"ORPHAN {e['id']} {e['claim']} {e['slot']}/{e['position']}: {why}")
    elif not errs:
        state, orphans = replay(rows, load_index(ROOT), load_aliases(ROOT))
        print(f"vnext-edge-events: {len(rows)} events, {len(state)} edges with a verdict, {len(orphans)} orphans")
    print(f"vnext-edge-events: {len(errs)} errors")
    sys.exit(1 if errs else 0)
