#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Build rules/link-label-map.yaml — every link label used in imported study graphs → closed vocabulary.

    python3 tools/build_label_map.py           # rewrite the map
    python3 tools/build_label_map.py --check   # exit 1 if the map is stale or a label is unmapped

Input: graph/asrp-activity_kumu.json (connections[].type). Output targets (rules/schema.md §3–§4):
  strong:<type>   a strong synapse type (closed list, schema §3)
  weak:<kind>     a weak synapse kind (hypothesis only, schema §4)
  drop            catalogue metadata, not a relation between things (e.g. `rated`, `in-theme`)
`reverse: true` means the label points the other way (e.g. `supported-by` → `supports` with from/to swapped).
Rules are ordered; the first match wins. A label no rule matches maps to weak:semantic with `rule: fallback`,
so nothing is promoted to the canon by accident. ADR-0006 D3.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "graph" / "asrp-activity_kumu.json"
OUT = ROOT / "rules" / "link-label-map.yaml"

# (regex on the normalised base label, target, reverse)
RULES: list[tuple[str, str, bool]] = [
    # catalogue metadata
    (r"^(rated|in theme|has literature theme|member of cluster|sub cluster of|rates evidence as|flags|labels|"
     r"scored into|scored with|must state|roadmap|phase 4 target|first read.*|has track|has stage|has setting|"
     r"lacks|does not (engage|reference)|counting error in|mirror of unreadable)$", "drop", False),
    # evidence relations (ADR-0006 D3)
    (r"^(supported by|partially supported by)$", "strong:supports", True),
    (r"^(supports|partially supports|weakly supports|evidences|has evidence of|uses as evidence|"
     r"argument for|consistent with|validates|confirmed|confidence anchor.*|central claim of|evidenced by)$",
     "strong:supports", False),
    (r"^(contradicted by|challenged by)$", "strong:undermines", True),
    (r"^(challenges|challenges physics of|contradicts physics of|counter|undermines|disputes reading of|"
     r"publicly disputed|dismisses)$", "strong:undermines", False),
    (r"^(contradicts|conflicts with|in tension with|explicit disagreement with|disagreement with.*|"
     r"methodological prior disagreement|parallel skeptical position)$", "strong:contradicts", False),
    (r"^(qualifies|caveats|constrained by|applies under|precondition of|corrects attribution to|"
     r"also corrects attribution to|applies to as (failed validation|partial failure)|applies to with error mode.*)$",
     "strong:qualifies", False),
    (r"^(replicates|reproduced|accepted after replication)$", "strong:replicates", False),
    (r"^(motivates|grey lit precursor of|precedent for|communicated .*core hypothesis|claimed source of|"
     r"named as origin of|substrate for)$", "strong:hypothesis_source", False),
    # dependency / lineage
    (r"^(built on|leans on|draws on|stands on|founded on|scientific base|formal backbone for|"
     r"mathematical basis of|provides formalism for|provides theoretical context for|theoretical reference of|"
     r"framing for|framed by|underlies|anchors.*|derived from|mechanism behind)$", "strong:built_on", False),
    (r"^(grew out of|spinoff from|legacy of|extends by lineage|lineage of|early methodology|recounted into)$",
     "strong:grew_out_of", False),
    (r"^(lineage)$", "weak:lineage", False),
    # citation and documents
    (r"^(cites|references|refers to|cited for|uses method from|uses tool from|method borrowed by|"
     r"synthesizes from|synthesised|co synthesised|same reference list as)$", "strong:cites", False),
    (r"^(cited from|cited in|sourced from|primary source for|documented by|described in|documented in|reported in)$",
     "strong:describes", True),
    (r"^(describes|documents|records|covers|about|concerns|discusses|examines|reviews|explains|states|claims|"
     r"restates|names|specifies|defines|describes output of|commented on|named in|record of|registration of|"
     r"government report of|observation program of|primary visual context)$", "strong:describes", False),
    (r"^(published in|published by|appeared in|offered in|publishes to|submitted to|published as|"
     r"journal version of|preprint of|version of)$", "strong:published_in", False),
    (r"^(publishes|published)$", "strong:published_in", True),
    # authorship and people
    (r"^(authored by|co authored|co author of)$", "strong:authored_by", False),
    (r"^(author of|authored|developed|conducted|ran|performed|led research|led|synthesised|built|originated)$",
     "strong:authored_by", True),
    (r"^(member of.*|employed at|works in|works on|affiliated with|enrolled in|consortium member of|"
     r"participated in|participates in|takes part in|took part in|speaker in|speaker at|engaged as|"
     r"collaborates with)$", "strong:member_of", False),
    (r"^(role|cto|chief ai engineer|founder.*|cto of|lead of|leads|operational lead of|biomedical (lead|research director)|"
     r"science director of|risk officer of|product officer of|former director of|chaired.*|chief editor.*|"
     r"expert correspondent.*|it specialist for|channel host of lectures.*|host of|founded|founds)$",
     "strong:role", False),
    # structure
    (r"^(part of|is sub session of|sub unit of|module of|declared (component|module) of|contains|"
     r"is a|subsidiary of|ai interpretation layer of|companion of|rule of|scope of)$", "strong:part_of", False),
    (r"^(applies|applies method|applies to|applies to as .*|applied in|operationalises|operationalised as|"
     r"uses|uses device|uses methodology.*|implements|models|instantiated by|used in)$", "strong:applies", False),
    (r"^(tests|tested in|investigates.*|investigated|investigated by.*|studies|explores|analysed|analysed in|"
     r"analyzed|checked)$", "strong:tests", False),
    (r"^(produces|produced|produces result|resulted in|would produce|grows|develops|predicts for)$",
     "strong:produces", False),
    (r"^(protects|ip anchor of)$", "strong:protects", False),
    (r"^(filed by|applicant of|submitted by .*|submission to authority)$", "strong:filed_by", False),
    (r"^(holds|holds and licenses|owns|licenses|held by|registers|registered at)$", "strong:holds", False),
    (r"^(operates|runs|operated by|hosts|hosted|hosted experiment)$", "strong:operates", False),
    (r"^(funds|funded by|incentivizes)$", "strong:funded_by", False),
    (r"^(applied to)$", "strong:applied_to", False),
    (r"^(promotes|used by campaign|announced)$", "strong:promotes", False),
    (r"^(teaches)$", "strong:teaches", False),
    (r"^(flows to|feeds|fuel supply chain)$", "strong:flows_to", False),
    (r"^(supersedes.*|succeeds)$", "strong:supersedes", False),
    (r"^(same as|same work as)$", "strong:same_as", False),
    (r"^(during|precedes|predates|founded in|died on|disappeared on|settled on|settles in)$", "strong:during", False),
    # weak kinds
    (r"^(shared person|employer overlap|consortium member employer overlap|claims employ.*|named as employer of|"
     r"claims to have worked on)$", "weak:shared-person", False),
    (r"^(shared term)$", "weak:shared-term", False),
    (r"^(shared date|cold war era topical adjacency)$", "weak:shared-date", False),
    (r"^(co mention)$", "weak:co-mention", False),
    (r"^(usage)$", "weak:usage", False),
    (r"^(semantic|related to.*|relevant to|context for|field context|contextualises|complements|sibling research|"
     r"structurally (parallels|maps to).*|methodological parallel.*|draws analogy to|parallel but disjoint|"
     r"overlapping corpus|paired with.*|shared event class different reading|.*topic shared with|"
     r"form side context for|pattern interpretation|civ anchor for)$", "weak:semantic", False),
]


def base(label: str) -> str:
    s = re.sub(r"\s*\(.*?\)\s*", " ", label).strip().lower()
    return re.sub(r"[\s_\-]+", " ", s).strip()


def build() -> dict:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    counts = collections.Counter(c.get("type") or "" for c in data["connections"])
    rows, by_target = [], collections.Counter()
    for label, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        b, hit = base(label), None
        for i, (rx, target, rev) in enumerate(RULES):
            if re.match(rx, b):
                hit = {"label": label, "n": n, "to": target, "reverse": rev, "rule": i}
                break
        if hit is None:
            hit = {"label": label, "n": n, "to": "weak:semantic", "reverse": False, "rule": "fallback"}
        rows.append(hit)
        by_target[hit["to"]] += n
    fallback = [r for r in rows if r["rule"] == "fallback"]
    return {
        "standard": "asrp-link-label-map/1.0",
        "source": "graph/asrp-activity_kumu.json",
        "generated_by": "tools/build_label_map.py",
        "summary": {"labels": len(rows), "connections": sum(counts.values()),
                    "fallback_labels": len(fallback), "fallback_connections": sum(r["n"] for r in fallback),
                    "by_target": dict(sorted(by_target.items(), key=lambda kv: -kv[1]))},
        "labels": rows,
    }


def dump(doc: dict) -> str:
    head = ("# GENERATED by tools/build_label_map.py — do not edit by hand; change RULES there.\n"
            "# Imported study-graph link labels → closed vocabulary (rules/schema.md §3–§4, ADR-0006 D3).\n")
    return head + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=120)


def main() -> int:
    text = dump(build())
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("link-label-map.yaml is stale — run python3 tools/build_label_map.py")
            return 1
        print("link-label-map.yaml up to date")
        return 0
    OUT.write_text(text, encoding="utf-8")
    s = yaml.safe_load(text)["summary"]
    print(json.dumps(s, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
