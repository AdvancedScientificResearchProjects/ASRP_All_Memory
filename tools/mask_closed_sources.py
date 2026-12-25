#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Take closed source references out of the public tree (ADR-0009 D9).

    python3 tools/mask_closed_sources.py                         # dry run: what is closed, where
    python3 tools/mask_closed_sources.py --write --decisions d1.yaml [d2.yaml …]

A public fact or link that cites a closed ASRP repository (tools/closed_sources.py) is handled by a reviewed decision:
  MOVE  the fact goes to private/brain/facts/<same file>.yaml (visibility internal): its content is closed material;
  KEEP  the fact stays public; every closed reference in it becomes `closed ASRP materials` and the exact reference is
        kept in private/brain/closed-sources.yaml under the fact id.
Links are always KEEP (both ends are public neurons, V3): their closed source/evidence is masked the same way and kept
in the map under `<strong|weak>:<from>|<type>|<to>`.
Decisions come from a classifier and an independent reviewer ({id, decision}); a fact with closed references and no
decision stops the write.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from closed_sources import CLOSED_ID_RE, MAP, MASK, ROOT, closed_refs, read_map, write_map  # noqa: E402

DUMP = dict(allow_unicode=True, sort_keys=False, width=120)


def mask_str(s: str) -> str:
    for r in sorted(set(closed_refs(s)), key=len, reverse=True):
        m = CLOSED_ID_RE.fullmatch(r)   # the name of the study or hub is public, the id is not (owner, 2026-12-24)
        s = re.sub(re.escape(r) + r"(?![\w-])", f"{m.group(1)}:({MASK})" if m else MASK, s)   # whole id: one can prefix another
    return re.sub(rf"((?:[a-z0-9-]+:\()?{MASK}\)?)(?:,\s+\1(?!\w))+", r"\1", s)      # a list of equal masks is one mask


def mask_list(xs):
    out = []
    for x in xs or []:
        m = mask_str(x) if isinstance(x, str) else x
        if m not in out:
            out.append(m)
    return out


def mask_record(rec: dict, list_keys=("also", "evidence")) -> dict:
    """Mask every closed reference in the record in place; return the original values that changed."""
    orig = {}
    for k, v in list(rec.items()):
        if isinstance(v, str) and closed_refs(v):
            orig[k] = v
            rec[k] = mask_str(v)
        elif isinstance(v, list) and any(isinstance(x, str) and closed_refs(x) for x in v):
            orig[k] = list(v)
            rec[k] = mask_list(v)
    return orig


def item_lines(text: str) -> list[int]:
    """First line of every record: of the list itself (links) or of the list under `facts`."""
    node = yaml.compose(text, Loader=yaml.SafeLoader)
    if isinstance(node, yaml.MappingNode):
        node = next((v for k, v in node.value if k.value == "facts"), None)
    return [n.start_mark.line for n in node.value] if isinstance(node, yaml.SequenceNode) else []


def rewrite(path: Path, data, kept: list[int]) -> None:
    """Dump `data` over the file and put its comment lines back: yaml.safe_dump drops them, and tools/import_corners.py finds
    its generated blocks by them. `kept`: the old index of every record that is still in `data`."""
    old = path.read_text(encoding="utf-8")
    new = yaml.safe_dump(data, **DUMP)
    was, now, lines = item_lines(old), item_lines(new), new.splitlines()
    before: dict[int, list[str]] = {}   # line of the new text -> comments that stand before it
    for n, line in enumerate(old.splitlines()):
        if line.startswith("#"):
            after = next((i for i, k in enumerate(kept) if was[k] > n), None)   # the next record that stayed
            before.setdefault(len(lines) if after is None else now[after], []).append(line)
    out = [x for i in range(len(lines) + 1) for x in before.get(i, []) + lines[i:i + 1]]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--decisions", nargs="*", default=[])
    a = ap.parse_args()
    dec = {}
    for p in a.decisions:
        for d in yaml.safe_load(Path(p).read_text()) or []:
            dec[d["id"]] = d["decision"].upper()
    if a.write:
        undecided = [x["id"] for f in sorted((ROOT / "brain/facts").glob("*.yaml"))
                     for d in [yaml.safe_load(f.read_text()) or {}] if d.get("visibility") == "public"
                     for x in d.get("facts") or [] if any(closed_refs(s) for s in _strings(x)) and x["id"] not in dec]
        if undecided:
            sys.exit(f"refusing to write: {len(undecided)} facts with a closed reference have no reviewed decision, "
                     f"e.g. {', '.join(undecided[:5])}")
    cmap = read_map(MAP)
    moved, kept, links, missing = [], [], 0, []
    for f in sorted((ROOT / "brain/facts").glob("*.yaml")):
        d = yaml.safe_load(f.read_text()) or {}
        if d.get("visibility") != "public":
            continue
        stay, go, changed = [], [], False
        order = {id(x): i for i, x in enumerate(d.get("facts") or [])}
        for x in d.get("facts") or []:
            if not any(closed_refs(s) for s in _strings(x)):
                stay.append(x); continue
            k = dec.get(x["id"])
            if k == "MOVE":
                go.append(x); moved.append(x["id"]); changed = True
            elif k == "KEEP":
                orig = mask_record(x)
                cmap["facts"][x["id"]] = {**cmap["facts"].get(x["id"], {}), **orig}
                stay.append(x); kept.append(x["id"]); changed = True
            else:
                missing.append(x["id"]); stay.append(x)
        if a.write and changed:
            if go:
                pf = ROOT / "private/brain/facts" / f.name
                pd = (yaml.safe_load(pf.read_text()) if pf.exists() else None) or \
                    {"entity": d.get("entity", f.stem), "visibility": "internal", "facts": []}
                pd["facts"] = (pd.get("facts") or []) + [{**x} for x in go]
                pf.write_text(yaml.safe_dump(pd, **DUMP))
            d["facts"] = stay
            rewrite(f, d, [order[id(x)] for x in stay])
    for name in ("strong", "weak"):
        p = ROOT / f"brain/links/{name}.yaml"
        ls = yaml.safe_load(p.read_text()) or []
        hit = False
        for l in ls:
            key = f"{name}:{l.get('from')}|{l.get('type')}|{l.get('to')}"
            settled = l.get("source") == MASK and key in cmap["links"]   # mapped mask: never unmask `source`
            rest = {k: v for k, v in l.items() if k != "source"} if settled else l
            if any(closed_refs(s) for s in _strings(rest)):
                orig = mask_record(rest)
                if settled:
                    l.update(rest)
                cmap["links"][key] = {**cmap["links"].get(key, {}), **orig}
                links += 1; hit = True
        if a.write and hit:
            rewrite(p, ls, list(range(len(ls))))
    print(f"facts: {len(moved)} MOVE, {len(kept)} KEEP, {len(missing)} without decision; links masked: {links}")
    if missing:
        print("  no decision: " + ", ".join(missing[:20]) + (" …" if len(missing) > 20 else ""))
        if a.write:
            sys.exit("refusing to write: every fact with a closed reference needs a reviewed decision")
    if a.write:
        write_map(cmap, MAP)


def _strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from _strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from _strings(v)
    elif isinstance(o, str):
        yield o


if __name__ == "__main__":
    main()
