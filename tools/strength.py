#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Features of a series and the ASRP strength rating, after GRADE (ADR-0019 D2; standard 1.5, K34).

  python3 tools/strength.py                 # check `features:` of brain/evidence.yaml and the ratings in the journal
  python3 tools/strength.py --sha KEY       # `revision` for the journal event `rated`, KEY is <series>/<outcome>

Two people or agents rate; this file only checks the form and the ceilings. A rating never changes status, external,
E-level or rank.
"""
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evolution  # noqa: E402
import release_diff  # noqa: E402
from migrate_vnext import digest  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
KEY = re.compile(r"([a-z0-9][a-z0-9-]*)/([a-z0-9][a-z0-9-]*)")
YES = ("yes", "no", "not_reported")
LISTS = {
    "design": ("rct", "nonrandomised-experiment", "cohort", "case-control", "case-series", "case", "observational", "simulation",
               "literature-review", "expert-opinion", "theoretical", "n/a", "not_reported"),
    "control": YES,
    "randomised": YES,
    "blinding": ("none", "participants", "assessors", "both", "broken", "not_reported"),
    "registration": ("before_data", "after_start", "after_data", "none", "not_reported"),
    "primary_outcome": ("as_registered", "changed", "not_measured", "not_registered", "not_reported"),
    "interests": ("independent", "authors_test_own_system", "funded_by_interested", "not_reported"),
}
REGISTERED = ("before_data", "after_start", "after_data")


def filled(value):
    return isinstance(value, str) and bool(value.strip())


def word(value):
    """yes and no are booleans for a YAML 1.1 reader; the two readers of this repository must agree."""
    return {True: "yes", False: "no"}[value] if isinstance(value, bool) else value


def feature_errors(features):
    """K34. `features`: {<series>/<outcome>: row}."""
    if not isinstance(features, dict):
        return ["features must map <series>/<outcome> to its features"]
    out = []
    for key, row in features.items():
        if not KEY.fullmatch(str(key)):
            out.append(f"{key}: expected <series>/<outcome>")
        elif not isinstance(row, dict) or set(row) != {"outcome", "claims", "sample", *LISTS}:
            out.append(f"{key}: fields: outcome, claims, sample, {', '.join(LISTS)}" + ("; replication is read from the journal" if isinstance(row, dict) and "replication" in row else ""))
        else:
            out += [f"{key}: {m}" for m in row_errors(row)]
    return out


def row_errors(row):
    out = []
    o = row["outcome"]
    if not (isinstance(o, dict) and set(o) == {"en", "ru"} and all(map(filled, o.values()))):
        out.append("outcome needs its definition in en and ru")
    if not (isinstance(row["claims"], list) and row["claims"] and all(map(filled, row["claims"])) and len(set(row["claims"])) == len(row["claims"])):
        out.append("claims: ids of the effect claims this outcome covers")
    for name in ("sample", *LISTS):
        f = row[name]
        if not isinstance(f, dict) or not filled(f.get("source")):
            out.append(f"{name}: every value needs a source")
            continue
        own = {"sample": {"unit", "planned"}, "registration": {"url", "data_collection_start"}}.get(name, set())
        if set(f) - {"value", "source"} - own:
            out.append(f"{name}: unknown fields {sorted(map(str, set(f) - {'value', 'source'} - own))}")
        value = word(f.get("value"))
        if name == "sample":
            if value != "not_reported" and not (type(value) is int and value > 0 and filled(f.get("unit"))):
                out.append("sample: a whole number and its unit, or not_reported")
            if word(f.get("planned")) not in YES:
                out.append("sample: planned must be yes, no or not_reported")
        elif not isinstance(value, str) or value not in LISTS[name]:
            out.append(f"{name}: one of {', '.join(LISTS[name])}")
        elif name == "registration" and value in REGISTERED and not (
                re.match(r"https://\S+$", str(f.get("url"))) and (f.get("data_collection_start") == "not_reported" or is_day(f.get("data_collection_start")))):
            out.append("registration: url and data_collection_start (a date or not_reported)")
        elif name == "registration" and value == "before_data" and f["data_collection_start"] == "not_reported":
            out.append("registration: before_data needs the date data collection started")
    return out


def is_day(value):
    try:
        return bool(evolution.day(str(value)))
    except ValueError:
        return False


def ceiling(row, repeated):
    """The highest grade ASRP allows. Stricter than GRADE."""
    get = lambda name: word(row[name]["value"])
    if get("interests") == "authors_test_own_system" and (get("control") != "yes" or get("blinding") == "broken"):
        return "very_low"  # an unreported control is no control
    return "high" if repeated else "moderate"


def above(grade, limit):
    return grade in evolution.GRADES and evolution.GRADES.index(grade) > evolution.GRADES.index(limit)


def repeated_claims(rows):
    """Claims with an independent repeat that still stands. Replication is read from the journal, never entered by hand."""
    gone = {e["target"] for e in rows if e["event"] == "corrected" and e.get("target")}
    return {e["claim"] for e in rows if e["event"] == "independent_replication" and e["id"] not in gone}


def errors(evidence, rows, facts):
    features = evidence.get("features") or {}
    out = feature_errors(features)
    if out:
        return out
    known = {s for f in evidence["families"].values() for s in f["series"]}
    out += [f"{k}: unknown series" for k in features if k.split("/")[0] not in known]
    out += [f"{k}: {c} is not a public fact" for k, row in features.items() for c in row["claims"] if c not in facts]
    owners = [c for row in features.values() for c in row["claims"]]
    out += [f"{c}: rated under two outcomes" for c in sorted({c for c in owners if owners.count(c) > 1})]
    by_claim, repeats, last = {"strength." + k.replace("/", "."): k for k in features}, repeated_claims(rows), {}
    for e in rows:
        if e["claim"].startswith("strength."):
            last.setdefault(e["claim"], []).append(e)
    for claim, events in last.items():
        key = by_claim.get(claim)
        if not key:
            out.append(f"journal: {claim} has no features")
            continue
        if events[-1]["revision"] != digest(features[key]["outcome"]):
            out.append(f"{key}: the definition of the outcome differs from the rated one; `revised` and a new rating are needed")
        gone = {e["target"] for e in events if e["event"] == "corrected"}
        rated = [e for e in events if e["event"] == "rated" and e["id"] not in gone]
        limit = ceiling(features[key], bool(repeats & set(features[key]["claims"])))
        if rated and above(rated[-1]["strength"], limit):
            out.append(f"{key}: rated {rated[-1]['strength']}, the ceiling is {limit}")
    return out


def check(root=ROOT):
    evidence = yaml.safe_load((Path(root) / "brain/evidence.yaml").read_text(encoding="utf-8"))
    return errors(evidence, evolution.journal(Path(root) / "brain/evidence-events.jsonl"), release_diff.tree_facts(root))


def main(argv):
    if len(argv) == 2 and argv[0] == "--sha":
        row = (yaml.safe_load((ROOT / "brain/evidence.yaml").read_text(encoding="utf-8")).get("features") or {}).get(argv[1])
        if not row:
            print(f"{argv[1]}: no features", file=sys.stderr)
            return 2
        print("revision", digest(row["outcome"]))
        return 0
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    errs = check()
    for e in errs:
        print("ERROR", e)
    print(f"strength: {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
