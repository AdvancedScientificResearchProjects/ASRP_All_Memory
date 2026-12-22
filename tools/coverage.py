#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Coverage registry for asrp.memory v2 (ADR-0005 D5/D6, phase 1).

    python3 tools/coverage.py [--main /path/to/main/checkout] [--ext ~/.cache/asrp-memory-v2/ext]

Walks every file of every in-scope source (submodules of the main checkout + shallow clones of
external in-scope repos), and for each file decides:
  cited      — the memory (materials/, maps/, decisions/, log.md) already mentions its path or basename
  sensitive  — matches the PII/biodata boundary (rules/memory-policy.md): metadata only, never read
  bulk       — binary/media/data file: metadata only
  text       — readable text not yet cited → needs a home or a "skipped: reason"
Writes:
  tools/coverage/registry-dirs.tsv  — one row per (source, directory): counts per class + status/home (committed)
  ~/.cache/asrp-memory-v2/coverage-files.tsv — one row per file (too big for the repo)
Out of scope roots (ADR-0005 D5) are never walked: data-dumps, client partnerships, crowdfunding (oncology allowed by owner 2026-11-20).
"""
import argparse, os, re, sys
from collections import defaultdict
from pathlib import Path

def _excluded_re():
    """rules/excluded.yaml → one regex over source paths (owner rulings: never in memory)."""
    import yaml as _y
    root = Path(__file__).resolve().parent.parent
    items = []
    for q in (root / "rules/excluded.yaml", root / "private/rules/excluded.yaml"):  # closed entries live in private/ (ADR-0009)
        if q.exists():
            items += _y.safe_load(q.read_text()) or []
    alts = [re.escape(i["prefix"]) for i in items]
    alts += ["AdvancedScientificResearchProjects/" + re.escape(i["prefix"][4:]) for i in items if i["prefix"].count("/") == 1 and i["prefix"].startswith("ext/")]
    return re.compile(r"(^|/)(" + "|".join(alts) + r")(/|:|\.git|$)")


EXCLUDED = _excluded_re()


HERE = Path(__file__).resolve().parent.parent
OUT_OF_SCOPE = re.compile(r"(^|/)(data-dumps|partnerships|\.git|ext/documents/backups)(/|$)|crowdfund|краудфанд", re.I)
SENSITIVE = re.compile(
    r"eeg|\.h5$|\.edf$|\.bdf$|gsr|\bkgr\b|кгр|genet|генет|\bdna\b|dream[-_ ]?diar|дневник|сновиден.*(запис|дневн)|"
    r"student|ученик|participant|subject[-_]?\d|percipient[-_]?\d|медкарт|medical[-_ ]?(record|data|card|histor)|анализ[-_ ]?крови|"
    r"passport|паспорт|\biin\b|иин|реквизит|bank[-_ ]?details|signator|подписант|personal[-_]?data|персональн",
    re.I)
TEXT_EXT = {".md", ".txt", ".json", ".yaml", ".yml", ".csv", ".tsv", ".py", ".js", ".ts", ".html", ".tex",
            ".bib", ".rst", ".toml", ".ipynb", ".sh", ".xml", ".svg", ".cff", ""}
DOC_EXT = {".pdf", ".docx", ".doc", ".pptx", ".xlsx", ".odt", ".rtf"}


def memory_corpus(repo: Path) -> str:
    parts = []
    for sub in ("brain", "pages", "decisions", "log.md"):
        p = repo / sub
        files = [p] if p.is_file() else (p.rglob("*") if p.exists() else [])
        for f in files:
            if "vnext" in f.relative_to(repo).parts[:2]:
                continue  # brain/vnext is a generated copy of brain/facts (ADR-0014)
            if f.is_file() and f.suffix in (".md", ".json", ".yaml", ".tsv"):
                try:
                    parts.append(f.read_text(errors="ignore"))
                except Exception:
                    pass
    return "\n".join(parts)


def roots(main: Path, ext: Path):
    for line in os.popen(f"git -C '{main}' submodule status --recursive").read().splitlines():
        rel = line[1:].split()[1]
        p = main / rel
        if p.is_dir() and any(p.iterdir()) and not OUT_OF_SCOPE.search(rel) and not EXCLUDED.search(rel):
            yield rel, p
    if ext.exists():
        for p in sorted(ext.iterdir()):
            if p.is_dir():
                yield f"ext/{p.name}", p


def classify(rel: str, path: Path, corpus: str, size: int) -> str:
    if SENSITIVE.search(rel):
        return "sensitive"
    name = path.name
    if rel in corpus or (len(name) > 12 and name in corpus):
        return "cited"
    suf = path.suffix.lower()
    if suf in TEXT_EXT and size < 2_000_000:
        return "text"
    if suf in DOC_EXT:
        return "doc"
    return "bulk"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--main", default=str(HERE))
    ap.add_argument("--ext", default=str(Path.home() / ".cache/asrp-memory-v2/ext"))
    a = ap.parse_args()
    main_repo, ext = Path(a.main), Path(a.ext)
    corpus = memory_corpus(main_repo) + memory_corpus(HERE)
    nested = {r for r, _ in roots(main_repo, ext)}
    dirs = defaultdict(lambda: defaultdict(int))
    out_files = Path.home() / ".cache/asrp-memory-v2/coverage-files.tsv"
    out_files.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    with out_files.open("w") as fw:
        fw.write("source\tpath\tsize\tclass\n")
        for src, root in roots(main_repo, ext):
            for dp, dn, fn in os.walk(root):
                dn[:] = [d for d in dn if d != ".git"]
                rdir = os.path.relpath(dp, root)
                # don't double-walk nested submodules (they are their own roots)
                if src.startswith("sources/") and rdir != "." and f"{src}/{rdir}" in nested:
                    dn[:] = []
                    continue
                if OUT_OF_SCOPE.search(f"{src}/{rdir}") or EXCLUDED.search(f"{src}/{rdir}"):
                    dn[:] = []
                    continue
                for f in fn:
                    p = Path(dp) / f
                    rel = os.path.normpath(os.path.join(rdir, f))
                    try:
                        size = p.stat().st_size
                    except OSError:
                        size = 0
                    full = f"{src}/{rel}"
                    c = classify(full, p, corpus, size)
                    fw.write(f"{src}\t{rel}\t{size}\t{c}\n")
                    top = rel.split("/")[0] if "/" in rel else "."
                    key = (src, top if top != rel else ".")
                    dirs[key][c] += 1
                    dirs[key]["files"] += 1
                    total += 1
    cov = HERE / "tools/coverage"; cov.mkdir(exist_ok=True)
    reg = cov / "registry-dirs.tsv"
    old = {}
    if reg.exists():
        rows = reg.read_text().splitlines()
        h = rows[0].split("\t")
        for line in rows[1:]:
            c = dict(zip(h, line.split("\t")))
            old[(c["source"], c["dir"])] = (c.get("status", "todo"), c.get("kinds", ""), c.get("home_or_reason", ""), c.get("group", ""))
    cls = ["cited", "text", "doc", "bulk", "sensitive"]
    with reg.open("w") as f:
        f.write("source\tdir\tfiles\t" + "\t".join(cls) + "\tstatus\tkinds\thome_or_reason\tgroup\n")
        for (s, d), v in sorted(dirs.items()):
            st, kinds, home, grp = old.get((s, d), ("todo" if v["text"] + v["doc"] else "auto", "", "", ""))
            if st == "auto" and not home:
                home = "metadata-only (bulk/sensitive/already cited)"
            f.write(f"{s}\t{d}\t{v['files']}\t" + "\t".join(str(v[c]) for c in cls) + f"\t{st}\t{kinds}\t{home}\t{grp}\n")
    agg = defaultdict(int)
    for v in dirs.values():
        for c in cls:
            agg[c] += v[c]
    print(f"files={total} dirs={len(dirs)} " + " ".join(f"{c}={agg[c]}" for c in cls))
    print(f"wrote {reg.relative_to(HERE)} and {out_files}")


if __name__ == "__main__":
    sys.exit(main())
