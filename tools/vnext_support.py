#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014: validator for per-edge verdict sidecars brain/vnext-support/<entity>.yaml (rules/schema.md § 10).

    python3 tools/vnext_support.py [file ...]   # default: every brain/vnext-support/*.yaml; exit 1 on errors

Reads only the public tree (brain/vnext/, brain/vnext-support/). private/ is never opened.
check(root, files=None) -> (errors, warnings); also called from tools/check.py --schema.
"""
import datetime
import re
import sys
from pathlib import Path

import yaml

import vnext_theses

ROOT = Path(__file__).resolve().parent.parent
DIR, COPY = "brain/vnext-support", "brain/vnext"
FORMAT = "asrp.memory/vnext-support-1"
FORMAT2 = "asrp.memory/vnext-support-2"
FORMATS = (FORMAT, FORMAT2)
TOP = {"format", "entity", "rows"}
ROW = {"statement", "slot", "position", "revision", "source_id", "support", "availability",
       "inferred", "judged_by", "judged_at", "thesis", "note"}
ROW_REQ = ROW - {"note"}
SLOTS = ("source", "also")
SUPPORT = {"supports", "partial", "not_supported", "unknown", "not_applicable"}
AVAIL = {"available", "unavailable", "pointer_off", "unknown"}
JUDGED_BY = re.compile(r"^[a-z0-9][a-z0-9._-]*:[a-z0-9][a-z0-9._+-]*$")
MASKED = "closed ASRP materials"
REGISTRY_NOTE = "registry record, not the text"
EDITORIAL_NOTE = "editorial rule"
NOTE_MAX = 500
NEAR_NOTE = re.compile(r"pointer off: line \d+(-\d+)?")
FILE_LOC = re.compile(r"^[^\s:]\S*:\d+(-\d+)?$")


def edge_index(doc):
    """-> ({(statement, slot, position): source_id}, {statement: revision}, [statement ids in order], {source_id: locator})."""
    edges, revs, order = {}, {}, []
    for s in doc.get("statements") or []:
        sid = s.get("id")
        order.append(sid)
        revs[sid] = s.get("revision")
        ev = s.get("evidence") or {}
        src = ev.get("source")
        if isinstance(src, dict):
            edges[(sid, "source", 0)] = src.get("source_id")
        for i, e in enumerate(ev.get("also") or []):
            if isinstance(e, dict):
                edges[(sid, "also", i)] = e.get("source_id")
    return edges, revs, order, doc.get("sources") or {}


def check_file(root, path, today=None):
    errs, warns = [], []
    today = today or datetime.date.today()
    rel = path.relative_to(root).as_posix() if path.is_absolute() and root in path.parents else str(path)

    def E(m):
        errs.append(f"{rel}: {m}")

    def W(m):
        warns.append(f"{rel}: {m}")

    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (yaml.YAMLError, OSError, UnicodeDecodeError):
        return [f"{rel}: cannot be read as YAML"], warns
    if not isinstance(data, dict):
        return [f"{rel}: top level must be a mapping"], warns
    if set(data) != TOP:
        E(f"top-level keys must be exactly {sorted(TOP)}, got unknown {sorted(set(data) - TOP)} missing {sorted(TOP - set(data))}")
    fmt = data.get("format")
    if fmt not in FORMATS:
        E(f"format must be one of {list(FORMATS)}")
    ent = data.get("entity")
    if ent != path.stem:
        E(f"entity {ent!r} must equal the file stem {path.stem!r}")
    cp = root / COPY / f"{path.stem}.yaml"
    if not cp.is_file():
        E(f"{COPY}/{path.stem}.yaml does not exist")
        return errs, warns
    try:
        doc = yaml.safe_load(cp.read_text(encoding="utf-8"))
        edges, revs, order, sources = edge_index(doc)
    except (yaml.YAMLError, OSError, UnicodeDecodeError, AttributeError):
        E(f"{COPY}/{path.stem}.yaml cannot be read")
        return errs, warns
    meta = (doc.get("metadata") or {}).get("entity")
    if meta != path.stem:
        E(f"{COPY}/{path.stem}.yaml: metadata.entity is {meta!r}")
    rows = data.get("rows")
    if not isinstance(rows, list):
        E("rows must be a list")
        return errs, warns
    pos_of = {sid: n for n, sid in enumerate(order)}
    seen, last = set(), None
    theses = vnext_theses.load(root, path.stem) if fmt == FORMAT2 else {}
    edge_rows = {}  # (statement, slot, position) -> [thesis values]
    warned_rev = set()
    for n, r in enumerate(rows, 1):
        if not isinstance(r, dict):
            E(f"row {n}: must be a mapping")
            continue
        keys = set(r)
        if keys - ROW or ROW_REQ - keys:
            E(f"row {n}: keys unknown {sorted(keys - ROW)} missing {sorted(ROW_REQ - keys)}")
            continue
        key = (r["statement"], r["slot"], r["position"])
        th = r["thesis"]
        full = key + (th if isinstance(th, str) else None,)
        tag = f"row {n} {key[0]}/{key[1]}/{key[2]}" + (f"/{th}" if isinstance(th, str) else "")
        ok_key = (isinstance(r["statement"], str) and isinstance(r["slot"], str) and r["slot"] in SLOTS and isinstance(r["position"], int)
                  and not isinstance(r["position"], bool))
        if not ok_key:
            E(f"{tag}: statement must be a string, slot source|also, position an integer")
        elif key not in edges:
            E(f"{tag}: no such evidence edge in {COPY}/{path.stem}.yaml")
        else:
            if full in seen:
                E(f"{tag}: duplicate key")
            seen.add(full)
            edge_rows.setdefault(key, []).append(th)
            if r["source_id"] != edges[key]:
                E(f"{tag}: source_id {r['source_id']!r} differs from the edge's {edges[key]!r}")
            if r["revision"] != revs.get(key[0]):
                W(f"{tag}: revision differs from the copy's statement revision, re-judge")
            order_key = (pos_of[key[0]], SLOTS.index(key[1]), key[2])
            if last is not None and order_key < last:
                W(f"{tag}: row out of order (copy order, then source before also, then position)")
            last = order_key
        if not isinstance(r["revision"], str) or not isinstance(r["source_id"], str):
            E(f"{tag}: revision and source_id must be strings")
        sup, av = r["support"], r["availability"]
        if not isinstance(sup, str) or sup not in SUPPORT:
            E(f"{tag}: support {sup!r} not in {sorted(SUPPORT)}")
        if not isinstance(av, str) or av not in AVAIL:
            E(f"{tag}: availability {av!r} not in {sorted(AVAIL)}")
        if r["inferred"] is not None and not isinstance(r["inferred"], bool):
            E(f"{tag}: inferred must be true, false or null")
        jb = r["judged_by"]
        if not (isinstance(jb, str) and JUDGED_BY.fullmatch(jb)):
            E(f"{tag}: judged_by {jb!r} must look like agent:label")
        ja = r["judged_at"]
        if isinstance(ja, datetime.datetime) or not isinstance(ja, (datetime.date, str)):
            E(f"{tag}: judged_at must be a YYYY-MM-DD date")
        else:
            d = None
            if isinstance(ja, datetime.date):
                d = ja
            elif re.fullmatch(r"\d{4}-\d\d-\d\d", ja):
                try:
                    d = datetime.date.fromisoformat(ja)
                except ValueError:
                    pass
            if d is None:
                E(f"{tag}: judged_at {ja!r} is not a valid YYYY-MM-DD date")
            elif d > today:
                E(f"{tag}: judged_at {ja} is in the future")
        if th is not None:
            if fmt != FORMAT2:
                E(f"{tag}: thesis must be null in {FORMAT}")
            elif not isinstance(th, str):
                E(f"{tag}: thesis must be null or a string '<fact id>#t<n>'")
            elif not th.startswith(f"{r['statement']}#t"):
                E(f"{tag}: thesis {th!r} prefix must equal the row's statement")
            elif r["statement"] not in theses or th not in theses[r["statement"]]["ids"]:
                E(f"{tag}: thesis {th!r} does not exist in brain/vnext-theses/{path.stem}.yaml")
            elif r["statement"] not in warned_rev and theses[r["statement"]]["revision"] != revs.get(r["statement"]):
                warned_rev.add(r["statement"])
                W(f"{tag}: theses file revision for {r['statement']} differs from the copy's, re-check the split")
        note = r.get("note")
        if "note" in r and (not isinstance(note, str) or len(note) > NOTE_MAX):
            E(f"{tag}: note must be a string of at most {NOTE_MAX} characters")
            note = None
        if isinstance(note, str) and note.startswith("pointer off") and not NEAR_NOTE.match(note):
            E(f"{tag}: note starting 'pointer off' must match 'pointer off: line N' or 'line N-M'")
        if isinstance(sup, str) and isinstance(av, str) and sup in SUPPORT and av in AVAIL:
            if av != "available" and sup not in ("unknown", "not_applicable"):
                E(f"{tag}: availability {av} allows only support unknown or not_applicable, got {sup}")
            rule_ok = (isinstance(note, str) and note.startswith(EDITORIAL_NOTE) and isinstance(th, str)
                       and th in theses.get(r["statement"], {}).get("rules", ()))
            if sup == "not_applicable" and av == "available" and not rule_ok and not (isinstance(note, str) and REGISTRY_NOTE in note):
                W(f"{tag}: not_applicable with available needs note {REGISTRY_NOTE!r}"
                  f" (or {EDITORIAL_NOTE!r} on a thesis whose text starts with {vnext_theses.RULE_PREFIX!r})")
        loc = sources.get(edges.get(key)) if ok_key and key in edges else None
        if loc == MASKED and av not in ("pointer_off", "unknown"):
            W(f"{tag}: masked source ({MASKED}) should have availability pointer_off or unknown")
        if av == "pointer_off" and isinstance(loc, str) and FILE_LOC.match(loc) and sup != "not_applicable":
            W(f"{tag}: pointer_off on a path:line locator {loc!r}; nearby evidence is available + note 'pointer off: line N'")
    for key, ths in edge_rows.items():
        if None in ths and len(ths) > 1:
            E(f"edge {key[0]}/{key[1]}/{key[2]}: either one row with thesis null or rows only with theses, not both")
    return errs, warns


IMPORT_CMD = "python3 tools/vnext_switch.py --import-sidecar FILE"


def check(root=ROOT, files=None, today=None):
    """After the switch (rules/vnext-switch.yaml: canonical: vnext) brain/vnext-support/ must be empty: verdicts live in the journal.
    Before it, behaviour is unchanged."""
    root = Path(root)
    import vnext_corpus
    if vnext_corpus.switch(root)[0] == "vnext":
        d = root / DIR
        found = sorted(p for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
        if files:
            found = sorted({*found, *(Path(f) for f in files if Path(f).is_file() and d.resolve() in Path(f).resolve().parents)})
        return [f"{p.relative_to(root).as_posix() if root in p.parents else p}: verdict sidecars are retired (canonical: vnext), the verdicts are "
                f"events in brain/vnext-edge-events.jsonl; append this file with `{IMPORT_CMD}` and delete it" for p in found], []
    if files is None:
        d = root / DIR
        files = sorted(d.glob("*.yaml")) if d.is_dir() else []
    errs, warns = [], []
    for f in files:
        e, w = check_file(root, Path(f), today)
        errs += e
        warns += w
    return errs, warns


if __name__ == "__main__":
    a = [Path(x).resolve() for x in sys.argv[1:]] or None
    e, w = check(ROOT, a)
    for m in w:
        print("WARN", m)
    for m in e:
        print("ERROR", m)
    print(f"vnext-support: {len(e)} errors, {len(w)} warnings")
    sys.exit(1 if e else 0)
