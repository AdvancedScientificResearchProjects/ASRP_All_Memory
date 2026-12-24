#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014: validator for thesis splits brain/vnext-theses/<entity>.yaml (rules/schema.md § 10).

    python3 tools/vnext_theses.py [file ...]   # default: every brain/vnext-theses/*.yaml; exit 1 on errors

Reads only the public tree (brain/vnext/, brain/vnext-theses/). private/ is never opened.
check(root, files=None) -> (errors, warnings); also called from tools/check.py --schema.
load(root, entity) -> {statement: {"revision": str, "ids": set}} for tools/vnext_support.py (best effort, no validation).
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIR, COPY = "brain/vnext-theses", "brain/vnext"
FORMAT = "asrp.memory/vnext-theses-1"
TOP = {"format", "entity", "statements"}
STMT = {"statement", "revision", "theses"}
THESIS = {"id", "text_en"}
TEXT_MAX = 1000
THESIS_ID = re.compile(r"(.+)#t([1-9]\d*)")


RULE_PREFIX = "RULE:"


def load(root, entity):
    """Best-effort index of a theses file; {} when absent or unreadable."""
    p = Path(root) / DIR / f"{entity}.yaml"
    try:
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
    except (yaml.YAMLError, OSError, UnicodeDecodeError):
        return {}
    out = {}
    if isinstance(data, dict) and isinstance(data.get("statements"), list):
        for s in data["statements"]:
            if isinstance(s, dict) and isinstance(s.get("statement"), str) and isinstance(s.get("theses"), list):
                ts = [t for t in s["theses"] if isinstance(t, dict) and isinstance(t.get("id"), str)]
                out[s["statement"]] = {"revision": s.get("revision"),
                                       "ids": {t["id"] for t in ts},
                                       # editorial-rule theses ("RULE: cite X for Y"): a pointer to which source to cite
                                       "rules": {t["id"] for t in ts if str(t.get("text_en", "")).startswith(RULE_PREFIX)}}
    return out


def check_file(root, path):
    errs, warns = [], []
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
    if data.get("format") != FORMAT:
        E(f"format must be {FORMAT!r}")
    ent = data.get("entity")
    if ent != path.stem:
        E(f"entity {ent!r} must equal the file stem {path.stem!r}")
    cp = root / COPY / f"{path.stem}.yaml"
    if not cp.is_file():
        E(f"{COPY}/{path.stem}.yaml does not exist")
        return errs, warns
    try:
        doc = yaml.safe_load(cp.read_text(encoding="utf-8"))
        revs, order, claims = {}, [], {}
        for s in doc.get("statements") or []:
            order.append(s.get("id"))
            revs[s.get("id")] = s.get("revision")
            claims[s.get("id")] = " ".join(str((s.get("assertion") or {}).get("claim") or "").split())
    except (yaml.YAMLError, OSError, UnicodeDecodeError, AttributeError):
        E(f"{COPY}/{path.stem}.yaml cannot be read")
        return errs, warns
    stmts = data.get("statements")
    if not isinstance(stmts, list):
        E("statements must be a list")
        return errs, warns
    pos_of = {sid: n for n, sid in enumerate(order)}
    seen, last = set(), None
    for n, s in enumerate(stmts, 1):
        if not isinstance(s, dict):
            E(f"statement entry {n}: must be a mapping")
            continue
        if set(s) != STMT:
            E(f"statement entry {n}: keys unknown {sorted(set(s) - STMT)} missing {sorted(STMT - set(s))}")
            continue
        sid = s["statement"]
        tag = f"statement entry {n} {sid}"
        if not isinstance(sid, str):
            E(f"statement entry {n}: statement must be a string")
            continue
        if sid not in revs:
            E(f"{tag}: no such statement in {COPY}/{path.stem}.yaml")
        else:
            if not isinstance(s["revision"], str):
                E(f"{tag}: revision must be a string")
            elif s["revision"] != revs[sid]:
                W(f"{tag}: revision differs from the copy's statement revision, re-check the split")
            if last is not None and pos_of[sid] < last:
                W(f"{tag}: out of copy order")
            last = pos_of[sid]
        if sid in seen:
            E(f"{tag}: duplicate statement")
        seen.add(sid)
        th = s["theses"]
        if not isinstance(th, list) or not th:
            E(f"{tag}: theses must be a non-empty list")
            continue
        if len(th) < 2:
            E(f"{tag}: a single thesis is not a split, need at least 2")
        ids, prev, texts = set(), 0, set()
        for k, t in enumerate(th, 1):
            if not isinstance(t, dict) or set(t) != THESIS:
                E(f"{tag}: thesis {k} must be a mapping with exactly keys {sorted(THESIS)}")
                continue
            tid, txt = t["id"], t["text_en"]
            m = THESIS_ID.fullmatch(tid) if isinstance(tid, str) else None
            if not m or m.group(1) != sid:
                E(f"{tag}: thesis {k} id {tid!r} must look like '{sid}#t<n>' with n >= 1")
            else:
                num = int(m.group(2))
                if tid in ids:
                    E(f"{tag}: duplicate thesis id {tid}")
                elif num <= prev:
                    E(f"{tag}: thesis ids must ascend, {tid} after #t{prev}")
                ids.add(tid)
                prev = max(prev, num)
            if not isinstance(txt, str) or not txt.strip() or len(txt) > TEXT_MAX:
                E(f"{tag}: thesis {k} text_en must be a non-empty string of at most {TEXT_MAX} characters")
            else:
                norm = " ".join(txt.split())
                if norm in texts:
                    W(f"{tag}: thesis {k} text_en duplicates another thesis of the statement")
                texts.add(norm)
                if sid in claims and norm == claims[sid]:
                    W(f"{tag}: thesis {k} text_en equals the whole claim, not a split")
    return errs, warns


def check(root=ROOT, files=None):
    root = Path(root)
    if files is None:
        d = root / DIR
        files = sorted(d.glob("*.yaml")) if d.is_dir() else []
    errs, warns = [], []
    for f in files:
        e, w = check_file(root, Path(f))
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
    print(f"vnext-theses: {len(e)} errors, {len(w)} warnings")
    sys.exit(1 if e else 0)
