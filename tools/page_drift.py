#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Pages that cite facts changed since a git ref — the list to re-read after fact edits.

  python3 tools/page_drift.py <git-ref>            # table: page · line · fact · changed fields
  python3 tools/page_drift.py <git-ref> --detail   # adds old and new text of the changed fields
  python3 tools/page_drift.py <git-ref> --fail     # exit 1 when a page line untouched since <ref> cites a changed fact

A page cites a fact as `[f:<id>]`. A fact "changed" when one of claim, say_en, say_ru, status, external, value, unit
differs between <git-ref> and the working tree. A page line counts as "untouched" when the same line text exists in the
page at <git-ref> (a moved line is untouched; a renamed page has no untouched lines). Read-only: runs `git show`,
`git ls-tree` and `git rev-parse`, writes nothing, no network. Exit codes: 0 ok, 1 `--fail` found stale lines, 2 bad call.
"""
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("claim", "say_en", "say_ru", "status", "external", "value", "unit")
REF = re.compile(r"\[f:([^\]\s]+)\]")
NAV = re.compile(r"<!-- build_public:nav.*?<!-- /build_public:nav -->", re.S)


def git(*a: str) -> str:
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True)
    if r.returncode:
        print(f"page_drift: git {' '.join(a)}: {r.stderr.strip()}", file=sys.stderr)
        raise SystemExit(2)
    return r.stdout


def facts_of(texts) -> dict:
    out = {}
    for t in texts:
        try:
            doc = yaml.safe_load(t) or {}
        except yaml.YAMLError as e:
            print(f"page_drift: YAML does not parse: {e}", file=sys.stderr)
            raise SystemExit(2)
        for x in doc.get("facts") or []:
            out[x["id"]] = x
    return out


def changed(old: dict, new: dict) -> dict:
    """fact id -> fields that differ; facts absent on either side are not 'changed'."""
    out = {}
    for i, x in new.items():
        o = old.get(i)
        if o is None:
            continue
        d = [k for k in FIELDS if str(o.get(k)) != str(x.get(k))]
        if d:
            out[i] = d
    return out


def hits(pages: dict, old_pages: dict, chg: dict) -> list:
    """(page, line no, fact id, fields, untouched) for every citation of a changed fact outside the generated nav region."""
    out = []
    for p, text in sorted(pages.items()):
        body = NAV.sub(lambda m: "\n" * m.group(0).count("\n"), text)
        old_lines = set((old_pages.get(p) or "").splitlines())
        for n, line in enumerate(body.splitlines(), 1):
            for i in dict.fromkeys(REF.findall(line)):
                if i in chg:
                    out.append((p, n, i, chg[i], line in old_lines))
    return out


def main(argv: list) -> int:
    args = [a for a in argv if a not in ("--detail", "--fail")]
    if len(args) != 1 or args[0].startswith("-"):
        print(__doc__)
        return 2
    ref = args[0]
    git("rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    names = git("ls-tree", "-r", "--name-only", ref, "brain/facts/", "pages/").split("\n")
    old = facts_of(git("show", f"{ref}:{n}") for n in names if n.startswith("brain/facts/") and n.endswith(".yaml"))
    if not old:
        print(f"page_drift: no brain/facts/*.yaml at {ref}", file=sys.stderr)
        return 2
    new = facts_of(f.read_text() for f in sorted((ROOT / "brain/facts").glob("*.yaml")))
    chg = changed(old, new)
    pages = {str(f.relative_to(ROOT)): f.read_text() for f in sorted((ROOT / "pages").rglob("*.md"))}
    old_pages = {n: git("show", f"{ref}:{n}") for n in names if n.startswith("pages/") and n.endswith(".md")}
    rows = hits(pages, old_pages, chg)
    stale = [r for r in rows if r[4]]
    print(f"# Pages citing facts changed since {ref}\n")
    print(f"facts changed: {len(chg)} · cited on pages: {len({r[2] for r in rows})} · citations: {len(rows)} · "
          f"on lines untouched since {ref}: {len(stale)} · pages: {len({r[0] for r in rows})}\n")
    print("| page | line | fact | changed | line untouched |\n|---|---|---|---|---|")
    for p, n, i, d, u in rows:
        print(f"| {p} | {n} | {i} | {', '.join(d)} | {'yes' if u else ''} |")
    if "--detail" in argv:
        for i in sorted({r[2] for r in rows}):
            print(f"\n## {i}")
            for k in chg[i]:
                print(f"- {k} was: {old[i].get(k)}\n- {k} now: {new[i].get(k)}")
    return 1 if "--fail" in argv and stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
