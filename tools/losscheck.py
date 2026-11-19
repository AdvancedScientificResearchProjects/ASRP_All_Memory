#!/usr/bin/env python3
"""losscheck — nothing from v1 may be lost (ADR-0005 D4/D6).

    python3 tools/losscheck.py [files...]   # default: all materials/*.md registries (from archive/ once moved)

A content line = a markdown table row (not header/separator) or a bullet with >= 40 chars.
It is covered if some fact/entity/link has `origin: v1:<file>:<line>` for it, or an unmapped-*.md in
coverage/ mentions `<file>:<line>` (or the line's leading id cell). Prints uncovered lines; exit 1 if any.
"""
import re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = ["identifiers", "partnerships-registry", "channels", "claims-ledger", "open-questions", "chronology",
           "glossary", "repositories"]


def origins():
    seen = set()
    for p in list((ROOT / "facts").glob("*.yaml")) + [ROOT / "entities.yaml", ROOT / "links/strong.yaml",
                                                      ROOT / "links/weak.yaml"]:
        if p.exists():
            for m in re.finditer(r"v1:([\w./\-]+?\.md):(\d+)(?:-(\d+))?", p.read_text()):
                a, b = int(m.group(2)), int(m.group(3) or m.group(2))
                for n in range(a, b + 1):
                    seen.add((Path(m.group(1)).name, n))
    um = "\n".join(p.read_text() for p in (ROOT / "coverage").glob("unmapped-*.md")) if (ROOT / "coverage").exists() else ""
    for m in re.finditer(r"([\w\-]+\.md):(\d+)(?:-(\d+))?", um):
        a, b = int(m.group(2)), int(m.group(3) or m.group(2))
        for n in range(a, b + 1):
            seen.add((m.group(1), n))
    return seen, um


def main():
    names = sys.argv[1:] or DEFAULT
    seen, um = origins()
    bad = total = 0
    for name in names:
        p = next((q for q in (ROOT / "materials" / f"{name}.md", ROOT / "archive/v1/materials" / f"{name}.md",
                              Path(name)) if q.exists()), None)
        if p is None:
            print("missing", name); continue
        miss = []
        for i, line in enumerate(p.read_text().splitlines(), 1):
            s = line.strip()
            row = s.startswith("|") and not re.fullmatch(r"\|[\s:\-|]+\|?", s)
            if row and i > 1 and re.search(r"\|\s*(#|slug|Entity|Claim|Работа|Партнёр)\s*\|", s):
                row = False  # header
            if not (row or (s.startswith(("- ", "* ")) and len(s) >= 40)):
                continue
            total += 1
            cell = re.sub(r"\W+", "", s.strip("|").split("|")[0])[:20]
            if (p.name, i) in seen or (cell and len(cell) >= 3 and f"`{cell}`" in um):
                continue
            miss.append((i, s[:120]))
        bad += len(miss)
        print(f"{p.name}: {len(miss)} uncovered")
        for i, s in miss[:15]:
            print(f"   {i}: {s}")
    print(f"TOTAL content lines {total}, uncovered {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
