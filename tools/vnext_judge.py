#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014 step 6 prep: append one edge verdict event to brain/vnext-edge-events.jsonl (rules/schema.md § 10 "Судья (vnext_judge)").

    python3 tools/vnext_judge.py --entity E --statement ID --slot source|also --position N [--thesis ID#tN]
        --support S --availability A --inferred true|false|null --by agent:label [--note TEXT] [--dry-run]

Computes occurrence, occurrences, claim_sha, thesis_sha, source_id and revision from the current copy brain/vnext/<entity>.yaml,
sets recorded = date = today and link = blob/<HEAD>/brain/vnext/<entity>.yaml#L<line of the judged edge>.
Validates the new event together with the existing journal (vnext_events) before writing. Refuses a dirty working tree
(the link pins HEAD, the line must be the committed one) and refuses while rules/vnext-switch.yaml says canonical: v2
(until the switch verdicts go to brain/vnext-support/ sidecars). After appending it regenerates the copy
(vnext_corpus.write) and prints the CHECKPOINTS pair to add to tools/vnext_events.py.
Reads only the public tree; private/ is never opened.
"""
import argparse
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vnext_corpus as vc  # noqa: E402
import vnext_events as ve  # noqa: E402
import vnext_switch as sw  # noqa: E402
from migrate_vnext import digest  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


class Refused(Exception):
    pass


def _git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise Refused(f"git {' '.join(args)} failed")
    return r.stdout


def edge_line(text, statement, slot, position):
    """1-based line of the edge mapping `evidence.<slot>[position]` of statement `statement` in the copy text, or None."""
    node = yaml.compose(text)
    top = {k.value: v for k, v in node.value}
    for st in top["statements"].value:
        f = {k.value: v for k, v in st.value}
        if f["id"].value != statement:
            continue
        ev = {k.value: v for k, v in f["evidence"].value}
        target = ev.get(slot)
        if target is None:
            return None
        if slot == "source":
            return target.start_mark.line + 1 if isinstance(target, yaml.MappingNode) else None
        if isinstance(target, yaml.SequenceNode) and position < len(target.value):
            return target.value[position].start_mark.line + 1
        return None
    return None


def new_event(root, a, head, today, taken):
    """-> event dict. Raises Refused with the reason."""
    if a.slot not in ("source", "also"):
        raise Refused("slot must be source or also")
    p = root / ve.COPY / f"{a.entity}.yaml"
    if not p.is_file():
        raise Refused(f"{ve.COPY}/{a.entity}.yaml does not exist")
    text = p.read_text(encoding="utf-8")
    doc = yaml.safe_load(text)
    st = ve.edge_index([doc]).get(a.statement)
    if st is None:
        raise Refused(f"statement {a.statement} is not in {ve.COPY}/{a.entity}.yaml")
    edges = st["edges"][a.slot]
    hit = [(p_, s) for p_, s in edges if p_ == a.position]
    if not hit or not hit[0][1]:
        raise Refused(f"no {a.slot} edge at position {a.position} of {a.statement}")
    sid = hit[0][1]
    occ = sum(1 for p_, s in edges if p_ <= a.position and s == sid)
    total = sum(1 for _, s in edges if s == sid)
    line = edge_line(text, a.statement, a.slot, a.position)
    if line is None:
        raise Refused("cannot locate the edge line in the copy")
    thesis_sha = None
    if a.thesis is not None:
        txt = ve.load_theses(root).get(a.statement, {}).get(a.thesis)
        if txt is None:
            raise Refused(f"thesis {a.thesis} is not in brain/vnext-theses for {a.statement}")
        thesis_sha = digest(txt)
    rel = f"{ve.COPY}/{a.entity}.yaml"
    base = f"vj.{a.statement}.{a.slot}{a.position}" + (f".t{a.thesis.rsplit('#t', 1)[1]}" if a.thesis and "#t" in a.thesis else "")
    base = f"{base}.{today}"
    if not ve.ID.fullmatch(base):
        base = "vj." + digest([a.statement, a.slot, a.position, a.thesis, today])[:32]
    eid, n = base, 1
    while eid in taken:
        n += 1
        eid = f"{base}.{n}"
    e = {"id": eid, "claim": a.statement, "event": "reviewed", "slot": a.slot, "position": a.position,
         "occurrence": occ, "occurrences": total, "source_id": sid, "revision": st["revision"],
         "claim_sha": st["sha"], "support": a.support, "availability": a.availability, "inferred": a.inferred,
         "by": a.by, "date": today, "recorded": today, "source": f"{rel}:{line}",
         "link": f"{sw.REPO_URL}/blob/{head}/{rel}#L{line}"}
    if a.note is not None:
        e["note"] = a.note
    e["thesis"] = a.thesis
    e["thesis_sha"] = thesis_sha
    return {k: e[k] for k in sw.EVENT_ORDER if k in e}


def judge(root, a, today=None):
    """-> (event, journal bytes to write). Raises Refused."""
    root = Path(root)
    today = today or datetime.date.today()
    if vc.switch(root)[0] != "vnext":
        raise Refused("rules/vnext-switch.yaml says canonical: v2; use brain/vnext-support/ sidecars (tools/vnext_support.py) until the switch")
    if _git(root, "status", "--porcelain").strip():
        raise Refused("working tree is not clean; commit or stash first (the link pins HEAD)")
    head = _git(root, "rev-parse", "HEAD").strip()
    jp = root / ve.JOURNAL
    raw = jp.read_bytes() if jp.is_file() else b""
    rows, errs = ve.parse(raw)
    errs += ve.validate(rows, today)
    if errs:
        raise Refused(f"{ve.JOURNAL} is invalid: {errs[0]}")
    e = new_event(root, a, head, today.isoformat(), {r["id"] for _, r in rows})
    errs = ve.validate(rows + [(len(rows) + 1, e)], today)
    if errs:
        raise Refused(f"event is invalid: {errs[-1]}")
    return e, raw + (json.dumps(e, ensure_ascii=False) + "\n").encode("utf-8")


def _inferred(v):
    if v not in ("true", "false", "null"):
        raise argparse.ArgumentTypeError("inferred must be true, false or null")
    return {"true": True, "false": False, "null": None}[v]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--entity", required=True)
    ap.add_argument("--statement", required=True)
    ap.add_argument("--slot", required=True)
    ap.add_argument("--position", required=True, type=int)
    ap.add_argument("--thesis")
    ap.add_argument("--support", required=True)
    ap.add_argument("--availability", required=True)
    ap.add_argument("--inferred", required=True, type=_inferred)
    ap.add_argument("--by", required=True)
    ap.add_argument("--note")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root", default=str(ROOT))
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    try:
        e, data = judge(root, a)
    except Refused as r:
        print(f"ERROR {r}")
        return 2
    print(json.dumps(e, ensure_ascii=False))
    if a.dry_run:
        return 0
    (root / ve.JOURNAL).write_bytes(data)
    errs = vc.write(root)
    for x in errs:
        print("ERROR", x)
    print(f"appended {e['id']}; add to CHECKPOINTS in tools/vnext_events.py: ({len(data)}, \"{hashlib.sha256(data).hexdigest()}\")")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
