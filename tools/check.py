#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""check — keep the brain and any text honest (ADR-0005 D1: no placeholders; discrepancies are caught, not hidden).

    python3 tools/check.py --schema            # validate brain/entities.yaml, brain/facts/, brain/links/, PII patterns; exit 1 on errors
    python3 tools/check.py --schema --with-tests   # the same, then `python3 -m unittest discover -s tests` (slow: ~75 s)
    python3 tools/check.py --cites             # source lines exist and are inside the file (needs sources checked out)
    python3 tools/check.py FILE [FILE...]      # text check: speech rules + mentions of refuted/open facts
    echo "text" | python3 tools/check.py -     # same for stdin (e.g. an article before pushing it to a site)

--cites resolves `sources/...` in this checkout, so check out the pinned submodules first (they are `update = none`):
    git submodule update --init --checkout sources/research-hub sources/knowledge/arcanum12th-documents sources/press ...
`ext/<repo>/...` resolves in ~/.cache/asrp-memory-v2/ext/<repo> (a clone of that repository). Paths that are not checked
out are counted as "not resolvable", not as errors. CI (.github/workflows/lint.yml) checks out no submodules (most are
private) and does not run --cites; it is a local gate before pushing source lines.

In GitHub Actions (GITHUB_ACTIONS=true) `--schema` also runs, after the schema checks (see ci_extras), each step inside a
`::group::` block: (1) the unit tests, `python3 -m unittest discover -s tests` (~75 s locally, ~5 min in CI; timeout 20 min;
failure -> exit 1; nothing is ever installed); (2) tools/page_drift.py against the PR base in warning mode (never fails);
(3) tools/conflicts_index.py --check (fails when it ran and the index is stale). History: the base is fetched with
`git fetch --depth=1`, the full history with `git fetch --unshallow`. A failed fetch never fails CI by itself: page_drift prints
"page_drift skipped: no base history (shallow checkout)" (or, on push events, "page_drift skipped: no PR base (GITHUB_BASE_REF
unset)"), conflicts_index prints "conflicts_index skipped: no base history (shallow checkout)", and tests that read old commits
(tests/test_project_events.py) skip with a printed reason when the checkout is shallow. Locally none of this runs by default
(developer speed); `--with-tests` adds (1). Any other flag after `--schema` is an error (exit 2). Recursion guard: the tests
run with ASRP_CHECK_IN_PYTEST=1; with that value the extras are off, so tests that call check.py do not start the suite again.
The suite also gets ASRP_FULL_SUITE=1: schema() called by a test then skips the test modules that the suite runs itself.
When (1) follows, the schema checks do not start those modules either: each of them runs once.
Timings are printed per step.

Text check prints, per sentence: violated speech rules (rules/speech.yaml) with the honest wording, and for every
neuron mentioned, its refuted/open facts whose wording overlaps the sentence (so the writer can verify).
"""
import os
import re
import subprocess, sys
import time
from pathlib import Path
import yaml

import current_state
from fact_metadata import SCHEMA_VERSION, fact_aliases, fact_errors
from gen_views import has_card
from source_links import parse as parse_citation

# Strong duplicates awaiting an owner decision (records conflict in substance: source and status); remove when merged.
OPEN_STRONG_DUPS: set[str] = set()  # strong duplicate keys awaiting a decision (warning, not error)


def _excluded_re():
    """rules/excluded.yaml → one regex over source paths (owner rulings: never in memory)."""
    root = Path(__file__).resolve().parent.parent
    items = []
    for q in (root / "rules/excluded.yaml", root / "private/rules/excluded.yaml"):  # closed entries live in private/ (ADR-0009)
        if q.exists():
            items += yaml.safe_load(q.read_text()) or []
    alts = [re.escape(i["prefix"]) for i in items]
    alts += ["AdvancedScientificResearchProjects/" + re.escape(i["prefix"][4:]) for i in items if i["prefix"].count("/") == 1 and i["prefix"].startswith("ext/")]
    return re.compile(r"(^|/)(" + "|".join(alts) + r")(/|:|\.git|$)")


EXCLUDED = _excluded_re()


ROOT = Path(__file__).resolve().parent.parent
IN_SUITE = "ASRP_FULL_SUITE"  # set to 1 only by ci_extras for the run of all tests
KINDS = set("""company legal-entity direction idea concept method project product study work patent-application
ip-record person organization grant-application event era channel flow finding""".split())
STATUS = {"proven", "stated", "open", "refuted"}
EXTERNAL = {"ok", "caveat", "no"}
LINK_TYPES = set("""part_of built_on grew_out_of applies tests produces describes cites published_in authored_by role
member_of protects filed_by holds operates funded_by applied_to promotes teaches flows_to supersedes same_as
contradicts during supports undermines qualifies hypothesis_source replicates""".split())
WEAK_KINDS = {"lineage", "shared-person", "shared-term", "shared-date", "co-mention", "semantic", "usage"}
PII = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]{2,}|\+\d[\d ()\-]{9,}\d|\b8\s?\(\d{3}\)\s?\d|\bИИН\b\s*:?\s*\d|\bIIN\b\s*:?\s*\d{6}")
PII_OK = re.compile(r"\d{4}-\d{2}-\d{2}|10\.\d{4,}/|\d{4}-\d{4}-\d{4}-\d{3}[\dX]")  # dates, DOIs, ORCIDs
ORG_EMAIL = re.compile(r"^info@asrp\.tech\.?$")  # organisation contact (owner 2026-11-20), not personal data
SRC = re.compile(r"^(sources/|ext/|https?://|v1:|decisions/|archive/|owner:|closed ASRP materials$)")
MASK = "closed ASRP materials"   # ADR-0009 D9: exact path in private/brain/closed-sources.yaml
CLOSED_MAP = ROOT / "private/brain/closed-sources.yaml"


def ld(p):
    return yaml.safe_load(p.read_text()) if p.exists() else None


def resolve(path):
    """sources/... → submodule file (this checkout, else main checkout); ext/<repo>/... → local clone cache."""
    if path.startswith("ext/"):
        cands = [Path.home() / ".cache/asrp-memory-v2" / path]
    else:   # this checkout first (pinned commit), then the main checkout (old and new repo name)
        cands = [ROOT / path] + [Path.home() / "Projects/asrp" / n / path for n in ("ASRP_All_Memory", "asrp.memory")]
    for c in cands:
        if c.exists():
            return c
    return None


_GITLINKS = {}


def _gitlinks(repo: Path, commit):
    """{path: sha} of the submodules of `repo` at `commit` (None = the index of this checkout)."""
    k = (str(repo), commit)
    if k not in _GITLINKS:
        cmd = ["git", "-C", str(repo)] + (["ls-files", "-s"] if commit is None else ["ls-tree", "-r", commit])
        r = subprocess.run(cmd, capture_output=True, text=True)
        out = {}
        for ln in r.stdout.splitlines():
            meta, _, path = ln.partition("\t")
            f = meta.split()
            if f and f[0] == "160000":
                out[path] = f[1] if commit is None else f[2]
        _GITLINKS[k] = out
    return _GITLINKS[k]


def pinned_lines(path: str):
    """Line count of `sources/...` at the commit this tree pins (nested submodules followed); None if the pinned
    object is not in the local clone; False if the pinned commit does not hold the file."""
    repo, commit, rel = ROOT, None, path
    while True:
        links = _gitlinks(repo, commit)
        sub = max((g for g in links if rel.startswith(g + "/")), key=len, default=None)
        if sub is None:
            break
        repo, commit, rel = repo / sub, links[sub], rel[len(sub) + 1:]
        if not (repo / ".git").exists():
            return None
    if commit is None:
        return None
    r = subprocess.run(["git", "-C", str(repo), "cat-file", "blob", f"{commit}:{rel}"], capture_output=True)
    if r.returncode != 0:
        known = subprocess.run(["git", "-C", str(repo), "cat-file", "-e", f"{commit}^{{commit}}"], capture_output=True)
        return False if known.returncode == 0 else None
    if r.stdout.startswith(b"version https://git-lfs"):
        return None   # LFS pointer: the text is not in git
    return r.stdout.count(b"\n") + (0 if r.stdout.endswith(b"\n") or not r.stdout else 1)


def cites():
    """--cites: every sources/ext path:line in facts exists and the line is inside the file (where checkable).
    sources/ paths are read at the commit the tree pins (a stale local submodule checkout does not count); a
    `closed ASRP materials` source is checked through private/brain/closed-sources.yaml when the module is present."""
    bad = ok = unk = 0
    cmap = ((ld(CLOSED_MAP) or {}).get("facts") or {})
    for f in sorted((ROOT / "brain/facts").glob("*.yaml")) + sorted((ROOT / "private/brain/facts").glob("*.yaml")):
        for x in (yaml.safe_load(f.read_text()) or {}).get("facts") or []:
            srcs = [x.get("source")] + list(x.get("also") or [])
            if MASK in map(str, srcs):
                if x.get("id") not in cmap and CLOSED_MAP.parent.exists():
                    bad += 1; print(f"  BAD {f.name}:{x.get('id')}: masked source not in private/brain/closed-sources.yaml"); continue
                o = cmap.get(x.get("id")) or {}
                srcs = [s for s in srcs if s != MASK] + [o.get("source")] + list(o.get("also") or [])
            for src in srcs:
                src = str(src or "").strip()
                if not src.startswith(("sources/", "ext/")):
                    continue
                parsed = parse_citation(src)
                if not parsed:
                    bad += 1; print(f"  BAD {f.name}:{x.get('id')}: malformed citation"); continue
                path, first, last = parsed
                if first is not None and not 1 <= first <= last:
                    bad += 1; print(f"  BAD {f.name}:{x.get('id')}: invalid line range"); continue
                n = pinned_lines(path) if path.startswith("sources/") and not path.endswith(".pdf") else None
                if n is False:
                    bad += 1; print(f"  BAD {f.name}:{x.get('id')}: {src} (not in the pinned commit)"); continue
                if n is None:
                    c = resolve(path)
                    if c is None:
                        unk += 1; continue
                    if not c.is_file():
                        bad += 1; print(f"  BAD {f.name}:{x.get('id')}: expected a file"); continue
                    if last is not None and c.suffix != ".pdf":
                        with c.open(errors="ignore") as stream:
                            n = sum(1 for _ in stream)
                if last is not None and n is not None and last > n:
                    bad += 1; print(f"  BAD {f.name}:{x.get('id')}: {src} (file has {n} lines)"); continue
                ok += 1
    print(f"cites: {ok} ok, {bad} line beyond file, {unk} not resolvable locally (submodule not checked out / repo not cloned)")
    return 1 if bad else 0


# Pages that still cite a fact with `external: no`: the replacement touches patents, roles, money or an outside legal entity,
# so the owner decides on the wording. In pages/company.md the DAAT sales and the course price are restored wording that waits for the owner.
# The list only shrinks: an entry whose page no longer cites the fact is an error.
EXTERNAL_NO_WAITS_FOR_OWNER = {
    "pages/company.md": ("asrp-ecosystem-map.claims-vs-evidence-count", "asrp-ecosystem-map.uk-reinstatement-claim", "asrp-science.003-patent-holder-wording", "asrp.team-roles-stated", "asrp.whitepaper-seven-coauthors", "direct-sales-daat.c6-realised", "era-2020-school.course-format-and-price", "patrons.payments-not-documented",),
    "pages/directions/consciousness-dreams.md": ("asrp-science.003-patent-holder-wording",),
    "pages/flows/research-to-journal.md": ("asrp-science.003-patent-holder-wording",),
    "pages/people/denis-banchenko.md": ("asrp.team-roles-stated",),
    "pages/people/mykhailo-kapustin.md": ("asrp.team-roles-stated",),
    "pages/projects/arcanum12th-documents.md": ("arcanum12th-documents.kc-chakra-gland-map",),
    "pages/projects/asrp-science-journal.md": ("asrp-science.003-patent-holder-wording",),
}


def page_external(rel, text, fext, waits=None):
    """A page cites only facts that may be said outside (external ok | caveat)."""
    waits = EXTERNAL_NO_WAITS_FOR_OWNER if waits is None else waits
    waiting = waits.get(str(rel), ())
    cited = {r for r in re.findall(r"\[f:([^\]\s]+)\]", text) if fext.get(r, "ok") not in ("ok", "caveat")}
    return [f"{rel}: page cites [f:{r}] with external: {fext[r]}; use a fact marked ok | caveat" for r in sorted(cited - set(waiting))] + [
        f"tools/check.py: EXTERNAL_NO_WAITS_FOR_OWNER lists [f:{r}] for {rel}, which no longer cites it: remove it" for r in sorted(set(waiting) - cited)]


STATE_LINE = re.compile(r"^###[^\n]*\[\[([a-z0-9][a-z0-9\-.]*)\]\]\s*\n+((?:Type|Тип):[^\n]*)", re.M)


def state_lines(rel, text, fids):
    """The state of an entry on a definitions page comes from the fact `<neuron>.current-status` when there is one."""
    return [f"{rel}: state of [[{n}]] must cite [f:{n}.current-status]" for n, line in STATE_LINE.findall(text)
            if f"{n}.current-status" in fids and f"[f:{n}.current-status]" not in line]


def page_ref_links(f: Path, t: str, fent: dict) -> list:
    """Page refs come as `[f:id]` or `[f:id](relative/path/docs/facts/<entity>.md#id)`; the link form must point at the fact's own entity page and anchor."""
    out = []
    rel = f.relative_to(ROOT)
    ext = ".ru.md" if f.name.endswith(".ru.md") else ".md"
    for r, href in re.findall(r"\[f:([^\]\s]+)\]\(([^)\s]*)\)", t):
        path, _, anchor = href.partition("#")
        if r == "private":
            out.append(f"{rel}: [f:private] must not be a link")
            continue
        want = fent.get(r)
        if want is None:
            continue  # unknown id is reported by the existence check
        if (f.parent / path).resolve() != (ROOT / "docs/facts" / f"{want}{ext}").resolve():
            out.append(f"{rel}: [f:{r}] link path {path!r} is not docs/facts/{want}{ext}")
        if anchor not in (r, f"f-{r}"):
            out.append(f"{rel}: [f:{r}] link anchor #{anchor} must be #{r} or #f-{r}")
        card = ROOT / "docs/facts" / f"{want}{ext}"
        if not card.exists() or f'<a id="{anchor}">' not in card.read_text(encoding="utf-8"):
            out.append(f"{rel}: [f:{r}] has no anchor in docs/facts/{want}{ext} (no public card)")
    return out


CONFLICT_STATUS = {"open", "resolved:A", "resolved:B", "resolved:A+B"}
CONFLICT_FINDING = {"documented_disagreement", "open_question"}
CONFLICT_IMPORTANCE = {"H", "M", "L", "L\u2013M"}
CONFLICT_SOURCE_KIND = {"legacy-source", "crosscheck", "question-origin", "git-tree", "register-only"}
CONFLICT_ID = re.compile(r"[PSWBRU]\d+|R3-F\d{4}")
# local folders of a working machine: never in public data (ADR-0016 D3); written in parts so that this file itself holds none
LOCAL_PATHS = ("memory-" + "quality/", "/Us" + "ers/", "GE" + "O/", "priv" + "ate/", "sources/" + "legal", "_Sens" + "itive", "/t" + "mp/", "scratch" + "pad")
GITHUB_HOST = re.compile(r"(?i)github(?:usercontent)?\.(?:com|dev)|jsdelivr|ASRP_All_Memory[@/\\]")
REGISTER_ROW = re.compile(r"^round-2 register, row \d+$")
# one `;`-part of resolution_basis: a register row or a pinned GitHub link; `(reconstructed)` marks a basis rebuilt after the source register
BASIS_PART = re.compile(r"^(round-2 register, row \d+|https://github\.com/AdvancedScientificResearchProjects/[^/\s]+/(?:blob|tree)/[0-9a-f]{40}/\S+)( \(reconstructed\))?$")
def conflicts(fids, fext=None, fvis=None):
    """brain/conflicts.yaml (ADR-0016): the registry of contradictions and open questions."""
    p = ROOT / "brain/conflicts.yaml"
    if not p.exists():
        return [], 0
    fext, fvis = fext or {}, fvis or {}
    err = []
    try:
        doc = ld(p)
    except yaml.YAMLError as ex:
        return [f"conflicts: invalid YAML: {str(ex).splitlines()[0]}"], 0
    if not isinstance(doc, dict):
        return ["conflicts: top level must be a mapping"], 0
    entries = doc.get("entries")
    if not isinstance(entries, list):
        return ["conflicts: `entries` must be a list"], 0
    for sha in ("source_sha", "legacy_sha"):
        if not re.fullmatch(r"[0-9a-f]{40}", str(doc.get(sha, ""))):
            err.append(f"conflicts: {sha} must be a full 40-hex SHA")
    cfg = ld(ROOT / "rules/public-repos.yaml") or {}
    public_repos = set(cfg.get("public") or []) if isinstance(cfg, dict) else set()
    import check_visibility, conflicts_index as ci  # V4 patterns (e-mail, phone, amount, ...) apply to every string of the registry, rendered or not
    ip = ROOT / "rules/conflicts-fact-lines.yaml"
    try:
        idx = (ld(ip) or {}) if ip.exists() else {}
    except yaml.YAMLError:
        idx = {}
    links = idx.get("links") if isinstance(idx, dict) and isinstance(idx.get("links"), dict) else {}
    if ip.exists() and not links:
        err.append("conflicts: rules/conflicts-fact-lines.yaml has no `links` mapping")
    for k in sorted(set(links) - ci.memory_keys(doc)):
        err.append(f"conflicts: rules/conflicts-fact-lines.yaml has an entry no registry link uses: {k[:90]} (run tools/conflicts_index.py)")
    for k, ent in links.items():
        m_ = re.fullmatch(r"([0-9a-f]{40}):([^#]+)(?:#(L\d+(?:-L\d+)?))?", str(k))
        if not m_ or any(sg in ("", ".", "..") for sg in m_.group(2).split("/")) or "%" in k or not str(k).isascii():
            err.append(f"conflicts: rules/conflicts-fact-lines.yaml: entry key {str(k)[:90]!r} is not <40hex>:<canonical path>[#Ln[-Lm]]")
        elif m_.group(1) not in (str(doc.get("source_sha")), str(doc.get("legacy_sha"))):
            err.append(f"conflicts: rules/conflicts-fact-lines.yaml: entry {str(k)[:90]} is at a commit that is neither source_sha nor legacy_sha")
        if not isinstance(ent, dict) or not isinstance(ent.get("facts"), dict) or not all(isinstance(f_, str) and isinstance(v_, str) for f_, v_ in ent["facts"].items()):
            err.append(f"conflicts: rules/conflicts-fact-lines.yaml: entry {str(k)[:90]} must hold `facts` as a mapping id -> external")
    seen = set()

    def text_ok(where, t):
        for bad in LOCAL_PATHS:
            if bad in t:
                err.append(f"conflicts:{where}: local path {bad!r} in public data")
        for kind, hit in check_visibility.leaks_in(t):
            err.append(f"conflicts:{where}: V4 {kind} {check_visibility.mask(hit)}")

    def check_fact_ref(where, f, why):
        if fext.get(f) not in ("ok", "caveat"):
            err.append(f"conflicts:{where}: {why} {f} has external {fext.get(f)!r} (only ok|caveat may be public)")
        if fvis.get(f) not in (None, "public"):
            err.append(f"conflicts:{where}: {why} {f} is in a file with visibility {fvis.get(f)!r}")

    def check_source(where, x):
        if not isinstance(x, dict):
            err.append(f"conflicts:{where}: a source must be a mapping")
            return
        sk = x.get("source_kind")
        if sk not in CONFLICT_SOURCE_KIND:
            err.append(f"conflicts:{where}: source_kind {sk!r} not in {sorted(CONFLICT_SOURCE_KIND)}")
        a = str(x.get("source_address", ""))
        c = ci.canonical(a)
        if c and x.get("source_pin") and x["source_pin"] != c[2]:
            err.append(f"conflicts:{where}: source_pin differs from the SHA in {a}")
        if sk == "register-only" and not REGISTER_ROW.match(a):
            err.append(f"conflicts:{where}: register-only address must be 'round-2 register, row N'")

    def check_links(where, rec):
        """Every link-like string anywhere in a record (text, basis, sources, review_sources): ADR-0016 D3."""
        for st in ci.walk(rec):
            for h in ci.odd_hosts(st):
                err.append(f"conflicts:{where}: link host {h[:60]!r} holds non-ASCII, invisible or %-encoded characters")
            for u in ci.urls(st):
                if not GITHUB_HOST.search(u):
                    continue
                c = ci.canonical(u)
                if not c:
                    err.append(f"conflicts:{where}: GitHub link is not canonical https://github.com/<org>/<repo>/blob|tree/<40hex>/<path>[#Ln[-Lm]]: {u[:120]}")
                    continue
                if c[0] not in public_repos:
                    err.append(f"conflicts:{where}: repository {c[0]} is not in rules/public-repos.yaml: {u[:120]}")
                if c[0] == "ASRP_All_Memory":
                    ent = links.get(ci.key(c[2], c[3], c[4]))
                    if not isinstance(ent, dict):
                        err.append(f"conflicts:{where}: permalink has no entry in rules/conflicts-fact-lines.yaml (run tools/conflicts_index.py): {u[:120]}")
                        continue
                    if ent.get("file_visibility") not in (None, "public"):
                        err.append(f"conflicts:{where}: {c[3]} had visibility {ent.get('file_visibility')!r} at the pin")
                    for fid, ext_pin in (ent.get("facts") if isinstance(ent.get("facts"), dict) else {}).items():
                        if ext_pin not in ("ok", "caveat"):
                            err.append(f"conflicts:{where}: permalink covers fact {fid} with external {ext_pin!r} at the pin")
                        if fid not in fext:
                            err.append(f"conflicts:{where}: permalink covers fact {fid}, which does not exist now (run tools/conflicts_index.py)")
                        else:
                            check_fact_ref(where, fid, "permalink resolves to fact")

    for n, e in enumerate(entries, 1):
        i = e.get("id") if isinstance(e, dict) else None
        if not isinstance(e, dict) or not isinstance(i, str) or not i:
            err.append(f"conflicts: entry {n} has no string id")
            continue
        w = i
        if not CONFLICT_ID.fullmatch(i):
            err.append(f"conflicts:{w}: id must match [PSWBRU]\\d+ or R3-F\\d{{4}}")
        if i in seen:
            err.append(f"conflicts: duplicate id {i}")
        seen.add(i)
        st = e.get("status")
        if st not in CONFLICT_STATUS:
            err.append(f"conflicts:{w}: status {st!r} not in {sorted(CONFLICT_STATUS)}")
        if str(st).startswith("resolved:") and not (e.get("resolution") and e.get("resolution_basis")):
            err.append(f"conflicts:{w}: {st} needs `resolution` and `resolution_basis`")
        if e.get("importance") not in CONFLICT_IMPORTANCE:
            err.append(f"conflicts:{w}: importance {e.get('importance')!r} not in {sorted(CONFLICT_IMPORTANCE)}")
        if not (isinstance(e.get("deciding_role"), str) and e["deciding_role"].strip()):
            err.append(f"conflicts:{w}: deciding_role is missing")
        if e.get("finding") is not None and e["finding"] not in CONFLICT_FINDING:
            err.append(f"conflicts:{w}: finding {e['finding']!r} not in {sorted(CONFLICT_FINDING)}")
        if e.get("register_row") is not None and not REGISTER_ROW.match(str(e["register_row"])):
            err.append(f"conflicts:{w}: register_row must be 'round-2 register, row N'")
        if e.get("resolution_basis") is not None:
            for part in str(e["resolution_basis"]).split(";"):
                if not BASIS_PART.match(part.strip()):
                    err.append(f"conflicts:{w}: resolution_basis part {part.strip()[:60]!r} is neither 'round-2 register, row N' nor a pinned GitHub link")
        sides = e.get("sides")
        if not isinstance(sides, list) or [s.get("label") if isinstance(s, dict) else None for s in sides] != ["A", "B"]:
            err.append(f"conflicts:{w}: sides must be labelled A then B")
            sides = [s for s in sides if isinstance(s, dict)] if isinstance(sides, list) else []
        if sides and all(s.get("withheld") for s in sides):
            err.append(f"conflicts:{w}: both sides are withheld (a record without a public side is not published)")
        if str(st).startswith("resolved:") and any(s.get("withheld") for s in sides):
            err.append(f"conflicts:{w}: {st} rests on a withheld side (set status: open)")
        for s in sides:
            lab = f"{w}/{s.get('label')}"
            pub = not s.get("withheld")
            if s.get("withheld") and set(s) != {"label", "withheld"}:
                err.append(f"conflicts:{lab}: a withheld side keeps only label and withheld")
            if s.get("statement") is not None and not re.fullmatch(r"[a-z0-9][a-z0-9-]*:[a-z0-9][\w.@#-]*", str(s["statement"])):
                err.append(f"conflicts:{lab}: statement is one address of the grounds graph, <corner>:<id> (ADR-0018 D13)")
            fl = s.get("facts") or []
            if not isinstance(fl, list):
                err.append(f"conflicts:{lab}: facts must be a list")
                fl = []
            for f in fl:
                if not isinstance(f, str):
                    err.append(f"conflicts:{lab}: facts item must be a string id")
                elif f not in fids:
                    err.append(f"conflicts:{lab}: fact {f} does not exist")
                elif pub:
                    check_fact_ref(lab, f, "fact")
            ss = s.get("sources") or []
            if not isinstance(ss, list):
                err.append(f"conflicts:{lab}: sources must be a list")
                ss = []
            for x in ss:
                check_source(lab, x)
        rs = e.get("review_sources") or []
        if not isinstance(rs, list):
            err.append(f"conflicts:{w}: review_sources must be a list")
            rs = []
        for x in rs:
            check_source(f"{w}/review", x)
        for fld in ("register_text", "snapshot"):
            for s_ in sides:
                if s_.get(fld) is not None and not isinstance(s_[fld], str):
                    err.append(f"conflicts:{w}/{s_.get('label')}: {fld} must be a string")
        for fld in ("resolution", "evidence_needed"):
            if e.get(fld) is not None and not isinstance(e[fld], str):
                err.append(f"conflicts:{w}: {fld} must be a string")
        check_links(w, e)
        text_ok(w, yaml.safe_dump(e, allow_unicode=True))
    check_links("file", {k: v for k, v in doc.items() if k != "entries"})
    text_ok("file", yaml.safe_dump({k: v for k, v in doc.items() if k != "entries"}, allow_unicode=True))
    return err, len(entries)


def visibility_gate(root=None, deny=None, key=None):
    """ADR-0009 D5: the same gate as `check_visibility.py --enforce` (deny list and key loaded the same way; V5 is skipped
    without a key). Returns (errors, warnings), each prefixed "visibility:"."""
    import check_visibility as cv
    root = ROOT if root is None else root
    if deny is None:
        deny = cv.load_deny()
    if key is None:
        key = os.environ.get("MEMORY_DENY_KEY", "").encode() or None
    e, w = cv.check(root, deny, key)
    notice = cv.v7_notice(root)
    return [f"visibility: {x}" for x in e], [f"visibility: {x}" for x in w] + ([notice] if notice else [])


def evidence_events_check(warn):
    """§ 11 journal brain/evidence-events.jsonl: format, accepted prefixes; a dropped valid time is a warning (ADR-0019 D1)."""
    import evolution
    path = ROOT / "brain/evidence-events.jsonl"
    try:
        rows = evolution.journal(path)
        evolution.verify_prefix(path)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        return [f"evidence-events: {exc}"]
    warn.extend(f"evidence-events: {m}" for m in evolution.lost_periods(rows))
    return []


def release_check(warn):
    """ADR-0019 D5, D7: lists of changes brain/changes/ and reader test results brain/eval/."""
    import release_diff
    import release_gate
    errs, warns = release_diff.check(ROOT)
    warn.extend(f"release: {m}" for m in warns)
    return [f"release: {m}" for m in errs or release_gate.check(ROOT)]


def hypotheses_check():
    """ADR-0019 D4: registry brain/hypotheses.yaml against the agenda cards and the journal."""
    import hypotheses
    return hypotheses.check(ROOT)


def strength_check():
    """ADR-0019 D2: features of the series in brain/evidence.yaml and the ceilings of their ratings."""
    import strength
    return [f"strength: {e}" for e in strength.check(ROOT)]


def vnext_theses_check(warn):
    """ADR-0014: thesis splits brain/vnext-theses/ (tools/vnext_theses.py); warnings go to `warn`."""
    import vnext_theses
    e, w = vnext_theses.check(ROOT)
    warn.extend(f"vnext-theses: {m}" for m in w)
    return [f"vnext-theses: {m}" for m in e]


def vnext_events_check(warn=None):
    """ADR-0014: edge verdict journal brain/vnext-edge-events.jsonl (tools/vnext_events.py): format, milestones, append-only vs the merge base."""
    import vnext_events
    errs = vnext_events.check(ROOT)
    more, note = vnext_events.check_base(ROOT)
    if note and warn is not None:
        warn.append(note)
    return [f"vnext-events: {m}" for m in errs + more]


def status_words_check():
    """ADR-0010 P4: the stored word `proven` is not shown to readers as a status (tools/fact_support.py)."""
    import fact_support
    return [f"status words: {m}" for m in fact_support.check(ROOT)]


def vnext_support_check(warn):
    """ADR-0014: verdict sidecars brain/vnext-support/ are retired, any file there is an error (tools/vnext_support.py)."""
    import vnext_support
    e, w = vnext_support.check(ROOT)
    warn.extend(f"vnext-support: {m}" for m in w)
    return [f"vnext-support: {m}" for m in e]


def nested_tests(pattern):
    """Test modules that belong to a schema check. The full suite runs them itself, so its own calls of schema() do not repeat them."""
    if os.environ.get(IN_SUITE) == "1":
        return 0
    return subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-p", pattern], cwd=ROOT).returncode


def schema(nested=True):
    """`nested=False`: the caller runs the full suite right after, so the test modules of nested_tests() are not started twice."""
    import check_quotations
    import source_links
    citations = {}
    err, warn = check_quotations.check(ROOT), []
    ents = ld(ROOT / "brain/entities.yaml") or []
    ids = set()
    entities = {e.get("id"): e for e in ents}
    for e in ents:
        i = e.get("id")
        if not i or not re.fullmatch(r"[a-z0-9][a-z0-9\-\.]*", str(i)):
            err.append(f"entities: bad id {i!r}")
        if i in ids:
            err.append(f"entities: duplicate id {i}")
        ids.add(i)
        if e.get("kind") not in KINDS:
            err.append(f"entities:{i}: kind {e.get('kind')!r} not in schema")
        if e.get("home") and not (ROOT / e["home"]).exists():
            warn.append(f"entities:{i}: home {e['home']} missing")
    ap = ROOT / "rules/id-aliases.yaml"
    al = ld(ap) if ap.exists() else []  # retired ids (ADR-0010 D3): never reused, always resolvable
    if not isinstance(al, list):
        err.append("rules/id-aliases.yaml: top level must be a list")
        al = []
    retired = set()
    fact_rows = []
    for n, a in enumerate(al, 1):
        if isinstance(a, dict) and a.get("kind") == "fact":
            fact_rows.append(a)
            continue
        old, canon = (a.get("id"), a.get("folded_into")) if isinstance(a, dict) else (None, None)
        if not (isinstance(old, str) and old and isinstance(canon, str) and canon):
            err.append(f"rules/id-aliases.yaml: row {n} needs string `id` and `folded_into`")
            continue
        if old in retired:
            err.append(f"rules/id-aliases.yaml: duplicate retired id {old}")
        retired.add(old)
        if old in ids:
            err.append(f"rules/id-aliases.yaml: retired id {old} is a live neuron again")
        if canon not in ids:
            err.append(f"rules/id-aliases.yaml: {old} folded into unknown neuron {canon!r}")
        elif old not in (next(e for e in ents if e.get("id") == canon).get("folded") or []):
            err.append(f"rules/id-aliases.yaml: {old} is not in `folded` of {canon}")
    fids = set()
    facts = {}
    fent = {}  # fact id -> entity (file `entity:` or stem); used to check linked page refs
    fvis = {}  # fact id -> visibility of its file (None = public)
    fext = {}  # fact id -> external (ok | caveat | no); reference pages may cite only ok | caveat
    hub_lines = source_links.Links(ROOT)
    also_warn = []
    kc_text = []   # [public claims.yaml text | None], fetched once and only when a kc fact exists
    for f in sorted((ROOT / "brain/facts").glob("*.yaml")):
        d = ld(f) or {}
        eid = d.get("entity", f.stem)
        if eid not in ids:
            err.append(f"{f.name}: entity {eid} not in brain/entities.yaml")
        version = d.get("schema_version")
        if version is not None and str(version) not in {"2.0", SCHEMA_VERSION}:
            err.append(f"{f.name}: unsupported schema_version")
        strict = str(version) == SCHEMA_VERSION
        for x in d.get("facts") or []:
            fid = x.get("id")
            facts[fid] = x
            public = has_card(entities.get(eid), d, x)
            err.extend(f"{f.name}:{fid}: {msg}" for msg in fact_errors(x, public=public, strict=strict))
            if fid in fids:
                err.append(f"{f.name}: duplicate fact id {fid}")
            for key in ("say_en", "say_ru"):
                if check_quotations.unsafe(x.get(key)):
                    err.append(f"{fid}.{key}: missing standalone correction")
            fids.add(fid)
            fent[fid] = eid
            fext[fid] = x.get("external")
            fvis[fid] = d.get("visibility")
            if x.get("status") not in STATUS:
                err.append(f"{f.name}:{fid}: status {x.get('status')!r}")
            if x.get("external") not in EXTERNAL:
                err.append(f"{f.name}:{fid}: external {x.get('external')!r}")
            if not x.get("claim"):
                err.append(f"{f.name}:{fid}: empty claim")
            src = str(x.get("source") or "")
            if public:
                also_warn.extend(hub_lines.also_warnings(x))
            if public and src.startswith(("sources/", "ext/")) and eid in ids:
                citations[fid] = (eid, src)
            if not SRC.match(src):
                (err if x.get("status") == "proven" else warn).append(f"{f.name}:{fid}: source {src[:60]!r} not a path/URL")
            elif x.get("status") == "proven" and src.startswith("v1:"):
                warn.append(f"{f.name}:{fid}: proven but source is only v1 memory")
            st = x.get("status")
            if st == "proven" and src.startswith("v1:"):
                err.append(f"{f.name}:{fid}: proven with v1: source (use origin:)")
            elif st == "proven" and SRC.match(src) and not re.match(r"(sources|ext)/", src) and src != MASK and ".repo-" not in fid \
                    and not re.match(r"https://(doi\.org|pub\.orcid\.org|orcid\.org|osf\.io)", src):
                err.append(f"{f.name}:{fid}: proven needs a sources/ or ext/ path:line, got {src[:50]!r}")
            if public and fid.startswith("research-hub.kc-") and src.startswith(source_links.HUB_CLAIMS):
                if not kc_text:
                    kc_text.append(source_links.kc_public_text(ROOT))
                n_lines = (hub_lines.files.get("%s@%s" % (hub_lines.mods.get("sources/research-hub"), hub_lines.sha.get("sources/research-hub"))) or {}).get("knowledge/claims.yaml")
                n_lines = n_lines["n"] if isinstance(n_lines, dict) else n_lines
                if kc_text[0] is None and n_lines is None:
                    warn.append(f"{f.name}:{fid}: kc source {src} not checked: no public claims.yaml text (submodule, gh) and no line count")
                else:
                    why = source_links.kc_source_error(fid, src, kc_text[0], n_lines)
                    if why:
                        err.append(f"{f.name}:{fid}: {why}")
            if st == "stated" and x.get("external") == "ok" and "self-description" not in str(x.get("note", "")):
                err.append(f"{f.name}:{fid}: stated facts must be external caveat/no (or note self-description)")
            if st == "proven" and re.search(r"not located|not found|cannot be proven", str(x.get("note", "")), re.I):
                err.append(f"{f.name}:{fid}: proven but note says the claim is not located in the source")
            if any(EXCLUDED.search(str(s)) for s in [src] + list(x.get("also") or [])):
                err.append(f"{f.name}:{fid}: source is excluded by owner (rules/excluded.yaml)")
            if re.search(r"/raw_data", src + " " + " ".join(map(str, x.get("also") or []))):
                err.append(f"{f.name}:{fid}: source points into a data dump")
            blob = " ".join(str(x.get(k, "")) for k in ("claim", "say_en", "say_ru", "provenance"))
            for m in PII.finditer(blob):
                if not PII_OK.search(m.group(0)) and not ORG_EMAIL.match(m.group(0)):
                    err.append(f"{f.name}:{fid}: possible PII {m.group(0)!r}")
    err.extend(source_links.export_errors(ROOT, citations))
    err.extend(current_state.errors(ents, facts))
    aliases, alias_errors = fact_aliases(fact_rows, facts)
    err.extend(f"rules/id-aliases.yaml: {msg}" for msg in alias_errors)
    for name, types, key in (("strong", LINK_TYPES, "type"), ("weak", WEAK_KINDS, "kind")):
        seen_links = set()
        for l in ld(ROOT / "brain/links" / f"{name}.yaml") or []:
            lk = (l.get("from"), l.get(key), l.get("to"))
            if lk in seen_links:
                msg = f"brain/links/{name}: duplicate link {lk[0]}|{lk[1]}|{lk[2]}"
                # strong: error (merge the pair, keep the verify record); weak: warning (same key may carry different hypotheses)
                (err if name == "strong" and "|".join(map(str, lk)) not in OPEN_STRONG_DUPS else warn).append(msg)
            seen_links.add(lk)
            for k in ("from", "to"):
                if l.get(k) not in ids and l.get(k) not in fids:
                    err.append(f"brain/links/{name}: unknown {k} {l.get(k)!r}")
            if l.get(key) not in types:
                err.append(f"brain/links/{name}: {key} {l.get(key)!r} not in schema ({l.get('from')}→{l.get('to')})")
            if name == "strong" and l.get("status") == "proven" and not re.match(r"(sources|ext)/", str(l.get("source", ""))) and l.get("source") != MASK:
                err.append(f"brain/links/strong: proven {l.get('from')}-{l.get('type')}->{l.get('to')} needs a sources/ or ext/ source, got {str(l.get('source'))[:40]!r}")
            if any(EXCLUDED.search(str(s)) for s in [l.get("source", "")] + list(l.get("evidence") or [])):
                err.append(f"brain/links/{name}: {l.get('from')}->{l.get('to')} cites a source excluded by owner (rules/excluded.yaml)")
            if re.search(r"/raw_data", str(l.get("source", "")) + " ".join(map(str, l.get("evidence") or []))):
                err.append(f"brain/links/{name}: {l.get('from')}->{l.get('to')} points into a data dump")
            m = re.match(re.escape(source_links.HUB_CLAIMS) + r":(\d+(?:-\d+)?)", str(l.get("source", "")))
            if m and hub_lines.check(f"{source_links.HUB_CLAIMS}:{m.group(1)}")[1].startswith("line beyond EOF"):
                err.append(f"brain/links/{name}: {l.get('from')}->{l.get('to')} cites {l.get('source')}, past the end of the public "
                           f"claims.yaml at the pin: a claim only in the closed registry takes `{MASK}` + a private/brain/closed-sources.yaml entry")
            if name == "weak" and not l.get("why"):
                err.append(f"brain/links/weak: {l.get('from')}→{l.get('to')} has no `why`")
        if name == "strong":
            for k in sorted(OPEN_STRONG_DUPS):
                if sum(1 for l in ld(ROOT / "brain/links/strong.yaml") or [] if "|".join(map(str, (l.get("from"), l.get("type"), l.get("to")))) == k) < 2:
                    warn.append(f"tools/check.py: OPEN_STRONG_DUPS lists {k}, which is no longer duplicated: remove it")
    import check_osf_pages
    err.extend(check_osf_pages.check(ROOT))
    for old, target in aliases.items():
        fent[old] = fent[target]
        fext[old] = fext[target]
    pages = 0
    reference_pages = ("company", "glossary", "chronology", "definitions")
    for d in (*(f"pages/{stem}{ext}" for stem in reference_pages for ext in (".md", ".ru.md")), "pages/context",
              "pages/directions", "pages/ideas", "pages/projects", "pages/flows", "pages/people"):
        q = ROOT / d
        for f in ([q] if q.is_file() else sorted(q.glob("*.md")) if q.exists() else []):
            t = f.read_text(); rel = f.relative_to(ROOT)
            if re.match(r"---\n(?:.*\n)*?type:\s*(?:index|reference)\s*\n(?:.*\n)*?---\n", t):
                # index page (generated, ADR-0011) or reference page (glossary, chronology, definitions): no neuron of its
                # own; its fact refs must exist, and a reference page may cite only facts allowed outside (ok | caveat)
                err += page_external(rel, t, fext)
                if re.match(r"---\n(?:.*\n)*?type:\s*reference\s*\n", t):
                    err += state_lines(rel, t, fext)
                    for r in set(re.findall(r"\[\[([a-z0-9][a-z0-9\-\.]*)\]\]", t)):
                        if r not in ids:
                            err.append(f"{rel}: [[{r}]] is not a neuron")
                    if re.search(r"\bTODO\b|\bTBD\b|lorem ipsum|\{\{", t):
                        err.append(f"{rel}: placeholder text")
                for r in set(re.findall(r"\[f:([^\]\s]+)\]", t)):
                    if r not in fent and r != "private":
                        err.append(f"{rel}: fact ref [f:{r}] does not exist")
                err += page_ref_links(f, t, fent)
                continue
            ru = f.name.endswith(".ru.md")
            pages += not ru
            m = re.search(r"^id:\s*(\S+)", t, re.M)
            if not m or m.group(1) not in ids:
                err.append(f"{rel}: frontmatter id missing or unknown")
            for r in set(re.findall(r"\[f:([^\]\s]+)\]", t)):
                if r not in fent and r != "private":  # [f:private] = stub for a non-public fact (ADR-0009 D4)
                    err.append(f"{rel}: fact ref [f:{r}] does not exist")
            err += page_external(rel, t, fext) + page_ref_links(f, t, fent)
            for r in set(re.findall(r"\[\[([a-z0-9][a-z0-9\-\.]*)\]\]", t)):
                if r not in ids:
                    warn.append(f"{rel}: [[{r}]] is not a neuron")
            if re.search(r"\bTODO\b|\bTBD\b|lorem ipsum|\{\{", t):
                err.append(f"{rel}: placeholder text")
            if d not in ("pages/people", "pages/company.md", "pages/company.ru.md"):
                sections = (("## Основания", "## На чём основано"), ("## Что из этого следует", "## К чему ведёт")) if ru else (
                    ("## Built on",), ("## Leads to",))
                for headings in sections:
                    if not any(f"\n{heading}\n" in t for heading in headings):
                        warn.append(f"{rel}: missing section {headings[0]}")
    for f in sorted((ROOT / "publications").glob("*.md")):  # generated index of works: no neuron and no front matter
        err += page_external(f.relative_to(ROOT), f.read_text(), fext)
    cerr, ncon = conflicts(fids, fext, fvis)
    err.extend(cerr)
    if not err:
        if nested and nested_tests("test_fact_metadata.py"):
            err.append("ADR-0010 fact metadata checks failed")
        # ADR-0014 whole-corpus round trip: vnext_corpus.check below (tests/test_migrate_vnext_corpus.py shares its file set)
        import check_constraints
        try:
            err.extend(check_constraints.check(*check_constraints.load()))
        except (KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
            err.append(f"constraint input: {exc}")
    import vnext_corpus  # ADR-0014 step 2: committed v-next copy is current and reverses to the v2 tree
    err.extend(f"vnext: {msg}" for msg in vnext_corpus.check(ROOT)[0])
    err.extend(evidence_events_check(warn))
    err.extend(release_check(warn))
    err.extend(hypotheses_check())
    err.extend(strength_check())
    err.extend(vnext_theses_check(warn))
    err.extend(vnext_support_check(warn))
    err.extend(vnext_events_check(warn))
    err.extend(status_words_check())
    import archive_sources  # ADR-0020 D4: records of outside sources, offline
    serr, swarn = archive_sources.check(ROOT)
    err.extend(f"sources: {m}" for m in serr)
    warn.extend(f"sources: {m}" for m in swarn)
    verr, vwarn = visibility_gate()  # CI runs only `check.py --schema`: the visibility gate must run here too
    err.extend(verr)
    warn.extend(vwarn)
    import grounds  # ADR-0018: input repositories, declared roots, closed keys; the tool's own tests run below
    gerr, gwarn = grounds.memory_part(ROOT)
    err.extend(gerr)
    warn.extend(gwarn)
    import grounds_state  # ADR-0018 C3: the committed snapshot, its journal and docs/data/grounds.json; offline
    gerr, gwarn = grounds_state.verify(ROOT)
    err.extend(gerr)
    warn.extend(gwarn)
    if nested and nested_tests("test_grounds*.py"):
        err.append("grounds graph checks failed")
    import check_properties  # ADR-0017: typed properties of applications, courses, studies
    err.extend(f"properties: {msg}" for msg in check_properties.check(ROOT))
    if nested and nested_tests("test_research_agenda.py"):
        err.append("research agenda checks failed")
    if nested and nested_tests("test_history_routes.py"):
        err.append("study and hypothesis history checks failed")
    if nested and nested_tests("test_evolution.py"):
        err.append("evidence replay checks failed")
    warn.extend(also_warn)
    print(f"schema: {len(ids)} neurons, {len(fids)} facts, {pages} pages, {ncon} conflicts — {len(err)} errors, {len(warn)} warnings")
    for e in err[:60]:
        print("  ERROR", e)
    for w in warn[:15]:
        print("  warn ", w)
    if len(warn) > 15:
        print(f"  … {len(warn) - 15} more warnings")
    return 1 if err else 0


def ci_plan(argv, env):
    """Which extra steps `--schema` runs: a subset of ("tests", "page_drift", "conflicts_index"). Pure, for tests."""
    if env.get("ASRP_CHECK_IN_PYTEST") == "1" or "--schema" not in argv:
        return []
    if env.get("GITHUB_ACTIONS") == "true":
        return ["tests", "page_drift", "conflicts_index"]
    return ["tests"] if "--with-tests" in argv else []


def _run(cmd, env=None, timeout=None):
    try:
        return subprocess.run(cmd, cwd=ROOT, env=env, timeout=timeout, capture_output=True, text=True)
    except (subprocess.TimeoutExpired, OSError) as e:
        return subprocess.CompletedProcess(cmd, 255, "", str(e))


def _is_shallow():
    return _run(["git", "rev-parse", "--is-shallow-repository"]).stdout.strip() != "false"


def _base_ref(env):
    """Ref of the PR base if its commit is available (fetching it if needed), else None."""
    base = env.get("GITHUB_BASE_REF")
    if not base:
        return None
    for ref in (f"origin/{base}", "FETCH_HEAD"):
        if ref == "FETCH_HEAD":
            _run(["git", "fetch", "--no-tags", "--quiet", "--depth=1", "origin", base], timeout=120)
        if _run(["git", "rev-parse", "--verify", "--quiet", ref + "^{commit}"]).returncode == 0:
            return ref
    return None


def ci_extras(argv, env=None):
    """Run the steps of ci_plan; returns a list of error strings (empty = ok). See the module docstring."""
    env = os.environ if env is None else env
    plan, errs = ci_plan(argv, env), []
    if plan and env.get("GITHUB_ACTIONS") == "true":
        print("::group::history", flush=True)
        t = time.time()
        if _is_shallow():
            _run(["git", "fetch", "--no-tags", "--quiet", "--unshallow", "origin"], timeout=300)  # failure is not an error
        print(f"history: {'shallow' if _is_shallow() else 'full'} (fetch {time.time() - t:.0f}s)", flush=True)
        print("::endgroup::", flush=True)
    gh = env.get("GITHUB_ACTIONS") == "true"

    def group(name):
        if gh:
            print(f"::group::{name}", flush=True)

    def endgroup():
        if gh:
            print("::endgroup::", flush=True)

    if "tests" in plan:
        group("unit tests")
        t = time.time()
        try:
            rc = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=ROOT,
                                env={**env, "ASRP_CHECK_IN_PYTEST": "1", IN_SUITE: "1"}, timeout=1200).returncode
        except subprocess.TimeoutExpired:
            rc = None
            errs.append("unit tests timed out after 1200 s (python3 -m unittest discover -s tests)")
        print(f"tests: {'ok' if rc == 0 else 'TIMEOUT' if rc is None else 'FAILED'} in {time.time() - t:.0f}s", flush=True)
        if rc:
            errs.append("unit tests failed (python3 -m unittest discover -s tests)")
        endgroup()
    if "page_drift" in plan:
        group("page_drift")
        t, ref = time.time(), _base_ref(env)
        if not env.get("GITHUB_BASE_REF"):
            print("page_drift skipped: no PR base (GITHUB_BASE_REF unset)")
        elif ref is None:
            print("page_drift skipped: no base history (shallow checkout)")
        else:
            r = _run([sys.executable, "tools/page_drift.py", ref], timeout=300)
            print(r.stdout.rstrip() or "page_drift: no drifted lines")
            if r.returncode:  # warning mode: never fails the job
                print(f"page_drift warning (exit {r.returncode}): {r.stderr.strip()[:300]}")
            print(f"page_drift: {time.time() - t:.0f}s (warning mode)")
        endgroup()
    if "conflicts_index" in plan:
        group("conflicts_index")
        t = time.time()
        if _is_shallow():
            print("conflicts_index skipped: no base history (shallow checkout)")
        else:
            r = _run([sys.executable, "tools/conflicts_index.py", "--check"], timeout=300)
            print(f"conflicts_index --check: {'ok' if r.returncode == 0 else 'FAILED'} in {time.time() - t:.0f}s")
            if r.returncode:
                print((r.stderr or r.stdout).strip()[:500])
                errs.append("rules/conflicts-fact-lines.yaml is out of date or unverifiable: run tools/conflicts_index.py")
        endgroup()
    return errs


NEGATED = re.compile(r"\b(refut\w*|never|not|no|nor|false|wrong|stale|superseded|outdated|older)\b|устарел\w*|опроверг\w*|никогда|\bне\b|неверн\w*|ложн\w*|заявлено", re.I)


def text(paths):
    rules = ld(ROOT / "rules/speech.yaml") or []
    ents = ld(ROOT / "brain/entities.yaml") or []
    facts = {}
    for f in (ROOT / "brain/facts").glob("*.yaml"):
        d = ld(f) or {}
        facts[d.get("entity", f.stem)] = [x for x in d.get("facts") or [] if x.get("status") in ("refuted", "open")]
    names = []
    for e in ents:
        for n in [e.get("name")] + list(e.get("aliases") or []):
            if n and len(str(n)) >= 4:
                names.append((str(n), e["id"]))
    hits = 0
    for p in paths:
        t = sys.stdin.read() if p == "-" else Path(p).read_text(errors="ignore")
        paras, cur, start = [], [], 1
        for i, line in enumerate(t.splitlines() + [""], 1):
            if line.strip() and not re.match(r"\s*([-*|#]|\d+\.)\s", line) or (cur and line.startswith("  ") and line.strip()):
                if not cur:
                    start = i
                cur.append(line.strip())
                continue
            if cur:
                paras.append((start, " ".join(cur))); cur = []
            if line.strip():
                start = i; cur = [line.strip()]
        for ln, line in paras:
            for sent in re.split(r"(?<=[.!?])\s+", line):
                for r in rules:
                    if re.search(r["pattern"], sent, re.I) and not (r.get("unless") and re.search(r["unless"], sent, re.I)) \
                            and not NEGATED.search(sent):
                        hits += 1
                        print(f"{p}:{ln}: [{r['id']}] {sent.strip()[:160]}\n    → {r['say']}")
                low = sent.lower()
                words = set(re.findall(r"\w{5,}", low))
                for eid in dict.fromkeys(eid for n, eid in names if n.lower() in low):  # every neuron named, each once
                    for x in facts.get(eid, []):
                        if len(words & set(re.findall(r"\w{5,}", str(x.get("claim", "")).lower()))) >= 2:
                            print(f"{p}:{ln}: [{x['status']} fact {x['id']}] {str(x.get('claim'))[:140]}\n    → {x.get('say_en', '')}")
    print(f"{hits} speech-rule violations")
    return 1 if hits else 0


def main(a):
    if "--schema" in a or not a:
        if set(a) - {"--schema", "--with-tests"}:
            print("usage: check.py --schema [--with-tests] | --cites | FILE... | -", file=sys.stderr)
            return 2
        rc = schema(nested="tests" not in ci_plan(a, os.environ))
        sys.stdout.flush()
        extra = ci_extras(a)
        for e in extra:
            print("  ERROR", e)
        return 1 if rc or extra else 0
    return cites() if a == ["--cites"] else text(a)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    sys.exit(main(sys.argv[1:]))
