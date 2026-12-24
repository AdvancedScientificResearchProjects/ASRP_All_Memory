#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Words a reader sees for the status of a fact, and how far its cited sources carry it.

    python3 tools/fact_support.py    # guard: the stored word `proven` is not shown as a status; prints counts

The stored status `proven` is a compatibility synonym of *documented* (owner decision 2026-12-21, ADR-0010 P4):
a document says so, not that the claim is true. Nothing here changes a stored status or a rank.

support() folds the existing verdicts of the edge journal (brain/vnext-edge-events.jsonl), whole-edge and per-thesis
(the copy brain/vnext holds whole-edge verdicts only, so it cannot be used for this). It never makes a verdict:
  supports        every thesis of the fact (or the whole claim) has a source that supports it
  partial         only some theses are supported, or support is partial; shown with "the rest not checked" when a cited
                  source or a thesis was not read
  not_supported   judged for every thesis on every cited source, support not found. Most such verdicts read an excerpt
                  ("not in excerpt"), so a reader sees "not found in the part that was read", not "does not support"
  not_applicable  the fact is about the register itself, there is no outside source to read
  unknown         anything else: not checked, or not checked in full
"""
import re
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vnext_events as events  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NOT_CHECKED = ("unknown", False)
READ = {"supports", "partial", "not_supported", "not_applicable"}
LABEL = {"en": {"proven": "documented", "stated": "stated", "open": "open", "refuted": "refuted"},
         "ru": {"proven": "задокументировано", "stated": "заявлено", "open": "открыто", "refuted": "опровергнуто"}}
SUPPORT = {"en": {"supports": "supports", "partial": "supports in part", "not_supported": "not found in the part that was read",
                  "not_applicable": "not applicable", "unknown": "not checked"},
           "ru": {"supports": "подтверждает", "partial": "подтверждает частично", "not_supported": "в прочитанной части не найдено",
                  "not_applicable": "не применимо", "unknown": "не проверено"}}
# A status label, not the ordinary word: "not proven", quotations and the key `proven` in explanations stay allowed.
W = r"(?:proven|доказано)\b"
SHOWN = [re.compile(p, re.I) for p in (
    rf"\b(?:status|статус)\**:\**\s*[`*]*{W}", rf"_\({W}", rf"\({W}\)", rf"\*\*{W}[^*]*\*\*",
    rf"^\s*(?:[-*]\s+)?{W}(?: \([^)]*\))?:",
    rf"\|\s*(?:\w+;\s*)*{W}[^|]*\|", rf"<(?:text|tspan)[^>]*>\s*{W}(?!\))")]
SURFACES = ("README.md", "README.ru.md", "START.md", "llms.txt", "docs/facts/*.md", "docs/data/memory.jsonld",
            "views/**/*.md", "pages/**/*.md", "docs/assets/visuals/*.svg")
# The register of contradictions quotes files as they were.
QUOTES = {"views/conflicts.md", "views/ru/conflicts.md"}


def words(result, lang="en") -> str:
    """Text for (support, checked in full)."""
    support, full = result
    rest = {"en": ", the rest not checked", "ru": ", остальное не проверено"}[lang]
    return SUPPORT[lang][support] + (rest if support == "partial" and not full else "")


def label(status, lang="en") -> str:
    return LABEL[lang].get(status, str(status))


def fold(rows, theses) -> tuple:
    """-> (support, checked in full). rows: {(slot, position): {thesis id or None: support}} of one fact, theses: its
    current thesis ids. A verdict `unknown`, or a thesis an edge does not name, is something nobody has read."""
    edges = list(rows.values())
    whole = [v[None] for v in edges if None in v]
    split = [v for v in edges if None not in v]
    if "supports" in whole:
        return "supports", True
    by = {t: {v[t] for v in split if t in v} for t in theses} if split else {}
    by = {t: s for t, s in by.items() if s != {"not_applicable"}}  # an editorial rule has no source to read
    if by and all("supports" in s for s in by.values()):
        return "supports", True
    every_edge_read = all(set(v.values()) & READ for v in edges)
    if "partial" in whole or any(s & {"supports", "partial"} for s in by.values()):
        return "partial", every_edge_read and all(s & READ for s in by.values())
    seen = set(whole) | {x for v in split for x in v.values()}
    if seen == {"not_applicable"}:
        return "not_applicable", True
    named = all(set(theses) <= set(v) for v in split)
    if named and "not_supported" in seen and seen <= {"not_supported", "not_applicable"}:
        return "not_supported", True
    return "unknown", False


def _load(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def load(root=ROOT) -> dict:
    """{fact id: (support, checked in full)}. Facts absent here have no edge in the copy: use .get(id, NOT_CHECKED)."""
    root = Path(root)
    copy, journal = root / events.COPY, root / events.JOURNAL
    if not copy.is_dir() or not journal.is_file():
        return {}
    index = events.edge_index([_load(p) for p in sorted(copy.glob("*.yaml"))], events.load_theses(root))
    state, _ = events.replay([r for _, r in events.parse(journal.read_bytes())[0]], index, events.load_aliases(root))
    rows = {}
    for (sid, slot, pos, thesis), v in state.items():
        rows.setdefault(sid, {}).setdefault((slot, pos), {})[thesis] = (
            "unknown" if v["support"] == "not_applicable" and v["availability"] != "available" else v["support"])
    out = {}
    for sid, st in index.items():
        edges = rows.get(sid, {})
        for slot, items in st["edges"].items():  # an edge without a verdict was not checked
            for pos, _ in items:
                edges.setdefault((slot, pos), {None: "unknown"})
        out[sid] = fold(edges, st["theses"])
    return out


def check(root=ROOT) -> list:
    """Errors: a reader surface that prints the stored word `proven` (or "доказано") as the status of a fact."""
    root, errs = Path(root), []
    for pattern in SURFACES:
        for p in sorted(root.glob(pattern)):
            name = p.relative_to(root).as_posix()
            if name in QUOTES:
                continue
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if any(r.search(line) for r in SHOWN):
                    errs.append(f"{name}:{n}: status shown as proven; readers see documented / задокументировано")
    return errs


if __name__ == "__main__":
    found = check()
    for e in found:
        print("ERROR", e)
    print("support:", dict(Counter(words(v) for v in load().values()).most_common()))
    print(f"fact_support: {len(found)} errors")
    sys.exit(1 if found else 0)
