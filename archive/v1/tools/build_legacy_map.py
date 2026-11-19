#!/usr/bin/env python3
"""Keeps links to the previous README's section anchors working, invisibly.

    python3 tools/build_legacy_map.py

The previous README used long bilingual heading anchors (for example
`#-paths-to-money--пути-к-деньгам`). Other pages and repositories may still link to them, so
each of those anchors is kept as an empty `<a name="…">` placed directly above the README
section that now covers the same topic. Nothing is rendered; the README itself does not refer
to its earlier layout. The anchor lines are generated (marker `<!-- legacy-anchors -->`); do
not edit them by hand.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inventory import inventory  # noqa: E402

ARCHIVE = "archive/README_2026-11-19_pre-marketing-update.md"
MARK = "<!-- legacy-anchors -->"
# (first line, last line) of the archived README -> heading of the README.md section that covers it
RANGES = [
    (1, 35, "## At a glance"), (36, 52, "## Quick navigation"), (53, 105, "## Architecture"),
    (106, 129, "## Navigation"), (130, 164, "## Materials layer"), (165, 182, "### Submodule passport standard"),
    (183, 201, "## Governance and open questions"), (202, 249, "## Structure"), (250, 270, "## Security"),
    (271, 282, "## Maintenance"), (283, 296, "## ASRP Ecosystem"), (297, 308, "## Contact"),
    (309, 328, "## Disclaimer"), (329, 400, "## Navigation index"),
]


def main():
    heads = inventory(open(ARCHIVE, encoding="utf-8").read())["headings"]
    by_section = {}
    for h in heads:
        for a, b, sec in RANGES:
            if a <= h["line"] <= b:
                by_section.setdefault(sec, []).append(h["anchor"])
    lines = [ln for ln in open("README.md", encoding="utf-8").read().split("\n") if not ln.startswith(MARK)]
    out, placed = [], set()
    for ln in lines:
        if ln in by_section and ln not in placed:
            placed.add(ln)
            out.append(MARK + "".join('<a name="%s"></a>' % a for a in by_section[ln]))
        out.append(ln)
    missing = set(by_section) - placed
    if missing:
        raise SystemExit("README.md has no section for: %s" % sorted(missing))
    open("README.md", "w", encoding="utf-8").write("\n".join(out))
    print("README.md: %d legacy anchors kept above %d sections" % (sum(len(v) for v in by_section.values()), len(placed)))


if __name__ == "__main__":
    main()
