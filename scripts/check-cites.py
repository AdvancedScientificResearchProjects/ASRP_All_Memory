#!/usr/bin/env python3
"""check-cites.py - read-only resolver of `path:line` cites into sources/research-hub.

Cite forms (inside backticks or plain text):
  S/<path>:<n>[-<m>]   S = study root, declared per page by «Префикс `S/` = `sources/...`»
  J/<path>:<n>         J = declared the same way (journal/)
  sources/<path>:<n>   absolute from repo root
Reports: missing files, out-of-range lines, and (hint) cites whose «quoted» text
on the same page line is not found within +-2 lines of the cited line.
Exit 0 always unless --strict and problems exist. Stdlib only.
"""
import argparse
import re
import sys
from pathlib import Path

PAGES = ["maps/stories", "maps/threads", "maps/studies", "maps/company-overview.md",
         "materials/claims-ledger.md", "materials/evidence-map.md", "materials/open-questions.md"]
PREFIX_RE = re.compile(r"`([SJ])/`\s*=\s*`([^`]+)`")
CITE_RE = re.compile(r"(?<![\w./-])((?:[SJ]/|sources/)[\w./@+-]+\.[A-Za-z0-9]+):(\d+)(?:[-–](\d+))?")
SHORT_RE = re.compile(r"`:(\d+)(?:[-–](\d+))?`")  # `:134` continuation of previous cite on the line
QUOTE_RE = re.compile(r"«([^»]{12,})»|\"([^\"]{12,})\"")


def norm(s):
    return re.sub(r"[\W_]+", " ", s.lower()).strip()


def resolve(cite_path, prefixes):
    if cite_path[:2] in ("S/", "J/"):
        base = prefixes.get(cite_path[0])
        if base is None:
            return None
        return base.rstrip("/") + "/" + cite_path[2:]
    return cite_path


def iter_pages(root):
    for p in PAGES:
        pp = root / p
        if pp.is_dir():
            yield from sorted(pp.glob("*.md"))
        elif pp.is_file():
            yield pp


def iter_cites(line):
    """Yield (start, end, cite_text, raw_path, lo, hi_or_None, is_short) for each cite on a line.
    A short cite `:134` inherits the raw path of the nearest preceding full cite."""
    items = [(m.start(), m.end(), m.group(0), m.group(1), m.group(2), m.group(3), False)
             for m in CITE_RE.finditer(line)]
    for m in SHORT_RE.finditer(line):
        prev = [i for i in items if i[0] < m.start() and not i[6]]
        if prev:
            items.append((m.start(), m.end(), m.group(0).strip("`"), prev[-1][3], m.group(1), m.group(2), True))
    return sorted(items)


def check_text(text, root, page_name="<text>"):
    """Return list of (page, lineno, cite, kind, detail)."""
    prefixes = {m.group(1): m.group(2) for m in PREFIX_RE.finditer(text)}
    out, cache = [], {}
    for ln, line in enumerate(text.splitlines(), 1):
        quotes = [q for t in QUOTE_RE.findall(line) for q in t if q and not re.search("[А-Яа-яЁё]", q)]
        heads = [" ".join(norm(q).split()[:6]) for q in quotes]
        found, first = False, None  # a line is flagged only if no EN quote is near ANY of its cites
        for _, _, cite, raw, a, b, _ in iter_cites(line):
            a = int(a)
            hi = int(b) if b else a
            real = resolve(raw, prefixes)
            if real is None:
                out.append((page_name, ln, cite, "noprefix", raw[0] + "/ not declared"))
                continue
            if not real.startswith("sources/research-hub/"):
                continue  # other submodules (legal/, patents-hub/...) are out of scope here
            f = root / real
            if not f.is_file():
                out.append((page_name, ln, cite, "missing", real))
                continue
            if f not in cache:
                cache[f] = f.read_text(errors="replace").splitlines()
            lines = cache[f]
            if hi > len(lines) or a < 1:
                out.append((page_name, ln, cite, "range", f"{real} has {len(lines)} lines"))
                continue
            if quotes:  # RU paraphrases of EN sources cannot be matched textually: only EN quotes are checked
                window = norm(" ".join(lines[max(0, a - 3):hi + 2]))
                if any(h and h in window for h in heads):
                    found = True
                elif first is None:
                    first = cite
        if quotes and first and not found:
            out.append((page_name, ln, first, "shift?", f"EN quote «{quotes[0][:50]}» not near any cite on the line"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    total, bad = 0, []
    for page in iter_pages(root):
        text = page.read_text()
        total += sum(len(iter_cites(l)) for l in text.splitlines())
        bad += check_text(text, root, str(page.relative_to(root)))
    for p, ln, cite, kind, det in bad:
        print(f"{p}:{ln}: {kind}: {cite} ({det})")
    print(f"cites={total} problems={len(bad)}")
    return 1 if (args.strict and bad) else 0


if __name__ == "__main__":
    sys.exit(main())
