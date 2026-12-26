# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Validation and aliases for the ADR-0010 fact schema."""
import re

from verify_freshness import REVIEW_DAYS, iso_day

SCHEMA_VERSION = "2.1"
PROVENANCE_KEYS = ("author", "publisher", "archive")
FACT_ID = re.compile(r"[a-z0-9][a-z0-9.-]*\.[a-z0-9][a-z0-9.-]*")


def valid_period(value):
    """Validate at the supplied precision without changing the stored date."""
    text = str(value)
    if not re.fullmatch(r"[0-9]{4}(?:-[0-9]{2}){0,2}", text):
        return False
    return iso_day(text + "-01" * (2 - text.count("-"))) is not None


def valid_predecessor(value):
    """An alias is checked against the live target separately in fact_aliases."""
    if not isinstance(value, str):
        return False
    key, separator, period = value.partition("@")
    return bool(FACT_ID.fullmatch(key)) and (not separator or valid_period(period))


def fact_errors(fact, *, public, strict):
    errors = []
    if "as_of" in fact and not valid_period(fact["as_of"]):
        errors.append("as_of must be a calendar year, month or day")
    if fact.get("supersedes") is not None and not valid_predecessor(fact["supersedes"]):
        errors.append("supersedes must be a retired fact ID or id@as_of")
    for key in ("last_verified_at", "checked"):
        if key in fact and (strict or key != "checked") and iso_day(fact[key]) is None:
            errors.append(f"{key} must be an ISO calendar date")
    if {"last_verified_at", "checked"} <= fact.keys() and str(fact["last_verified_at"]) != str(fact["checked"]):
        errors.append("checked and last_verified_at disagree")
    if "review_policy" in fact and str(fact["review_policy"]) not in REVIEW_DAYS:
        errors.append("review_policy must be status, publication or historical")
    if {"review_status", "next_review_at"} & fact.keys():
        errors.append("review_status and next_review_at are generated")
    if strict and not FACT_ID.fullmatch(str(fact.get("id"))):
        errors.append("id must be a qualified fact ID")
    provenance = fact.get("provenance")
    if "provenance" in fact or (public and fact.get("status") == "stated"):
        if (not isinstance(provenance, dict) or set(provenance) != set(PROVENANCE_KEYS)
                or any(not isinstance(v, str) or not v.strip() or "\n" in v or "\r" in v
                       for v in provenance.values())):
            errors.append("provenance requires single-line author, publisher and archive strings")
    return errors


def fact_aliases(rows, facts, *, omitted_ids=()):
    """Validate direct rename edges and resolve every historic ID to its live target."""
    aliases, errors = {}, []
    for row in rows:
        old, target = row.get("id"), row.get("superseded_by")
        if not all(isinstance(i, str) and FACT_ID.fullmatch(i) for i in (old, target)):
            errors.append("fact alias needs qualified id and superseded_by")
        elif old in facts or old in omitted_ids or old in aliases:
            errors.append(f"retired fact ID reused: {old}")
        else:
            aliases[old] = target
    resolved = {}
    for old, target in aliases.items():
        seen = {old}
        while target in aliases and target not in seen:
            seen.add(target)
            target = aliases[target]
        # A known record without a public card has no exportable aliases.
        if target in omitted_ids:
            continue
        if target not in facts:
            errors.append(f"alias {old} is cyclic or has no live target")
        elif aliases[old] == target and facts[target].get("supersedes") != old:
            errors.append(f"fact alias {old} needs matching supersedes on target")
        else:
            resolved[old] = target
    for id_, fact in facts.items():
        old = fact.get("supersedes")
        if isinstance(old, str) and FACT_ID.fullmatch(old) and aliases.get(old) != id_:
            errors.append(f"{id_}: supersedes {old} requires a matching fact alias")
    return resolved, errors

def provenance_coverage(facts):
    """Count disclosed source metadata separately from unknown labels."""
    rows = [x.get("provenance") or {} for x in facts if x["status"] == "stated"]
    result = {"stated": len(rows)}
    for key in PROVENANCE_KEYS:
        values = [str(row.get(key) or "").strip().casefold() for row in rows]
        missing = values.count("")
        unknown = sum(v in {"unknown", "source held in a closed asrp repository"} for v in values)
        result[key] = {"missing": missing, "unknown": unknown, "reported": len(rows) - missing - unknown}
    return result
