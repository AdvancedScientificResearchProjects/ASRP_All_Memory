#!/usr/bin/env python3
"""check-consistency.py - cross-file consistency of external IDs (read-only, stdlib only).

Scans materials/*.md and maps/**/*.md and reports:
  HARD (exit 1):
    - the same patent application with filing dates differing by more than 1 day across files
      (cabinet vs office letter differ by a day legitimately);
    - a patent application / KZ 37070 described as granted without negation;
    - an application / KZ 37070 described as «действителен» / valid / in force without negation;
    - company "owns/holds/владеет" a patent without negation / [заявлено] marker;
    - the ASRP journal called peer-reviewed without negation.
  SOFT (printed, exit 0):
    - IDs (patent, KZ 6-digit, DOI, OSF, BIN) used in maps but absent from materials/identifiers.md.

Run from the repo root:  python3 scripts/check-consistency.py [--soft-only] [--quiet]
"""
import datetime
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY = os.path.join("materials", "identifiers.md")

PAT = re.compile(r"KZ\s?(?:№\s?)?(?:\*\*)?(2025/\d{4}\.\d)")
ANYPAT = re.compile(r"(?:KZ\s?(?:№\s?)?(?:\*\*)?|PCT/KZ)(20\d\d/\d{4}\.\d|2026/\d{6})")
KZ6 = re.compile(r"\bKZ\s?(\d{6})\b")
DOI = re.compile(r"\b(10\.\d{4,9}/[A-Za-z0-9._;()/_-]*[A-Za-z0-9])", re.I)
OSF = re.compile(r"osf\.io/([a-z0-9]{5})\b", re.I)
BIN = re.compile(r"\b(\d{12})\b")
ISO = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
FILED = re.compile(r"(подан[аы]?\b|подач[аи]\b|filed|filing)", re.I)
NEG = re.compile(r"(не\s|нет\b|нет\s|никогда|\bno\b|\bnot\b|never|NOT|⛔|⚠|заявк|application|ожида|pending|\[заявлено\]|claim|заявлен|утвержд|неверно|ложн|false|forbidden|запрещ|ошибоч|«выдан»|\"granted\")", re.I)
PEER = re.compile(r"(peer[- ]review|рецензируем)", re.I)
JOURNAL = re.compile(r"(ASRP[^.\n]{0,40}(journal|журнал)|(journal|журнал)[^.\n]{0,40}ASRP)", re.I)
OWNS = re.compile(r"(\b(owns|holds|owned|held)\b[^.\n]{0,40}\bpatent|владеет[^.\n]{0,40}патент|держит[^.\n]{0,40}патент)", re.I)
COMPANY = re.compile(r"(ТОО|LLC|company|компани|холдинг|ASRP)", re.I)
EDGE = re.compile(r"(→ \*|\| (holds|owns)[^|]*\||Память|Было:|Memory says|implies)", re.I)
APPNUM = re.compile(r"\b20\d\d/\d{4}\.\d|\b20\d\d/\d{6}\b")
VALID = re.compile(r"(\bдействител\w*|\bдейству[юе]\w*|\bvalid\b|\bin force\b)", re.I)
GRANT = re.compile(r"(\bgranted\b|\bissued\b|\bвыдан[аоы]?\b)", re.I)


def files():
    out = []
    for pat in ("materials/*.md", "maps/*.md", "maps/**/*.md"):
        out += glob.glob(os.path.join(ROOT, pat), recursive=True)
    return sorted(set(out))


def lines_of(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read().splitlines()


def norm_doi(d):
    return d.lower().rstrip(".,;")


def main():
    global ROOT
    if "--root" in sys.argv:
        ROOT = os.path.abspath(sys.argv[sys.argv.index("--root") + 1])
    soft_only = "--soft-only" in sys.argv
    hard, soft = [], []
    filed = {}  # id -> {date: [(file, line)]}
    reg_ids = set()
    reg_text = "\n".join(lines_of(os.path.join(ROOT, REGISTRY)))
    for rx in (PAT, KZ6, OSF, BIN):
        reg_ids |= {m.lower() for m in rx.findall(reg_text)}
    reg_ids |= set(re.findall(r"\b(\d{6})\b", reg_text))
    reg_ids |= {norm_doi(m) for m in DOI.findall(reg_text)}
    used = {}

    for path in files():
        rel = os.path.relpath(path, ROOT)
        in_fm = False
        for n, line in enumerate(lines_of(path), 1):
            loc = f"{rel}:{n}"
            if n == 1 and line.strip() == "---":
                in_fm = True
                continue
            if in_fm:
                in_fm = line.strip() != "---"
                continue
            ids = [(m.start(), m.group(1)) for m in ANYPAT.finditer(line)]
            for fm in FILED.finditer(line):
                m = ISO.search(line[fm.end(): fm.end() + 25])
                before = [i for i in ids if i[0] < fm.start()]
                if m and before and fm.start() - before[-1][0] <= 140 and rel != "materials/relations-ledger.md":
                    filed.setdefault(before[-1][1], {}).setdefault(m.group(1), []).append(loc)
            if rel.startswith("maps") or rel.startswith("materials"):
                for rx in (PAT, KZ6, OSF, BIN):
                    for m in rx.findall(line):
                        used.setdefault(m.lower(), loc)
                for m in DOI.findall(re.sub(r"/-\d{3}", "", line)):
                    used.setdefault(norm_doi(m), loc)
            # forbidden phrasings (per-line, sentence-local)
            for sent in re.split(r"(?<=[.;])\s", line):
                if EDGE.search(sent):
                    continue
                if ("37070" in sent or PAT.search(sent)) and GRANT.search(sent) and not NEG.search(sent):
                    hard.append(f"{loc}: granted/выдан without negation near patent ID: {sent.strip()[:140]}")
                if ("37070" in sent or APPNUM.search(sent)) and VALID.search(sent) and not NEG.search(sent):
                    hard.append(f"{loc}: application described as valid/действителен without negation: {sent.strip()[:140]}")
                if OWNS.search(sent) and COMPANY.search(sent) and not NEG.search(sent):
                    hard.append(f"{loc}: company owns/holds patent without negation: {sent.strip()[:140]}")
                if PEER.search(sent) and JOURNAL.search(sent) and not NEG.search(sent):
                    hard.append(f"{loc}: ASRP journal 'peer-reviewed' without negation: {sent.strip()[:140]}")

    for pid, d in sorted(filed.items()):
        dates = sorted(d)
        for a in dates:
            for b in dates:
                if a < b:
                    gap = (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
                    if gap > 1:
                        hard.append(f"KZ {pid}: conflicting filing dates {a} ({d[a][0]}) vs {b} ({d[b][0]})")
    for ident, loc in sorted(used.items()):
        if ident not in reg_ids and not ident.startswith("10.66082/…") and not ident.endswith("-001/"):
            soft.append(f"{ident}: used at {loc} but absent from {REGISTRY}")

    if "--quiet" not in sys.argv:
        for s in soft:
            print("SOFT", s)
    for h in dict.fromkeys(hard):
        print("HARD", h)
    print(f"check-consistency: {len(set(hard))} hard, {len(soft)} soft")
    return 0 if soft_only or not hard else 1


if __name__ == "__main__":
    sys.exit(main())
