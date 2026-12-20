#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""fold — merge a duplicate neuron into its canonical id (facts, links, aliases, homes move; old id → alias).

    python3 tools/fold.py OLD:CANON [OLD:CANON ...]

The old id stays findable: it is appended to the canonical neuron's `aliases` and `folded` lists, so
recall/check still resolve it. Logged to log.md by the caller.
"""
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def dump(p, d, head=""):
    p.write_text(head + yaml.safe_dump(d, allow_unicode=True, sort_keys=False, width=120))


def main(pairs):
    ents = yaml.safe_load((ROOT / "brain/entities.yaml").read_text())
    by = {e["id"]: e for e in ents}
    links = yaml.safe_load((ROOT / "brain/links/strong.yaml").read_text()) or []
    for pair in pairs:
        old, canon = pair.split(":")
        o, c = by.get(old), by.get(canon)
        if not o or not c:
            print("skip", pair); continue
        c["aliases"] = sorted(set(c.get("aliases") or []) | set(o.get("aliases") or []) | {old, str(o.get("name", ""))} - {""})
        c.setdefault("folded", []).append(old)
        for k in ("v1", "home"):
            if o.get(k) and o.get(k) != c.get(k):
                c.setdefault("v1_extra", []).append(o[k])
        for k, v in o.items():
            if c.get(k) in (None, [], {}, "unknown") and v not in (None, [], {}):
                c[k] = v
        fo, fc = ROOT / "brain/facts" / f"{old}.yaml", ROOT / "brain/facts" / f"{canon}.yaml"
        if fo.exists():
            do = yaml.safe_load(fo.read_text())
            dc = yaml.safe_load(fc.read_text()) if fc.exists() else {"entity": canon, "facts": []}
            have = {x["id"] for x in dc["facts"]}
            for x in do["facts"]:
                if x["id"].startswith(old + "."):
                    x["id"] = canon + x["id"][len(old):]
                while x["id"] in have:
                    x["id"] += "-b"
                have.add(x["id"]); dc["facts"].append(x)
            dump(fc, dc); fo.unlink()
        for l in links:
            for k in ("from", "to"):
                if l[k] == old:
                    l[k] = canon
        ents = [e for e in ents if e["id"] != old]; by.pop(old)
        print("folded", old, "→", canon)
    links = [l for l in links if not (l["type"] == "same_as" and l["from"] == l["to"])]
    seen, uniq = set(), []
    for l in links:
        k = (l["from"], l["type"], l["to"])
        if k not in seen:
            seen.add(k); uniq.append(l)
    wp = ROOT / "brain/links/weak.yaml"
    if wp.exists():
        fold_map = {pr.split(":")[0]: pr.split(":")[1] for pr in pairs}
        weak = yaml.safe_load(wp.read_text()) or []
        for l in weak:
            for k in ("from", "to"):
                l[k] = fold_map.get(l[k], l[k])
        weak = [l for l in weak if l["from"] != l["to"]]
        dump(wp, weak, "# Weak synapses — hypotheses, never facts (rules/schema.md §4). Weights: tools/learn.py.\n")
    dump(ROOT / "brain/entities.yaml", ents, "# Neurons of the ASRP brain (schema: rules/schema.md §1).\n")
    dump(ROOT / "brain/links/strong.yaml", uniq, "# Strong synapses — curated canon (rules/schema.md §3).\n")


if __name__ == "__main__":
    main(sys.argv[1:])
