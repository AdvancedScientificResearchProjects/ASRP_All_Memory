# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Check dated, finite partitions offline. Do not combine observations across dates."""
from collections import Counter
from datetime import date
from pathlib import Path
import re
import sys

import yaml

if __package__:
    from .verify_freshness import verified_at
else:
    from verify_freshness import verified_at

ROOT = Path(__file__).resolve().parents[1]
SCHOOL = "arcanum12th-education."
TOTAL = SCHOOL + "courses-catalog-15-courses-2026-12-21"
GROUPS = SCHOOL + "courses-catalog-groups"
FILINGS = "kazpatent.hub-7-applications-6-families"
WITHDRAWN = "kazpatent.pct-deemed-withdrawn-2026-05-12"


def read(path):
    return yaml.load((ROOT / path).read_text(encoding="utf-8"),
                     Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def load():
    facts = {}
    for path in sorted((ROOT / "brain/facts").glob("*.yaml")):
        for f in read(path)["facts"]:
            if f["id"] in facts:
                raise ValueError("duplicate " + f["id"])
            facts[f["id"]] = f
    return facts, read("rules/constraints.yaml")


def day(value):
    return date.fromisoformat(str(value))


def natural_pattern(pattern):
    # Forbid partial matches inside negative, signed or fractional counts.
    return pattern.replace(r"(\d+)", r"(?<![\w.+,−'’/-])(?<!\d\s)([0-9]+)(?!\w|[.,'’/]\d|\s+\d)")


def check(facts, rules):
    errors = []

    def equal(label, actual, expected):
        if actual != expected:
            errors.append(f"{label}: {actual!r} != {expected!r}")

    def extract(key, pattern):
        m = re.search(pattern, " ".join(facts[key]["claim"].split()))
        if not m:
            raise ValueError(f"{key}: review extraction rule {pattern}")
        return m.groups()

    def numbers(key, pattern):
        return tuple(map(int, extract(key, natural_pattern(pattern))))

    for key, f in facts.items():
        # Partial dates constrain the earliest possible day, not the end of the period.
        observed = str(f["as_of"])
        verified = verified_at(f)
        if verified and day(observed + {4: "-01-01", 7: "-01"}.get(len(observed), "")) > verified:
            errors.append(key + ": as_of after checked")
        # A grant can be compared only within the same application record.
        for start, end in (("filed", "granted"), ("founded", "event"),
                           ("role_start", "role_end")):
            if f.get(start) and f.get(end):
                a, b = day(f[start]), day(f[end])
                if a > b or (start == "filed" and a == b):
                    errors.append(f"{key}: {start} / {end} out of order")

    for key, patterns in rules["events"].items():
        first, last = [day(extract(key, p)[0]) for p in patterns]
        if not first < last <= day(facts[key]["as_of"]):
            errors.append(key + ": filing / stage / as_of out of order")

    national = set(rules["national"])
    listed = set(re.findall(r"\b20\d\d/\d{4}\.\d\b", facts[FILINGS]["claim"]))
    equal(FILINGS, listed, national)
    pct = extract(WITHDRAWN, r"^(PCT/KZ\d+/\d+)")[0]
    equal(WITHDRAWN, pct, rules["pct"])
    equal(FILINGS, extract(FILINGS, r"\((PCT/KZ\d+/\d+)\)")[0], pct)
    # The PCT and national art filings share a family. Withdrawal does not erase a filing.
    equal(FILINGS, numbers(FILINGS, r"(\d+) patent applications in (\d+) families .*?(\d+) national KZ .*?and (\d+) PCT"),
          (len(national) + 1, len(national), len(national), 1))
    equal(FILINGS, facts[FILINGS]["value"], len(national) + 1)
    equal("grant coverage", numbers("kazpatent.no-grant-documented",
          r"no grant for any of its (\d+) listed filings"), (facts[FILINGS]["value"],))

    total = "research-hub.registry-14-studies"
    public = "research-hub.registry-5-public-studies"
    families = "research-hub.registry-8-families"
    doi = "research-hub.registry-10-dois"
    n = sum(rules["studies_by_family"])
    equal(total, facts[total]["value"], n)
    equal(total, numbers(total, r"holds (\d+) study entries"), (n,))
    equal(families, facts[families]["value"], len(rules["studies_by_family"]))
    equal(families, numbers(families, r"into (\d+) families"), (facts[families]["value"],))
    equal(public, numbers(public, r"Of the (\d+) study entries .*? (\d+) are marked public .*? and (\d+) private"),
          (n, facts[public]["value"], rules["private_studies"]))
    equal(public, facts[public]["value"] + rules["private_studies"], facts[total]["value"])
    works, ids, own, preprints, outside = numbers(
        doi, r"lists (\d+) works, (\d+) of them with a DOI - (\d+) under .*? (\d+) OSF preprint and (\d+) with outside")
    equal(doi, (works, ids, facts[doi]["value"]),
          (ids + rules["works_without_doi"], own + preprints + outside, ids))

    equal("catalog pin", read("rules/public-ext-pins.yaml")["pins"]["ASRP_Courses_Catalog"],
          rules["catalog_pin"])
    stamp = rules["catalog_date"]
    suffix = ".public-catalog-entry-" + stamp
    cards = {k.removesuffix(suffix) for k in facts if k.endswith(suffix)}
    equal("sale cohort", cards, set(rules["courses"]))
    equal("sale/development overlap", cards.intersection(rules["development"]), set())
    groups = Counter(rules["development"].values())
    for slug, (shown, omitted, lessons, group) in rules["courses"].items():
        key = slug + suffix
        if key not in facts:
            continue
        groups[group] += 1
        equal(key, str(facts[key]["as_of"]), stamp)
        equal(key, extract(key, r"as on sale .*?\(group: ([^;]+);")[0], rules["groups"][group])
        # First programme only. Later text may quote a different date or a disputed count.
        modules, count = extract(key, r"\((\d+) modules?, (no lessons listed \(0\)|\d+ lessons?)\)")
        equal(key, (int(modules), int(re.search(r"\d+", count)[0])), (shown + omitted, lessons))
    for key in (TOTAL, GROUPS):
        equal(key, str(facts[key]["as_of"]), stamp)
    size = facts[TOTAL]["value"]
    equal("unique course count", len(cards.union(rules["development"])), size)
    equal(TOTAL, numbers(TOTAL, r"describes (\d+) courses: (\d+) on sale .*? and (\d+) in development"),
          (size, len(cards), len(rules["development"])))
    equal(GROUPS, numbers(GROUPS, r"groups the (\d+) courses"), (size,))
    equal(GROUPS, facts[GROUPS]["value"], len(groups))
    for group, count in groups.items():
        equal(GROUPS + "/" + group, numbers(GROUPS, re.escape(rules["groups"][group]) + r" (\d+)"), (count,))
    equal("sale + development = group total", sum(groups.values()), size)

    # Independent July crawl. Two course counts are in the site summary only.
    july = ".catalogue-card-2026-07-09"
    july_cards = {k.removesuffix(july) for k in facts if k.endswith(july)}
    equal("July card identities", july_cards, set(rules["july_cards"]))
    counts = [numbers(k + july, r"(\d+) lessons?\b")[0] for k in july_cards]
    site = SCHOOL + "site-course-cards-dream-tarot-artifacts"
    counts.append(numbers(site, r"lucid-dreams course (\d+) lessons")[0])
    summary = SCHOOL + "catalogue-lessons-62-of-14"
    for key in [site, summary, SCHOOL + "catalogue-14-courses", SCHOOL + "lessons-zero-8-of-14",
                *(slug + july for slug in july_cards)]:
        equal("July as_of " + key, str(facts[key]["as_of"]), "2026-07-09")
    counts.append(numbers(summary, r"and (\d+) each for artifacts, breathing-practices, extrasensory")[0])
    equal(summary, numbers(summary, r"The (\d+) public .*? showed (\d+) lessons in total"),
          (len(counts), sum(counts)))
    equal("July population", numbers(SCHOOL + "catalogue-14-courses", r"exactly (\d+) courses"), (len(counts),))
    equal("July distribution", numbers(SCHOOL + "lessons-zero-8-of-14",
          r"(\d+) of the (\d+) catalogue courses show lessonsCount 0; (\d+) show"),
          (counts.count(0), len(counts), len(counts) - counts.count(0)))
    return errors


if __name__ == "__main__":
    try:
        records, config = load()
        issues = check(records, config)
    except (KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
        sys.exit(f"Constraint input: {exc}")
    if issues:
        sys.exit("\n".join(issues))
    print(f"Constraints OK ({len(records)} facts)")
