#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Merge migration/gap-fill staging dirs into the brain.

    python3 tools/merge_staging.py ~/.cache/asrp-memory-v2/migrate/M1 [...more dirs] [--write]

Staging layout (see migrate BRIEF): brain/facts/<id>.yaml, new-entities.yaml, links.yaml, unmapped.md.
- new entities: added if id is new; if id exists, empty fields are filled, aliases unioned;
- facts: appended to brain/facts/<entity>.yaml; same fact id with a different claim → kept, suffixed, and reported
  as CONFLICT (a verifier resolves it); identical duplicates dropped;
- strong links: deduplicated on (from, type, to);
- unmapped.md files are concatenated into tools/coverage/unmapped-<dir>.md (loss audit trail).
Facts/links pointing at unknown entity ids are reported (and still written — check.py flags them).
"""
import argparse, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def ld(p):
    return (yaml.safe_load(p.read_text()) if p.exists() else None)


def dump(p, data, head=""):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(head + yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=120))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dirs", nargs="+"); ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    ents = {e["id"]: e for e in ld(ROOT / "brain/entities.yaml") or []}
    links = ld(ROOT / "brain/links/strong.yaml") or []
    lkeys = {(l["from"], l.get("type"), l["to"]) for l in links}
    stats, conflicts, unknown = {"ent_new": 0, "ent_upd": 0, "facts": 0, "dup": 0, "links": 0}, [], set()
    facts_out = {}
    weak_new = []
    for d in map(Path, a.dirs):
        d = d.expanduser()
        for e in ld(d / "new-entities.yaml") or []:
            if not isinstance(e, dict) or "id" not in e:
                continue
            cur = ents.get(e["id"])
            if cur is None:
                ents[e["id"]] = e; stats["ent_new"] += 1
            else:
                for k, v in e.items():
                    if k == "aliases":
                        cur["aliases"] = sorted(set(cur.get("aliases") or []) | set(v or []))
                    elif cur.get(k) in (None, [], {}, "unknown") and v not in (None, [], {}):
                        cur[k] = v
                stats["ent_upd"] += 1
        for f in sorted((d / "facts").glob("*.yaml")):
            doc = ld(f) or {}
            eid = doc.get("entity", f.stem)
            if eid not in facts_out:
                cur = ld(ROOT / "brain/facts" / f"{eid}.yaml") or {"entity": eid, "facts": []}
                facts_out[eid] = cur
            have = {x["id"]: x for x in facts_out[eid]["facts"] if isinstance(x, dict) and "id" in x}
            for x in doc.get("facts") or []:
                if not isinstance(x, dict):
                    continue
                x.setdefault("id", f"{eid}.f{len(have) + 1}")
                old = have.get(x["id"])
                if old is not None:
                    if str(old.get("claim")).strip() == str(x.get("claim")).strip():
                        stats["dup"] += 1; continue
                    conflicts.append((eid, x["id"], old.get("origin"), x.get("origin")))
                    x["id"] = f"{x['id']}~{d.name}"
                facts_out[eid]["facts"].append(x); have[x["id"]] = x; stats["facts"] += 1
        for l in ld(d / "links.yaml") or []:
            if not isinstance(l, dict) or "from" not in l:
                continue
            k = (l["from"], l.get("type"), l["to"])
            if k not in lkeys:
                links.append(l); lkeys.add(k); stats["links"] += 1
        wp = ROOT / "brain/links/weak.yaml"
        for l in ld(d / "weak.yaml") or []:
            if isinstance(l, dict) and "from" in l:
                weak_new.append(l); stats["weak"] = stats.get("weak", 0) + 1
        pr = d / "proposals.md"
        if pr.exists() and a.write:
            (ROOT / "owner/proposals").mkdir(exist_ok=True)
            (ROOT / "owner/proposals" / f"{d.name}.md").write_text(pr.read_text())
        um = d / "unmapped.md"
        if um.exists() and a.write:
            (ROOT / "tools/coverage").mkdir(exist_ok=True)
            (ROOT / "tools/coverage" / f"unmapped-{d.name}.md").write_text(um.read_text())
    for eid in facts_out:
        if eid not in ents:
            unknown.add(eid)
    for l in links:
        for k in ("from", "to"):
            if l[k] not in ents:
                unknown.add(l[k])
    print(stats, "conflicts:", len(conflicts), "unknown ids:", len(unknown))
    for c in conflicts[:30]:
        print("  CONFLICT", *c)
    if unknown:
        print("  unknown:", ", ".join(sorted(unknown)[:40]))
    if a.write:
        dump(ROOT / "brain/entities.yaml", sorted(ents.values(), key=lambda r: r["id"]),
             "# Neurons of the ASRP brain (schema: rules/schema.md §1).\n")
        for eid, doc in facts_out.items():
            dump(ROOT / "brain/facts" / f"{eid}.yaml", doc)
        dump(ROOT / "brain/links/strong.yaml", links, "# Strong synapses — curated canon (rules/schema.md §3).\n")
        if weak_new:
            wp = ROOT / "brain/links/weak.yaml"
            old = ld(wp) or []
            keys = {(l["from"], l["to"], l.get("kind")) for l in old}
            old += [l for l in weak_new if (l["from"], l["to"], l.get("kind")) not in keys]
            dump(wp, old, "# Weak synapses — hypotheses, never facts (rules/schema.md §4). Weights: tools/learn.py.\n")
        if conflicts:
            with (ROOT / "tools/coverage/conflicts.tsv").open("a") as fh:
                for c in conflicts:
                    fh.write("\t".join(map(str, c)) + "\n")


if __name__ == "__main__":
    sys.exit(main())
