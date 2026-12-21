#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""check_properties — typed properties of applications, courses and studies (ADR-0017).

    python3 tools/check_properties.py     # validate brain/properties.tsv and brain/completeness.tsv; exit 1 on errors

Also run from `tools/check.py --schema`. Allowed properties per type come from the tables in rules/schema-by-type.md.
"""
import csv, re, sys
from pathlib import Path
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_visibility import leaks_in  # noqa: E402
from closed_sources import Closed  # noqa: E402
from gen_views import has_card  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROP_HEADER = ["fact_id", "entity", "schema_type", "property", "value", "unit", "scope", "as_of", "event_date", "date_precision",
               "source", "claim_status", "value_state", "role", "group", "char_start", "char_end", "visibility", "basis"]
COMP_HEADER = ["row_type", "schema_type", "entity", "property", "numerator", "denominator", "property_rows"]
TYPES = ("application", "course", "study")
GENERAL = {"event_date", "observation_date", "revision_date", "version"}
MONEY = {"price", "grant_amount"}
VALUE_STATES = {"present", "explicit_missing", "unspecified"}
CLAIM_STATUS = {"proven", "stated", "open", "refuted"}
PRECISION = {"", "day", "month", "year"}
SOURCE = re.compile(r"^(sources|ext)/[^\s:]+:\d+$")
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
UNIVERSAL = {"application": ["application_id", "filing_date", "application_stage"],
             "course": ["course_stage", "module_count", "lesson_count"], "study": ["study_stage"]}


def allowed_properties(root=ROOT):
    """rules/schema-by-type.md: `### <type>` sections, first column of each table row."""
    out, cur = {}, None
    for line in (root / "rules/schema-by-type.md").read_text().splitlines():
        m = re.match(r"###\s+(\w+)\s*$", line)
        if m:
            cur = m.group(1)
            continue
        if line.startswith("#"):
            cur = None
        m = re.match(r"\|\s*`(\w+)`\s*\|", line)
        if m and cur in TYPES:
            out.setdefault(cur, set()).add(m.group(1))
    return out


def read_tsv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    return rows[0] if rows else [], rows[1:]


def load_facts(root):
    ents = {e["id"]: e for e in yaml.safe_load((root / "brain/entities.yaml").read_text()) or []}
    facts = {}
    for f in sorted((root / "brain/facts").glob("*.yaml")):
        d = yaml.safe_load(f.read_text()) or {}
        eid = d.get("entity", f.stem)
        for x in d.get("facts") or []:
            facts[x.get("id")] = (x, d, eid, ents.get(eid))
    return ents, facts


def check(root=ROOT):
    err = []
    root = Path(root)
    allowed = allowed_properties(root)
    for t in TYPES:
        if not allowed.get(t):
            err.append(f"rules/schema-by-type.md: no property table for {t}")
    closed = Closed(root)
    ents, facts = load_facts(root)
    pp, cp = root / "brain/properties.tsv", root / "brain/completeness.tsv"
    if not pp.exists() or not cp.exists():
        return [f"{p.name} is missing" for p in (pp, cp) if not p.exists()]
    head, rows = read_tsv(pp)
    if head != PROP_HEADER:
        err.append(f"properties.tsv: header must be exactly {PROP_HEADER}")
        return err
    seen = set()
    published = []
    for n, r in enumerate(rows, 2):
        where = f"properties.tsv:{n}"
        if len(r) != len(PROP_HEADER):
            err.append(f"{where}: {len(r)} columns, expected {len(PROP_HEADER)}")
            continue
        x = dict(zip(PROP_HEADER, r))
        key = tuple(r)
        if key in seen:
            err.append(f"{where}: duplicate row")
        seen.add(key)
        t, prop = x["schema_type"], x["property"]
        if t not in TYPES:
            err.append(f"{where}: schema_type {t!r} not in {list(TYPES)}")
        elif prop not in allowed.get(t, set()) | GENERAL:
            err.append(f"{where}: property {prop!r} is not allowed for {t} (rules/schema-by-type.md)")
        if prop in MONEY:
            err.append(f"{where}: money property {prop!r} is not published (ADR-0017)")
        if x["basis"] == "claim_only":
            err.append(f"{where}: basis claim_only never goes out")
        elif x["basis"] != "public_pointer":
            err.append(f"{where}: basis {x['basis']!r} (only public_pointer)")
        if x["visibility"] != "public_citable":
            err.append(f"{where}: visibility {x['visibility']!r} (only public_citable)")
        if x["value_state"] not in VALUE_STATES:
            err.append(f"{where}: value_state {x['value_state']!r} not in {sorted(VALUE_STATES)}")
        if x["claim_status"] not in CLAIM_STATUS:
            err.append(f"{where}: claim_status {x['claim_status']!r}")
        if x["role"] not in ("", "historical"):
            err.append(f"{where}: role {x['role']!r} (only empty or historical)")
        if x["date_precision"] not in PRECISION:
            err.append(f"{where}: date_precision {x['date_precision']!r}")
        for k in ("as_of", "event_date"):
            if x[k] and not DATE.match(x[k]):
                err.append(f"{where}: {k} {x[k]!r} is not a date")
        if not x["value"] and x["value_state"] == "present":
            err.append(f"{where}: empty value with value_state present")
        if not SOURCE.match(x["source"]):
            err.append(f"{where}: source {x['source']!r} is not a public sources/…:N or ext/…:N locator")
        elif closed.configured and closed.refs(x["source"]):
            err.append(f"{where}: source {x['source']!r} is a closed reference")
        for name, hit in leaks_in(" ".join([x["value"], x["unit"], x["scope"]])):
            err.append(f"{where}: V4 {name} pattern in value/unit/scope")
        fid = x["fact_id"]
        if fid not in facts:
            err.append(f"{where}: fact {fid!r} does not exist")
            continue
        f, d, eid, ent = facts[fid]
        if x["entity"] != eid:
            err.append(f"{where}: entity {x['entity']!r} is not the owner of {fid} ({eid})")
        if not has_card(ent, d, f):
            err.append(f"{where}: fact {fid} is not public")
        if f.get("external") not in ("ok", "caveat"):
            err.append(f"{where}: fact {fid} has external {f.get('external')!r} (only ok|caveat)")
        if x["claim_status"] != f.get("status"):
            err.append(f"{where}: claim_status {x['claim_status']!r} differs from the fact ({f.get('status')})")
        try:
            s, e = int(x["char_start"]), int(x["char_end"])
            if not 1 <= s <= e <= len(f.get("claim", "")):
                err.append(f"{where}: char_start/char_end {s}-{e} outside the claim of {fid} ({len(f.get('claim', ''))} chars)")
        except ValueError:
            err.append(f"{where}: char_start/char_end must be integers")
        published.append(x)
    # completeness: header, shape, and equality with the figures recomputed from the published rows
    head, crows = read_tsv(cp)
    if head != COMP_HEADER:
        err.append(f"completeness.tsv: header must be exactly {COMP_HEADER}")
        return err
    have = {}
    for n, r in enumerate(crows, 2):
        if len(r) != len(COMP_HEADER):
            err.append(f"completeness.tsv:{n}: {len(r)} columns, expected {len(COMP_HEADER)}")
            continue
        c = dict(zip(COMP_HEADER, r))
        if c["row_type"] not in ("type", "type_property", "entity_property"):
            err.append(f"completeness.tsv:{n}: row_type {c['row_type']!r}")
        if c["schema_type"] not in TYPES:
            err.append(f"completeness.tsv:{n}: schema_type {c['schema_type']!r}")
        if c["property"] in MONEY:
            err.append(f"completeness.tsv:{n}: money property {c['property']!r}")
        try:
            vals = tuple(int(c[k]) for k in ("numerator", "denominator", "property_rows"))
        except ValueError:
            err.append(f"completeness.tsv:{n}: counts must be integers")
            continue
        if not 0 <= vals[0] <= vals[1]:
            err.append(f"completeness.tsv:{n}: numerator {vals[0]} > denominator {vals[1]}")
        have[(c["row_type"], c["schema_type"], c["entity"], c["property"])] = vals
    pub = {}
    nrows = {}
    for x in published:
        k = (x["schema_type"], x["entity"], x["property"])
        nrows[k] = nrows.get(k, 0) + 1
        if x["claim_status"] in ("proven", "stated") and x["value_state"] == "present" and x["role"] != "historical":
            pub[k] = 1
    for (row_type, t, e, p), (num, den, cnt) in have.items():
        if row_type == "entity_property":
            if p not in UNIVERSAL.get(t, []):
                err.append(f"completeness.tsv: {t}/{e}/{p} is not a property that applies to every entity of the type")
            elif (num, den, cnt) != (pub.get((t, e, p), 0), 1, nrows.get((t, e, p), 0)):
                err.append(f"completeness.tsv: {t}/{e}/{p} = {num}/{den} ({cnt} rows) differs from the published rows")
    for t in TYPES:
        ent_rows = [(k, v) for k, v in have.items() if k[0] == "entity_property" and k[1] == t]
        sums = [sum(v[i] for _, v in ent_rows) for i in range(3)]
        if have.get(("type", t, "", "")) != tuple(sums):
            err.append(f"completeness.tsv: type row of {t} is not the sum of its entity rows ({tuple(sums)})")
        for p in {k[3] for k, _ in ent_rows}:
            s = [sum(v[i] for k, v in ent_rows if k[3] == p) for i in range(3)]
            if have.get(("type_property", t, "", p)) != tuple(s):
                err.append(f"completeness.tsv: type_property {t}/{p} is not the sum of its entity rows ({tuple(s)})")
    for k in {(x["schema_type"], x["entity"], x["property"]) for x in published}:
        if k[2] in UNIVERSAL.get(k[0], []) and ("entity_property", *k) not in have:
            err.append(f"completeness.tsv: missing row for {k[0]}/{k[1]}/{k[2]}")
    return err


def main():
    err = check()
    print(f"properties: {len(err)} errors")
    for e in err[:60]:
        print("  ERROR", e)
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(main())
