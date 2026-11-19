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
    cur = None
    for line in um.splitlines():
        # "file.md:11-17,22,25" lists
        for m in re.finditer(r"([\w\-]+\.md):([\d,\-– ]+)", line):
            cur = m.group(1)
            for part in re.split(r"[, ]+", m.group(2)):
                r = re.match(r"(\d+)(?:[-–](\d+))?$", part)
                if r:
                    for n in range(int(r.group(1)), int(r.group(2) or r.group(1)) + 1):
                        seen.add((cur, n))
        hdr = re.search(r"([\w\-]+\.md)", line)
        if hdr and not re.search(r"\.md:\d", line):
            cur = hdr.group(1)
        # "(L24)" or "L24-30" refer to the last named file (default repositories.md)
        for m in re.finditer(r"\bL(\d+)(?:[-–](\d+))?\b", line):
            for n in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1):
                seen.add((cur or "repositories.md", n))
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
        lines = p.read_text().splitlines()
        for i, line in enumerate(lines, 1):
            s = line.strip()
            row = s.startswith("|") and not re.fullmatch(r"\|[\s:\-|]+\|?", s)
            if row and i < len(lines) and re.fullmatch(r"\|[\s:\-|]+\|?", lines[i].strip()):
                row = False  # header row (next line is the separator)
            if re.match(r"- \*\*(Что здесь|Ключ|Первичный источник|Связанные реестры)", s):
                continue  # standard registry preamble — moves to schema/views, not facts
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
