#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""check — keep the brain and any text honest (ADR-0005 D1: no placeholders; discrepancies are caught, not hidden).

    python3 tools/check.py --schema            # validate brain/entities.yaml, brain/facts/, brain/links/, PII patterns; exit 1 on errors
    python3 tools/check.py --cites             # source lines exist and are inside the file (needs sources checked out)
    python3 tools/check.py FILE [FILE...]      # text check: speech rules + mentions of refuted/open facts
    echo "text" | python3 tools/check.py -     # same for stdin (e.g. an article before pushing it to a site)

--cites resolves `sources/...` in this checkout, so check out the pinned submodules first (they are `update = none`):
    git submodule update --init --checkout sources/research-hub sources/knowledge/arcanum12th-documents sources/press ...
`ext/<repo>/...` resolves in ~/.cache/asrp-memory-v2/ext/<repo> (a clone of that repository). Paths that are not checked
out are counted as "not resolvable", not as errors. CI (.github/workflows/lint.yml) checks out no submodules (most are
private) and does not run --cites; it is a local gate before pushing source lines.

Text check prints, per sentence: violated speech rules (rules/speech.yaml) with the honest wording, and for every
neuron mentioned, its refuted/open facts whose wording overlaps the sentence (so the writer can verify).
"""
import re
import subprocess, sys
from pathlib import Path
import yaml

from fact_metadata import SCHEMA_VERSION, fact_aliases, fact_errors
from gen_views import has_card
from source_links import parse as parse_citation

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


ROOT = Path(__file__).resolve().parent.parent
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


def page_ref_links(f: Path, t: str, fent: dict) -> list:
    """Page refs come as `[f:id]` or `[f:id](relative/path/docs/facts/<entity>.md#id)`; the link form must point at the fact's own entity page and anchor."""
    out = []
    rel = f.relative_to(ROOT)
    for r, href in re.findall(r"\[f:([^\]\s]+)\]\(([^)\s]*)\)", t):
        path, _, anchor = href.partition("#")
        if r == "private":
            out.append(f"{rel}: [f:private] must not be a link")
            continue
        want = fent.get(r)
        if want is None:
            continue  # unknown id is reported by the existence check
        if (f.parent / path).resolve() != (ROOT / "docs/facts" / f"{want}.md").resolve():
            out.append(f"{rel}: [f:{r}] link path {path!r} is not docs/facts/{want}.md")
        if anchor not in (r, f"f-{r}"):
            out.append(f"{rel}: [f:{r}] link anchor #{anchor} must be #{r} or #f-{r}")
        card = ROOT / "docs/facts" / f"{want}.md"
        if not card.exists() or f'<a id="{anchor}">' not in card.read_text(encoding="utf-8"):
            out.append(f"{rel}: [f:{r}] has no anchor in docs/facts/{want}.md (no public card)")
    return out


def schema():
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
    fext = {}  # fact id -> external (ok | caveat | no); reference pages may cite only ok | caveat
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
            if x.get("status") not in STATUS:
                err.append(f"{f.name}:{fid}: status {x.get('status')!r}")
            if x.get("external") not in EXTERNAL:
                err.append(f"{f.name}:{fid}: external {x.get('external')!r}")
            if not x.get("claim"):
                err.append(f"{f.name}:{fid}: empty claim")
            src = str(x.get("source") or "")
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
            if st == "stated" and x.get("external") == "ok" and "self-description" not in str(x.get("note", "")):
                err.append(f"{f.name}:{fid}: stated facts must be external caveat/no (or note self-description)")
            if st == "proven" and re.search(r"not located|not found|cannot be proven", str(x.get("note", "")), re.I):
                err.append(f"{f.name}:{fid}: proven but note says the claim is not located in the source")
            if any(EXCLUDED.search(str(s)) for s in [src] + list(x.get("also") or [])):
                err.append(f"{f.name}:{fid}: source is excluded by owner (rules/excluded.yaml)")
            if re.search(r"/raw_data", src + " " + " ".join(map(str, x.get("also") or []))):
                err.append(f"{f.name}:{fid}: source points into a data dump")
            if not x.get("origin"):
                warn.append(f"{f.name}:{fid}: no origin")
            blob = " ".join(str(x.get(k, "")) for k in ("claim", "say_en", "say_ru", "provenance"))
            for m in PII.finditer(blob):
                if not PII_OK.search(m.group(0)) and not ORG_EMAIL.match(m.group(0)):
                    err.append(f"{f.name}:{fid}: possible PII {m.group(0)!r}")
    err.extend(source_links.export_errors(ROOT, citations))
    aliases, alias_errors = fact_aliases(fact_rows, facts)
    err.extend(f"rules/id-aliases.yaml: {msg}" for msg in alias_errors)
    for name, types, key in (("strong", LINK_TYPES, "type"), ("weak", WEAK_KINDS, "kind")):
        for l in ld(ROOT / "brain/links" / f"{name}.yaml") or []:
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
            if name == "weak" and not l.get("why"):
                err.append(f"brain/links/weak: {l.get('from')}→{l.get('to')} has no `why`")
    import check_osf_pages
    err.extend(check_osf_pages.check(ROOT))
    for old, target in aliases.items():
        fent[old] = fent[target]
        fext[old] = fext[target]
    pages = 0
    for d in ("pages/company.md", "pages/glossary.md", "pages/chronology.md", "pages/definitions.md", "pages/definitions.ru.md", "pages/context",
              "pages/directions", "pages/ideas", "pages/projects", "pages/flows", "pages/people"):
        q = ROOT / d
        for f in ([q] if q.is_file() else sorted(q.glob("*.md")) if q.exists() else []):
            t = f.read_text(); rel = f.relative_to(ROOT)
            if re.match(r"---\n(?:.*\n)*?type:\s*(?:index|reference)\s*\n(?:.*\n)*?---\n", t):
                # index page (generated, ADR-0011) or reference page (glossary, chronology, definitions): no neuron of its
                # own; its fact refs must exist, and a reference page may cite only facts allowed outside (ok | caveat)
                if re.match(r"---\n(?:.*\n)*?type:\s*reference\s*\n", t):
                    for r in sorted(set(re.findall(r"\[f:([^\]\s]+)\]", t))):
                        if r in fext and fext[r] not in ("ok", "caveat"):
                            err.append(f"{rel}: reference page cites [f:{r}] with external: {fext[r]}")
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
            pages += 1
            m = re.search(r"^id:\s*(\S+)", t, re.M)
            if not m or m.group(1) not in ids:
                err.append(f"{rel}: frontmatter id missing or unknown")
            for r in set(re.findall(r"\[f:([^\]\s]+)\]", t)):
                if r not in fent and r != "private":  # [f:private] = stub for a non-public fact (ADR-0009 D4)
                    err.append(f"{rel}: fact ref [f:{r}] does not exist")
            err += page_ref_links(f, t, fent)
            for r in set(re.findall(r"\[\[([a-z0-9][a-z0-9\-\.]*)\]\]", t)):
                if r not in ids:
                    warn.append(f"{rel}: [[{r}]] is not a neuron")
            if re.search(r"\bTODO\b|\bTBD\b|lorem ipsum|\{\{", t):
                err.append(f"{rel}: placeholder text")
            if d not in ("pages/people", "pages/company.md"):
                for sec in ("## Built on", "## Leads to"):
                    if sec not in t:
                        warn.append(f"{rel}: missing section {sec}")
    if not err:
        if subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests",
                           "-p", "test_fact_metadata.py"], cwd=ROOT).returncode:
            err.append("ADR-0010 fact metadata checks failed")
        run = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests",
                              "-p", "test_migrate_vnext_corpus.py"], cwd=ROOT)
        if run.returncode:
            err.append("ADR-0014 corpus round trip failed")
        import check_constraints
        try:
            err.extend(check_constraints.check(*check_constraints.load()))
        except (KeyError, TypeError, ValueError, yaml.YAMLError) as exc:
            err.append(f"constraint input: {exc}")
    import check_properties  # ADR-0017: typed properties of applications, courses, studies
    err.extend(f"properties: {msg}" for msg in check_properties.check(ROOT))
    agenda_tests = ROOT / "tests/test_research_agenda.py"
    if subprocess.run([sys.executable, "-IBS", str(agenda_tests)], cwd=ROOT).returncode:
        err.append("research agenda checks failed")
    print(f"schema: {len(ids)} neurons, {len(fids)} facts, {pages} pages — {len(err)} errors, {len(warn)} warnings")
    for e in err[:60]:
        print("  ERROR", e)
    for w in warn[:15]:
        print("  warn ", w)
    if len(warn) > 15:
        print(f"  … {len(warn) - 15} more warnings")
    return 1 if err else 0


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
                for n, eid in names:
                    if n.lower() in low:
                        words = set(re.findall(r"\w{5,}", low))
                        for x in facts.get(eid, []):
                            if len(words & set(re.findall(r"\w{5,}", str(x.get("claim", "")).lower()))) >= 2:
                                print(f"{p}:{ln}: [{x['status']} fact {x['id']}] {str(x.get('claim'))[:140]}\n    → {x.get('say_en', '')}")
                        break
    print(f"{hits} speech-rule violations")
    return 1 if hits else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(schema() if not a or a == ["--schema"] else cites() if a == ["--cites"] else text(a))
