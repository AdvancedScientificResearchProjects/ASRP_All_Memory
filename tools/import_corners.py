#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""Import the TOP LAYER of the knowledge corners into memory (ADR-0006 D1, D12; knowledge standard §11).

    python3 tools/import_corners.py <research-hub checkout with studies/ pinned to their corners> [--check]

Memory reads corners; it never copies them. For each corner (the hub's own `knowledge/` and every
`studies/<slug>/knowledge/`) it writes, on the corner's neuron:
  <entity>.k-thesis        the corner thesis (stated)
  <entity>.k-evidence      one summary fact: findings by E0–E4, critical premises, weak critical supports
  <entity>.k-<premise-id>  every CRITICAL premise, with the strongest evidence level it rests on
Findings stay in the corner; facts point to them by global id (`<corner>:<id>`) in `origin` and `note`.
Every fact is `stated` / `external: no` — the corners are agent-verified only (ADR-0006 D8).
Corners under an owner exclusion (rules/excluded.yaml) are skipped.
Hub claims (knowledge/claims.yaml, ADR-0007 D3): every claim → fact `research-hub.kc-<claim>`; corner pairs that agree
or disagree on a claim → one strong link each (`supports` / `contradicts`, stated) in brain/links/strong.yaml.
Re-running replaces all `<entity>.k-*` / `kc-*` facts and the generated link block (idempotent).

    python3 tools/import_corners.py --content <slug>=<corner checkout> ...   (content hubs, standard 1.2, ADR-0008)

Content hubs (school, media, press, ecosystem map; slugs in CONTENT): per corner `<entity>.k-corpus` (counts from the
files), `.k-evidence`, `.k-bridges` (links_research of the document records, counted), `.k-checks` (repository checks,
A11), `.k-claims` (registry summary) and one `<entity>.kc-<claim>` per hub claim whose semantic check PASSED; failed
claims are never imported, and passing claims about commerce, money, IP, legal or named people (ROUTE) go to
owner/proposals instead. No fact per document or finding. Links: corner → channel; research ↔ corner from research
members of passing claims (explains → describes; qualifies/undermines/supports → research → corner; same → weak);
corner ↔ corner only as weak hypotheses (shared research claims, shared outside figures). Origin agent:<day>. Sources are paths under sources/research-hub/;
they resolve once the hub pin is bumped to a commit that contains the corners.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import yaml

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ["E0", "E1", "E2", "E3", "E4"]
ENTITY = {  # corner slug → memory neuron id (existing neurons where they exist)
    "axionetic-art": "asrp-art",
}
NEW = {  # corners without a neuron yet
    "research-hub": ("ASRP research hub (studies + reports)", "Хаб исследований ASRP (исследования + отчёты)", "project"),
}
TODAY = "2026-12-07"
MARK = "# --- knowledge-corner import (tools/import_corners.py, ADR-0006): generated below, do not edit ---\n"


class Y12(yaml.SafeLoader):
    pass


Y12.yaml_implicit_resolvers = {k: [(t, r) for t, r in v if t != "tag:yaml.org,2002:bool"]
                               for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
Y12.add_implicit_resolver("tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"), list("tTfF"))


def line_of(path: Path, needle: str) -> int:
    for i, l in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"\bid:\s*['\"]?" + re.escape(needle) + r"['\"]?\s*$", l):
            return i
    return 1


def corner_facts(slug: str, rel: str, kdir: Path, ent: str) -> list[dict]:
    arg = yaml.load((kdir / "argument.yaml").read_text(encoding="utf-8"), Loader=Y12)
    fnd = {f["id"]: f for f in yaml.load((kdir / "findings.yaml").read_text(encoding="utf-8"), Loader=Y12)["findings"]}
    srcs = {x["id"]: x for x in yaml.load((kdir / "sources.yaml").read_text(encoding="utf-8"), Loader=Y12)["sources"]}
    failed = lambda f: (f.get("verification") or {}).get("semantic") == "fail"
    src = lambda key: f"sources/research-hub/{rel}knowledge/argument.yaml:{line_of(kdir / 'argument.yaml', key)}"
    th = arg["thesis"]
    out = [{
        "id": f"{ent}.k-thesis", "claim": th["claim_en"], "status": "stated", "source": src(th["id"]),
        "as_of": TODAY, "checked": TODAY, "external": "no",
        "say_en": th["claim_en"], "say_ru": th["claim_ru"],
        "note": f"Thesis of knowledge corner {slug} (asrp-knowledge/1.0), global id {slug}:{th['id']}.",
        "supersedes": None, "origin": f"corner:{slug}:{th['id']}"}]
    lv = {l: 0 for l in LEVELS}
    for f in fnd.values():
        lv[f.get("evidence_level", "E0")] += 1
    crit = [p for p in arg.get("premises", []) if p.get("critical")]
    weak = 0
    for p in crit:
        sup = [r["finding"] for r in p.get("rests_on", []) if r.get("relation") == "supports"]
        und = [r["finding"] for r in p.get("rests_on", []) if r.get("relation") == "undermines"]
        levels = [fnd[x].get("evidence_level", "E0") for x in sup if x in fnd and not failed(fnd[x])]
        best = max(levels, key=LEVELS.index) if levels else "none"
        weak += best in ("E0", "E1", "none")
        out.append({
            "id": f"{ent}.k-{p['id'].removeprefix('p-')}"[:120], "claim": p["claim_en"], "status": "stated",
            "source": src(p["id"]), "as_of": TODAY, "checked": TODAY, "external": "no",
            "say_en": f"Critical premise; strongest support {best} ({len(sup)} supporting, {len(und)} undermining findings).",
            "say_ru": f"Критичная посылка; самая сильная опора {best} (поддерживают {len(sup)}, подрывают {len(und)} выводов).",
            "note": f"Global id {slug}:{p['id']}; supports: " + ", ".join(f"{slug}:{x}" for x in sup[:12])
                    + (" …" if len(sup) > 12 else ""),
            "supersedes": None, "origin": f"corner:{slug}:{p['id']}"})
    core = [f for f in fnd.values() if f.get("tier") == "core"]
    core_src = sum(1 for f in core if f.get("basis") == "source-text")
    nfail = sum(1 for f in fnd.values() if failed(f))
    summary = (f"Knowledge corner {slug}: {len(fnd)} findings (" + ", ".join(f"{k} {v}" for k, v in lv.items())
               + f"); {len(crit)} critical premises, {weak} of them rest only on E0–E1; core {len(core)} "
               f"({core_src} on the source's own text); {nfail} failed the strict check.")
    out.insert(1, {
        "id": f"{ent}.k-evidence", "claim": summary, "status": "stated",
        "source": f"sources/research-hub/{rel}knowledge/findings.yaml:1", "as_of": TODAY, "checked": TODAY,
        "external": "no", "say_en": summary,
        "say_ru": f"Уголок знаний {slug}: {len(fnd)} выводов (" + ", ".join(f"{k} {v}" for k, v in lv.items())
                  + f"); критичных посылок {len(crit)}, из них {weak} держатся только на E0–E1; ядро {len(core)} "
                  f"(на тексте источника {core_src}); строгую проверку не прошли {nfail}.",
        "note": "All semantic checks are agent-made; human spot check pending (ADR-0006 D8).",
        "supersedes": None, "origin": f"corner:{slug}"})
    used = {e.get("source") for f in core for e in f.get("evidence") or []} & set(srcs)
    if used:
        own = sum(1 for x in used if srcs[x].get("kind") in ("internal-experiment", "own-publication")
                  or srcs[x].get("publisher_affiliation") == "asrp-affiliated")
        ap = [srcs[x]["appraisal"] for x in used if srcs[x].get("appraisal")]
        cnt = lambda key: ", ".join(f"{k} {v}" for k, v in sorted(__import__("collections").Counter(a.get(key) for a in ap).items()))
        fu = [srcs[x]["followup"]["status"] for x in used if srcs[x].get("followup")]
        fus = ", ".join(f"{k} {v}" for k, v in sorted(__import__("collections").Counter(fu).items())) or "none"
        txt = (f"Core of {slug} rests on {len(used)} sources, {own} of them ASRP's own; appraised {len(ap)} "
               f"(read: {cnt('basis')}; source level: {cnt('level')}; citation fidelity: {cnt('citation_fidelity')}); "
               f"follow-up: {fus}.")
        out.append({"id": f"{ent}.k-sources", "claim": txt, "status": "stated",
                    "source": f"sources/research-hub/{rel}knowledge/sources.yaml:1", "as_of": TODAY, "checked": TODAY,
                    "external": "no", "say_en": txt,
                    "say_ru": f"Ядро {slug} опирается на {len(used)} источников, из них собственных ASRP {own}; оценено {len(ap)} "
                              f"(прочитано: {cnt('basis')}; уровень источников: {cnt('level')}; верность цитирования: "
                              f"{cnt('citation_fidelity')}); судьба источников: {fus}.",
                    "note": "ADR-0007 D7–D8; agent appraisals with a default-reject check, no human review yet.",
                    "supersedes": None, "origin": f"corner:{slug}"})
    ctx = th.get("context") or {}
    if ctx.get("summary_en"):
        lines = (kdir / "argument.yaml").read_text(encoding="utf-8").splitlines()
        at = next(i for i, l in enumerate(lines, 1) if l.lstrip().startswith("summary_en:"))
        out.append({"id": f"{ent}.k-context", "claim": ctx["summary_en"], "status": "stated",
                    "source": f"sources/research-hub/{rel}knowledge/argument.yaml:{at}", "as_of": TODAY, "checked": TODAY, "external": "no",
                    "say_en": ctx["summary_en"], "say_ru": ctx.get("summary_ru") or ctx["summary_en"],
                    "note": f"Independent literature for the thesis: {len(ctx.get('for') or [])} for, "
                            f"{len(ctx.get('against') or [])} against (ADR-0007 D8; a sample, not a full review).",
                    "supersedes": None, "origin": f"corner:{slug}:{th['id']}"})
    return out


LINK_MARK = "# --- knowledge-claims import (tools/import_corners.py, ADR-0007 D3): generated below, do not edit ---\n"
AGREE, DISAGREE = ("same", "supports"), ("undermines",)


def claim_span(lines: list[str], cid: str) -> tuple[int, int] | None:
    """1-based (first, last) line of claim `cid`: its `- id:` line to the line before the next record, trailing blanks cut."""
    from source_links import claim_ranges
    return claim_ranges("\n".join(lines)).get(cid)


def closed_locator(hub: Path, cp: Path, cid: str, root: Path = ROOT) -> str | None:
    """Permalink `…/blob/<sha>/knowledge/claims.yaml#La-Lb` of claim `cid` in the checkout `hub`. None (the caller warns) unless
    the checkout is a clone of a github.com repository that is NOT public (rules/public-repos.yaml), claims.yaml is
    clean and HEAD is reachable from a remote branch (so the permalink resolves and shows what was read)."""
    import subprocess
    git = lambda *a: subprocess.run(["git", "-C", str(hub), *a], capture_output=True, text=True).stdout.strip()
    m = re.match(r"(?:https?://github\.com/|git@github\.com:)([\w.-]+/[\w.-]+?)(?:\.git)?$", git("remote", "get-url", "origin"))
    sha = git("rev-parse", "HEAD")
    public = {r.lower() for r in (yaml.safe_load((root / "rules/public-repos.yaml").read_text(encoding="utf-8")) or {}).get("public") or []}
    if not m or not re.fullmatch(r"[0-9a-f]{40}", sha) or m.group(1).split("/")[1].lower() in public:
        return None
    if git("status", "--porcelain", "--", "knowledge/claims.yaml") or not git("branch", "-r", "--contains", "HEAD"):
        return None
    span = claim_span(cp.read_text(encoding="utf-8").splitlines(), cid)
    if not span:
        return None
    return f"https://github.com/{m.group(1)}/blob/{sha}/knowledge/claims.yaml#L{span[0]}" + (f"-L{span[1]}" if span[1] > span[0] else "")


def write_private_facts(pf: Path, facts: list[dict]) -> None:
    """Merge closed hub-claim facts into private/brain/facts/research-hub.yaml by id. A new file is `visibility: internal`.
    An existing fact with the same id is kept when its permalink range is unchanged, else updated field by field
    (`{**old, **new}`: manual fields survive)."""
    pd = (yaml.safe_load(pf.read_text(encoding="utf-8")) if pf.exists() else None) or \
        {"entity": "research-hub", "visibility": "internal", "facts": []}
    have = {f["id"]: i for i, f in enumerate(pd.setdefault("facts", []))}
    for f in facts:
        i = have.get(f["id"])
        if i is None:
            pd["facts"].append(f)
        elif str(pd["facts"][i].get("source", "")).split("#")[-1] != f["source"].split("#")[-1]:
            pd["facts"][i] = {**pd["facts"][i], **f}
    pf.parent.mkdir(parents=True, exist_ok=True)
    pf.write_text(yaml.safe_dump(pd, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")


def _public_range_holds(source, ids, pub: dict) -> bool:
    m = re.fullmatch(r"sources/research-hub/knowledge/claims\.yaml:(\d+)(?:-(\d+))?", str(source or ""))
    if not m:
        return False
    a = int(m.group(1))
    b = int(m.group(2) or a)
    return any(i in pub and a <= pub[i][0] <= b for i in ids)


def claims_import(hub: Path, ent_of: dict[str, str], root: Path = ROOT, public_text: str | None = None,
                  closed: dict | None = None, existing: dict | None = None, existing_facts: dict | None = None,
                  private_facts: list | None = None) -> tuple[list[dict], list[dict] | None]:
    """Hub claim registry → facts on `research-hub` + strong links between study neurons.

    A claim joins findings of several corners. Two corners AGREE on a claim when both have members with relation
    same/supports; they DISAGREE when one supports it and the other undermines it. One link per corner pair and
    relation (`supports` for agreement, `contradicts` for disagreement), listing the claim ids in `note`.
    Everything is stated: the registry is agent-made (ADR-0006 D8).

    Link sources (ADR-0009 D9): each claim is looked up BY ID in the PUBLIC claims.yaml at the pin (`public_text`); the link
    cites the first public claim with its public range (`- id:` line .. `relation:` line of the last member of the two
    corners). When none of its claims is public the source is `closed ASRP materials` and the closed permalink goes to
    `closed` as {`strong:<from>|<type>|<to>`: {source: url}}. A link in `existing` ({(from, type, to): record}) that is
    already masked, or cites a public range holding one of its claims, is kept as it is. Without `public_text` nothing can
    be decided: links are returned as None and the caller leaves the generated link block untouched.

    Facts `research-hub.kc-<slug>` follow the same rule: written only for a claim found by id in the public text, citing
    `claims.yaml:<line of its `- id:`>`; a fact in `existing_facts` ({id: fact}) that already cites that line is kept as it is
    (dates included). A claim that is not public gets no public fact: with a closed locator it is appended to `private_facts`
    (the caller writes private/brain/facts/research-hub.yaml), else skipped with a warning. Without `public_text` the facts in
    `existing_facts` are returned untouched and no new one is written."""
    from closed_sources import MASK
    from source_links import HUB_CLAIMS, claim_ranges, link_range
    existing = existing or {}
    cp = hub / "knowledge" / "claims.yaml"
    if not cp.exists():   # no input: keep what is there (old facts, link block untouched)
        return list((existing_facts or {}).values()), None
    claims = yaml.load(cp.read_text(encoding="utf-8"), Loader=Y12)["claims"]
    pub = claim_ranges(public_text) if public_text is not None else None
    existing_facts = existing_facts or {}
    facts, pairs = [], {}
    for cl in claims:
        rel = {}
        for m in cl.get("members") or []:
            corner = m["finding"].split(":", 1)[0]
            rel.setdefault(corner, set()).add(m.get("relation", "same"))
        corners = sorted(c for c in rel if c in ent_of)
        pro = [c for c in corners if rel[c] & set(AGREE)]
        con = [c for c in corners if rel[c] & set(DISAGREE)]
        qual = [c for c in corners if c not in pro and c not in con]
        verdict = "contested" if con and pro else ("supported" if pro else "qualified")
        lv = "; ".join(x for x in [f"agree: {', '.join(pro)}" if pro else "", f"undermine: {', '.join(con)}" if con else "",
                                   f"qualify: {', '.join(qual)}" if qual else ""] if x)
        lv_ru = "; ".join(x for x in [f"согласны: {', '.join(pro)}" if pro else "", f"подрывают: {', '.join(con)}" if con else "",
                                      f"уточняют: {', '.join(qual)}" if qual else ""] if x)
        fid = f"research-hub.kc-{cl['id'].removeprefix('c-')}"[:120]
        fact = {
            "id": fid, "claim": cl["claim_en"], "status": "stated",
            "source": f"{HUB_CLAIMS}:{pub[cl['id']][0]}" if pub is not None and cl["id"] in pub else None, "as_of": TODAY, "checked": TODAY, "external": "no",
            "say_en": f"Cross-study claim ({verdict}, {len(corners)} studies): {cl['claim_en']} — {lv}.",
            "say_ru": f"Утверждение нескольких исследований ({ {'contested': 'спорное', 'supported': 'согласованное', 'qualified': 'уточнённое'}[verdict]}, "
                      f"исследований {len(corners)}): {cl['claim_ru']} — {lv_ru}.",
            "note": f"Hub claim registry {cl['id']} (ADR-0007 D3); members are findings in the study corners, by global id.",
            "supersedes": None, "origin": f"hub-claim:{cl['id']}"}
        old = existing_facts.get(fid)
        if pub is None:
            if old:
                facts.append(old)
        elif fact["source"]:
            same = old and old.get("source") == fact["source"] and all(
                old.get(k) == fact[k] for k in fact if k not in ("as_of", "checked"))
            facts.append(old if same else fact)
        else:
            loc = closed_locator(hub, cp, cl["id"], root)
            if loc and private_facts is not None:
                private_facts.append({**fact, "source": loc})
            else:
                print(f"warning: hub claim {cl['id']} is not in the public registry: no public fact {fid}"
                      f"{'' if loc else ' (no usable closed locator)'}; it belongs in private/brain/facts/research-hub.yaml")
        for i, a in enumerate(corners):
            for b in corners[i + 1:]:
                if a in pro and b in pro:
                    pairs.setdefault((a, b, "supports"), []).append(cl["id"])
                if (a in pro and b in con) or (a in con and b in pro):
                    pairs.setdefault((a, b, "contradicts"), []).append(cl["id"])
    if pub is None:
        return facts, None
    links = []
    for (a, b, typ), ids in sorted(pairs.items()):
        key = (ent_of[a], typ, ent_of[b])
        old = existing.get(key)
        if old and (old.get("source") == MASK or _public_range_holds(old.get("source"), ids, pub)):
            links.append(old)   # settled by an earlier reviewed run: never rewritten, never unmasked
            continue
        first = next((i for i in ids if i in pub), None)
        if first:
            x, y = link_range(public_text, first, {a, b})
            source = f"sources/research-hub/knowledge/claims.yaml:{x}" + (f"-{y}" if y > x else "")
        else:
            source = MASK
            loc = closed_locator(hub, cp, ids[0], root)
            if closed is not None and loc:
                closed[f"strong:{key[0]}|{typ}|{key[2]}"] = {"source": loc}
            else:
                print(f"warning: no claim of link {key[0]} {typ} {key[2]} is in the public registry; masked"
                      f"{'' if loc else ' (no usable closed locator)'}: add its locator to private/brain/closed-sources.yaml")
        open_ids = [i for i in ids if i in pub]   # a closed claim id is descriptive: only public ids are named (ADR-0009 D9)
        names = open_ids[:8] + ([MASK] if len(open_ids) < len(ids) else [])
        links.append({"from": key[0], "type": typ, "to": key[2], "source": source, "status": "stated",
                      "origin": "hub-claims:" + TODAY,
                      "note": (f"{'agree' if typ == 'supports' else 'disagree'} on {len(ids)} hub claim(s): "
                               + ", ".join(names) + (" …" if len(open_ids) > 8 else ""))})
    return facts, links


# ---------------------------------------------------------------------------------------------------------------------
# Content hubs (knowledge standard 1.2, ADR-0008): school, media, press, ecosystem map.
# ---------------------------------------------------------------------------------------------------------------------
BLOCK_END = "# --- end of generated block ---\n"   # keeps hand-kept records that follow a block out of its replacement
BLOCK_RE = re.compile(r"^# --- (?:.* do not edit|end of generated block) ---\n", re.M)


def _ident(r: dict) -> tuple:
    return (r["id"],) if "id" in r else (r.get("from"), r.get("type") or r.get("kind"), r.get("to"))


def refuse_duplicates(text: str, items: list[dict], path) -> None:
    """No marker to replace: appending would duplicate records that are already in the file, so stop instead."""
    data = yaml.safe_load(text) or []
    have = {_ident(r) for r in (data.get("facts") or [] if isinstance(data, dict) else data)}
    clash = [_ident(i) for i in items if _ident(i) in have]
    if clash:
        raise SystemExit(f"{path}: generated-block marker is missing and {len(clash)} generated records are already in the file "
                         f"(first: {clash[0]}); restore the marker at the start of the block (and {BLOCK_END.strip()} after it) "
                         f"or delete those records, then run again")


def check_block(path: Path, mark: str, items: list[dict]) -> None:
    """Dry run of put_block: stop (before anything is written) if the file has no marker but already holds these records."""
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    if mark not in text:
        refuse_duplicates(text, items, path)


def put_block(path: Path, mark: str, items: list[dict], end: bool = False) -> None:
    """Replace the generated block that starts with `mark` (up to the end marker, the next generated block or EOF);
    other text stays. With no items the marker stays (an empty block), so the next run still finds it."""
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    body = mark + (yaml.safe_dump(items, allow_unicode=True, sort_keys=False, width=120) if items else "")
    i = text.find(mark)
    if i >= 0:   # replace in place, so the order of blocks stays stable
        nxt = BLOCK_RE.search(text, i + len(mark))
        text = text[:i] + body + (text[nxt.start():] if nxt else "")
    elif not items:
        return
    else:
        refuse_duplicates(text, items, path)
        text = text.rstrip("\n") + "\n" + body + (BLOCK_END if end else "")
    path.write_text(text, encoding="utf-8")
    yaml.safe_load(path.read_text(encoding="utf-8"))  # must still parse


def check_blocks(plan: dict, lp: Path, links: list[dict] | None) -> None:
    if links is not None:
        check_block(lp, LINK_MARK, links)
    for fp, (ent, items) in plan.items():
        check_block(fp, MARK, items)


def write_blocks(plan: dict) -> None:
    """Facts path of main(): one generated block per entity file, replaced in place (hand-kept facts stay)."""
    for fp, (ent, items) in plan.items():
        if not fp.exists():
            fp.write_text(f"entity: {ent}\nfacts:\n", encoding="utf-8")
        put_block(fp, MARK, items)


CONTENT_DAY = "2026-12-09"   # day of the first content import: only adopt_legacy matches on it
CONTENT_MARK = "# --- content-corner import (tools/import_corners.py --content, ADR-0008): generated below, do not edit ---\n"


def link_mark(slug: str) -> str:
    """Start marker of the link block of one content corner (one pair of markers per corner in strong.yaml and weak.yaml)."""
    return f"# --- content-corner links: {slug} (tools/import_corners.py --content, ADR-0008): generated below, do not edit ---\n"
# corner slug → (memory neuron, path of the corner repo inside memory, new-neuron spec or None, parent link or None)
CONTENT = {
    "arcanum12th-documents": ("arcanum12th-documents", "sources/knowledge/arcanum12th-documents",
                              ("Arcanum12th school documents (texts of the school; knowledge corner)",
                               "Документы школы Arcanum12th (тексты школы; уголок знаний)", ["school documents"]),
                              ("part_of", "arcanum12th-education")),
    "media-documents": ("media-documents", "sources/knowledge/media-documents",
                        ("ASRP.media documents (articles and interviews; knowledge corner)",
                         "Документы ASRP.media (статьи и интервью; уголок знаний)", ["ASRP.media documents"]),
                        ("part_of", "asrp-media")),
    "press": ("asrp-press", "sources/press",
              ("Press corpus about ASRP (asrp.press: outside press pieces 2021-2024; knowledge corner `press`)",
               "Корпус прессы об ASRP (asrp.press: публикации сторонних изданий 2021-2024; уголок знаний `press`)",
               ["asrp.press", "press corner", "press mentions"]),
              ("describes", "asrp")),
    "ecosystem-map": ("asrp-ecosystem-map", "sources/ecosystem-map", None, None),
    # corners added 2026-12-13 (owner agreed); the optional 4th item of the spec is the direction of the new neuron
    "patents-hub": ("patents-hub-documents", "sources/legal/patents-hub",
                    ("Patents hub documents (application records and texts; knowledge corner `patents-hub`)",
                     "Документы патентного хаба (записи и тексты заявок; уголок знаний `patents-hub`)",
                     ["patents hub documents"], "business-ip"),
                    ("describes", "patent-portfolio")),
    "science-documents": ("science-documents", "sources/science-documents",
                          ("ASRP.science documents (journal articles; knowledge corner `science-documents`)",
                           "Документы ASRP.science (статьи журнала; уголок знаний `science-documents`)",
                           ["journal documents", "ASRP_ASRP.science_Documents"], "science"),
                          ("part_of", "asrp-science")),
    "courses-hub": ("courses-hub-documents", "sources/courses-hub",
                    ("Courses hub documents (the hub's own documents; knowledge corner `courses-hub`)",
                     "Документы хаба курсов (собственные документы хаба; уголок знаний `courses-hub`)",
                     ["courses hub documents"], "education"),
                    None),
    "commerce-hub": ("commerce-hub-documents", "sources/commerce-hub",
                     ("Commerce hub documents (Body Food System project documents; knowledge corner `commerce-hub`)",
                      "Документы коммерческого хаба (документы проекта Body Food System; уголок знаний `commerce-hub`)",
                      ["commerce hub documents"], "commerce"),
                     ("describes", "body-food-system")),
    "partnerships-hub": ("partnerships-hub-documents", "sources/partnerships-hub",
                         ("Partnerships hub documents (partner engineering records; knowledge corner `partnerships-hub`)",
                          "Документы хаба партнёрств (инженерные записи по партнёрам; уголок знаний `partnerships-hub`)",
                          ["partnerships hub documents"], None),
                         ("describes", "private:partnerships_parent")),  # client neuron id lives in private/ (ADR-0009)
}
STUDY_ENTITY = {"axionetic-art": "asrp-art"}   # research corner slug → neuron, where they differ (as ENTITY above)
# Passing hub claims that touch commerce, money, IP or how named people are titled/credited: owner proposals, not facts
# (AGENTS.md laws; owner/proposals/content-corners-2026-12-09.md). Explicit, so the routing is reviewable.
ROUTE = {
    "arcanum12th-documents": {"c-commercial-frame": "commerce: paid offers and prices of courses and services"},
    "media-documents": {
        "c-same-answer-under-two-speakers": "people: which named speaker a published answer belongs to",
        "c-banchenko-market-name-two-meanings": "money: a market of goods tied to NFT research funding",
        "c-patent-mentions-unverified": "patents: application wording in interviews",
        "c-states-of-consciousness-recordable-and-tradable": "commerce: states of consciousness as priced goods",
        "c-asrp-art-framing-escalates-over-time": "commerce: pricing artworks by measured impact",
    },
    # "*" routes every passing claim of the corner (the whole corner is an owner topic)
    "patents-hub": {"*": "patents: application records and texts (AGENTS.md law: patents go to the owner)"},
    "partnerships-hub": {"*": "legal and people: partner contracts, a partner company and its engineering records"},
    "commerce-hub": {"*": "commerce: documents of a commercial product"},
    "courses-hub": {
        "c-effect-claims-sit-in-five-courses": "health: what a course says about effects on body, health or abilities",
        "c-safety-rules-vs-lesson-wording": "health: what a course says about effects on body, health or abilities",
        "c-titles-promise-beyond-lessons": "health: what a course says about effects on body, health or abilities",
        "c-extrasensory-title-vs-honest-frame": "health: what a course says about effects on body, health or abilities",
        "c-extrasensory-health-boundary-firm": "health: what a course says about effects on body, health or abilities",
        "c-extrasensory-unsourced-body-mechanisms": "health: what a course says about effects on body, health or abilities",
        "c-lessons-firmer-than-own-briefs": "health: what a course says about effects on body, health or abilities",
        "c-lucid-quarantines-ecosystem-health-claims": "health: what a course says about effects on body, health or abilities",
        "c-lucid-modest-and-sleep-first": "health: what a course says about effects on body, health or abilities",
        "c-breathing-promising-not-treatment": "health: what a course says about effects on body, health or abilities",
        "c-breathing-inherited-energy-fragment": "health: what a course says about effects on body, health or abilities",
        "c-breathing-unsourced-mechanisms": "health: what a course says about effects on body, health or abilities",
        "c-bodybuilding-boundary-and-red-flags": "health: what a course says about effects on body, health or abilities",
        "c-bodybuilding-lessons-unsourced-effects": "health: what a course says about effects on body, health or abilities",
        "c-bodybuilding-cites-reviews-with-caveats": "health: what a course says about effects on body, health or abilities",
        "c-artifacts-tradition-claims-untested": "health: what a course says about effects on body, health or abilities",
        "c-uap-exotic-claims-graded-low": "people: a named public claimant's account and how the course grades it",
    },
    "science-documents": {
        "c-patent-wording-application-not-granted": "patents: application wording in journal articles",
        "c-ethics-and-consent-not-on-record": "legal: ethics approval and consent",
    },
    "press": {
        "c-banchenko-titles-vary": "people: how a named person is titled",
        "c-banchenko-credited-as-author-of-interviews": "people: authorship credits of named persons",
        "c-asrp-research-retold-by-asrp-voices": "people: roles and bylines of named persons",
        "c-lucid-dream-market-exists": "money: market paper and market claims",
        "c-bfs-copyright-record-shared": "IP: a copyright record",
        "c-nft-role-drifts": "money: NFT financing of research",
        "c-cautious-investing-advice": "money: investing advice",
        "c-dream-sync-retold-stronger": "people: the retellers are identified by their roles (CTO, PI) of named persons",
        "c-sync-caveats-only-outside-asrp": "people: the speakers are identified by their roles (CTO, PI)",
        "c-asrp-name-expanded-differently": "people: bylines and roles of a named person (CTO)",
        "c-insomnia-explainer-reused": "people: a piece bylined to a named person",
        "c-ras-joint-experiment-announced-only": "legal: an announced agreement with an institute",
    },
}
# outside figures/terms whose recurrence in passing claims of two content corners gives a weak `shared-term` link
SHARED_TERMS = ["Castaneda", "Lazar", "LaBerge", "Banchenko algorithm", "assembl"]
KIND_RU = {"recurring-idea": "повторяющаяся идея", "tension": "напряжение", "gap": "пробел", "chain": "цепочка",
           "basis": "основа", "drift": "дрейф", "shared-source": "общий источник", "presentation": "подача",
           "stronger-than-study": "сильнее исследования", "contradiction": "противоречие",
           "presentation-over-time": "подача во времени", "shared-text": "общий текст", "basis-drift": "дрейф основы",
           "chain-stronger-than-study": "цепочка сильнее исследования", "chain-drift": "дрейф цепочки"}


def _yaml_files(d: Path) -> list[Path]:
    return sorted(d.glob("*.yaml")) if d.exists() else []


def _kind(cl: dict) -> str:
    m = re.match(r"\s*kind:\s*([\w-]+)", str(cl.get("notes_en") or ""))
    return m.group(1) if m else "claim"


def _cnt(c: "collections.Counter", order=None) -> str:
    keys = order or sorted(c, key=lambda k: (-c[k], str(k)))
    return ", ".join(f"{k} {c[k]}" for k in keys if c.get(k))


def import_day(root: Path) -> str:
    """Date of this import: the commit date of the corner checkout (stable, so a rerun is idempotent), else today."""
    import datetime
    import subprocess
    r = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cs"], capture_output=True, text=True)
    d = r.stdout.strip()
    return d if r.returncode == 0 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d) else datetime.date.today().isoformat()


def content_corner(slug: str, root: Path) -> dict:
    """Read one content-hub corner; return counts, facts, routed claims and research members of passing claims."""
    import collections
    ent, prefix, _, _ = CONTENT[slug]
    k = root / "knowledge"
    man = yaml.load((k / "manifest.yaml").read_text(encoding="utf-8"), Loader=Y12)
    docs = [yaml.load(p.read_text(encoding="utf-8"), Loader=Y12)["document"] for p in _yaml_files(k / "documents")]
    fnd = [f for p in _yaml_files(k / "findings")
           for f in yaml.load(p.read_text(encoding="utf-8"), Loader=Y12)["findings"]]
    srcs = yaml.load((k / "sources.yaml").read_text(encoding="utf-8"), Loader=Y12)["sources"]
    runs = _yaml_files(k / "runs")
    C = collections.Counter
    rs, basis, lv = C(f.get("record_status") for f in fnd), C(f.get("basis") for f in fnd), C(f.get("evidence_level") for f in fnd)
    core = [f for f in fnd if f.get("tier") == "core"]
    res = C(s.get("resolution") for s in srcs)
    dver = C(str((d.get("verification") or {}).get("semantic") if isinstance(d.get("verification"), dict) else "none")
             for d in docs)
    mc = man.get("counts") or {}
    for key, val in (("documents", len(docs)), ("findings", len(fnd)), ("sources", len(srcs)), ("core", len(core))):
        if mc.get(key) != val:
            print(f"  warn {slug}: manifest {key}={mc.get(key)} but files give {val}")
    src = lambda rel, needle=None: f"{prefix}/knowledge/{rel}:{line_of(k / rel, needle) if needle else 1}"
    mline = next((i for i, l in enumerate((k / "manifest.yaml").read_text().splitlines(), 1) if l.startswith("counts:")), 1)
    rs_o = ["proven", "stated", "open", "refuted"]
    corpus = (f"Knowledge corner {slug} (standard 1.2, content hub): {len(docs)} document records, {len(fnd)} findings "
              f"(core {len(core)}, raw {len(fnd) - len(core)}; record status {_cnt(rs, rs_o)}; basis {_cnt(basis)}), "
              f"{len(srcs)} sources (resolved {res['resolved']}, probable {res['probable']}, unresolved {res['unresolved']}; "
              f"{mc.get('sources_before_dedup', '?')} before merging duplicates), {len(runs)} run records.")
    corpus_ru = (f"Уголок знаний {slug} (стандарт 1.2, контент-хаб): записей документов {len(docs)}, выводов {len(fnd)} "
                 f"(ядро {len(core)}, сырьё {len(fnd) - len(core)}; статус записи {_cnt(rs, rs_o)}; основа {_cnt(basis)}), "
                 f"источников {len(srcs)} (опознано {res['resolved']}, вероятно {res['probable']}, не опознано "
                 f"{res['unresolved']}; до слияния дублей {mc.get('sources_before_dedup', '?')}), записей прогонов {len(runs)}.")
    day = import_day(root)
    base = {"status": "stated", "as_of": day, "checked": day, "external": "no", "supersedes": None,
            "origin": f"agent:{day}"}
    facts = [dict(id=f"{ent}.k-corpus", claim=corpus, source=f"{prefix}/knowledge/manifest.yaml:{mline}", say_en=corpus,
                  say_ru=corpus_ru, note="Counted from the corner files (documents/, findings/, sources.yaml, runs/); "
                  "manifest.yaml agrees. The corner is agent-made and agent-verified (ADR-0006 D8).", **base)]
    lv_o = ["E0", "E1", "E2", "E3", "E4"]
    cb, clv = C(f.get("basis") for f in core), C(f.get("evidence_level") for f in core)
    ev = (f"Findings of {slug} by evidence level: {_cnt(lv, lv_o)}; core {len(core)} by level {_cnt(clv, lv_o)}, "
          f"by basis {_cnt(cb)}. In a content hub `proven` on own-text means only that the document says it.")
    ev_ru = (f"Выводы {slug} по уровню опоры: {_cnt(lv, lv_o)}; ядро {len(core)} по уровню {_cnt(clv, lv_o)}, по основе "
             f"{_cnt(cb)}. В контент-хабе `proven` у собственного текста значит лишь: документ это говорит.")
    facts.append(dict(id=f"{ent}.k-evidence", claim=ev, source=f"{prefix}/knowledge/README.md:1", say_en=ev, say_ru=ev_ru,
                      note="ADR-0008 D4: teaching, opinion and hypothesis stay E0; own-text at most E1.", **base))
    # bridges recorded in the document records
    lr = [(d["id"], l) for d in docs for l in d.get("links_research") or []]
    tgt = C(l["target"].split(":", 1)[0] for _, l in lr)
    br = (f"Document records of {slug} hold {len(lr)} links to research from {len({d for d, _ in lr})} documents "
          f"(relation {_cnt(C(l.get('relation') for _, l in lr))}; strength {_cnt(C(l.get('strength') for _, l in lr))}; "
          f"target corners {_cnt(tgt)}); document records verified: {_cnt(dver)}.")
    br_ru = (f"Записи документов {slug} содержат связей с исследованиями {len(lr)} из {len({d for d, _ in lr})} документов "
             f"(отношение {_cnt(C(l.get('relation') for _, l in lr))}; сила {_cnt(C(l.get('strength') for _, l in lr))}; "
             f"уголки-цели {_cnt(tgt)}); проверка записей документов: {_cnt(dver)}.")
    facts.append(dict(id=f"{ent}.k-bridges", claim=br, source=f"{prefix}/knowledge/documents/{_yaml_files(k / 'documents')[0].name}:1",
                      say_en=br, say_ru=br_ru, note="Counted over knowledge/documents/*.yaml (links_research). Memory "
                      "takes strong links only from passing hub claims; these record-level links stay in the corner.", **base))
    chk = C((f.get("check") or {}).get("result") for f in fnd if f.get("check"))
    if chk:
        t = (f"{slug} checks the repository's own statements against outside sources in {sum(chk.values())} findings: "
             f"{_cnt(chk)} (standard 1.2 A11). Money and legal-entity statements of the repository are not recorded.")
        t_ru = (f"{slug} сверяет собственные утверждения репозитория с внешними источниками в {sum(chk.values())} "
                f"выводах: {_cnt(chk)} (стандарт 1.2 A11). Утверждения о деньгах и юрлицах не записаны.")
        facts.append(dict(id=f"{ent}.k-checks", claim=t, source=f"{prefix}/knowledge/README.md:1", say_en=t, say_ru=t_ru,
                          note="Results: consistent · partly · contradicted · unconfirmed · not_checked · not_comparable (partly: A13).", **base))
    # hub claims
    cp = k / "claims.yaml"
    claims = yaml.load(cp.read_text(encoding="utf-8"), Loader=Y12)["claims"] if cp.exists() else []
    sem = lambda c: (c.get("verification") or {}).get("semantic")
    passing = [c for c in claims if sem(c) == "pass"]
    nfail, npend = sum(sem(c) == "fail" for c in claims), sum(sem(c) not in ("pass", "fail") for c in claims)
    selfchk = lambda c: "self-check" in str((c.get("verification") or {}).get("verified_by") or "")
    nself = sum(selfchk(c) for c in passing)
    if not passing:
        who, who_ru = "", ""
    elif nself == len(passing):
        who = " (all as a self-check by the writer of the claims, not by an independent verifier)"
        who_ru = " (все — самопроверка автора утверждений, не независимый проверяющий)"
    elif nself:
        who = f" ({nself} as a self-check by the writer of the claims, the rest by another checker)"
        who_ru = f" ({nself} — самопроверка автора утверждений, остальные — другим проверяющим)"
    else:
        who, who_ru = " (by another checker than the writer)", " (другим проверяющим, не автором)"
    route = ROUTE.get(slug, {})
    why = lambda c: route.get(c["id"], route.get("*"))
    routed = [(c, why(c)) for c in passing if why(c)]
    kept = [c for c in passing if not why(c)]
    if claims:
        t = (f"Hub claim registry of {slug}: {len(claims)} claims; {len(passing)} passed the hub's semantic check"
             f"{who}, {nfail} failed and stay open, {npend} pending; memory holds {len(kept)} passing claims as facts "
             f"and routes {len(routed)} to the owner (commerce, money, IP, legal, people).")
        t_ru = (f"Реестр утверждений хаба {slug}: утверждений {len(claims)}; смысловую проверку хаба прошли "
                f"{len(passing)}{who_ru}, не прошли {nfail} (остаются open), ожидают {npend}; в памяти фактами — {len(kept)}, "
                f"владельцу — {len(routed)} (коммерция, деньги, ИС, юридическое, люди).")
        facts.append(dict(id=f"{ent}.k-claims", claim=t, source=f"{prefix}/knowledge/claims.yaml:1", say_en=t, say_ru=t_ru,
                          note="Failed and pending claims are leads, not findings; they are never imported.", **base))
    research = []   # (claim id, member corner, relation, member id)
    for c in kept:
        kind = _kind(c)
        facts.append(dict(
            id=f"{ent}.kc-{c['id'].removeprefix('c-')}"[:120], claim=c["claim_en"], source=src("claims.yaml", c["id"]),
            say_en=f"Statement about the {slug} corpus ({kind}; "
                   f"{'checked by its writer, not independently' if selfchk(c) else 'passed the hub semantic check'}): {c['claim_en']}",
            say_ru=f"Утверждение о корпусе {slug} ({KIND_RU.get(kind, kind)}; "
                   f"{'проверено автором, не независимо' if selfchk(c) else 'прошло смысловую проверку хаба'}): "
                   f"{c['claim_ru']}",
            note=f"Hub claim {slug}:{c['id']} ({len(c['members'])} member findings; verified by "
                 f"{(c.get('verification') or {}).get('verified_by')}). A statement about what the corpus says, "
                 "not about whether it is true.", **base))
        for m in c["members"]:
            if m["finding"].endswith(f"({MASK})"):   # closed member (ADR-0008 A14): never a link
                continue
            corner, mid = m["finding"].split(":", 1)
            if corner != slug:
                research.append((c["id"], corner, m.get("relation", "same"), m["finding"]))
    mod = re.search(r'path = %s\n\s*url = \.\./([\w.-]+?)(?:\.git)?\n' % re.escape(prefix),
                    (ROOT / ".gitmodules").read_text(encoding="utf-8"))
    if mod:   # public provenance (ADR-0010): the corner repo is the archive of its own counts
        for f in facts:
            f["provenance"] = {"author": "unknown", "publisher": "unknown",
                               "archive": f"https://github.com/AdvancedScientificResearchProjects/{mod.group(1)}"}
    return {"slug": slug, "ent": ent, "prefix": prefix, "day": day, "facts": facts, "kept": kept, "routed": routed,
            "research": research, "cp": cp, "root": root}


def content_links(corners: list[dict], ids: set[str]) -> dict[str, tuple[list[dict], list[dict]]]:
    """Per corner slug: (strong links, weak links) research <-> corner from passing hub claims.

    explains -> `describes` (corner -> study: a retelling, never support, ADR-0008 D5); qualifies / undermines / supports /
    hypothesis_source -> that type, research -> corner (the research finding narrows / cuts against / backs the corpus
    statement); same -> weak `semantic` (who backs whom is not settled by the registry). Links between two content corners
    are not generated: one corner run cannot see the other, so they stay hand-kept outside the blocks."""
    out = {}
    for c in corners:
        strong, weak = {}, {}
        src = lambda cid: f"{c['prefix']}/knowledge/claims.yaml:{line_of(c['cp'], cid)}"
        for cid, corner, rel, mem in c["research"]:
            tgt = STUDY_ENTITY.get(corner, corner)
            if tgt not in ids:
                print(f"  skip link {c['slug']} <-> {mem}: no neuron {tgt}"); continue
            if rel == "explains":
                key = (c["ent"], "describes", tgt)
            elif rel in ("qualifies", "undermines", "supports", "hypothesis_source"):
                key = (tgt, rel, c["ent"])
            else:
                weak.setdefault((c["ent"], tgt), {"ids": [], "ev": src(cid)})["ids"].append(cid)
                continue
            strong.setdefault(key, {"ids": [], "src": src(cid)})["ids"].append(cid)
        links = []
        for (a, typ, b), v in sorted(strong.items()):
            ids_ = sorted(set(v["ids"]))
            links.append({"from": a, "type": typ, "to": b, "source": v["src"], "status": "stated",
                          "origin": f"agent:{c['day']}",
                          "note": f"from passing hub claim(s): {', '.join(ids_)}"
                                  + (" — a retelling of the study, not support" if typ == "describes" else "")
                                  + (" — supports a statement about the corpus, not the articles' own results"
                                     if typ == "supports" else "")})
        wl = []
        for (a, b), v in sorted(weak.items()):
            why = (f"A passing hub claim of the corpus lists a research claim as the same statement "
                   f"({', '.join(sorted(set(v['ids'])))}); whether the study backs the corpus or the corpus retells "
                   "the study is not settled by the registry.")
            wl.append({"from": a, "to": b, "kind": "semantic", "weight": 0.3, "confidence": "low", "why": why,
                       "evidence": [v["ev"]], "found_by": "script:import_corners", "found_at": c["day"]})
        out[c["slug"]] = (links, wl)
    return out


LINK_FILES = ("strong", "weak")


def adopt_legacy(links_dir: Path, ent_slug: dict[str, str]) -> dict:
    """One-time adoption of the content-corner links written before per-corner markers existed.

    A record outside every generated block is moved, byte-identical, into the block of the corner it belongs to:
    strong = `origin: agent:<CONTENT_DAY>` and exactly one end is a corner neuron; weak = `found_by: script:import_corners`,
    `found_at: <CONTENT_DAY>` and exactly one end is a corner neuron. Anything else (including links between two corners)
    stays where it is. Returns {file: {slug: count, "left": [records left outside]}}."""
    report = {}
    for name in LINK_FILES:
        if "# --- content-corner links:" in (links_dir / f"{name}.yaml").read_text(encoding="utf-8"):
            raise SystemExit(f"{name}.yaml already has per-corner link blocks: adoption is a one-time step and is refused")
    for name in LINK_FILES:
        path = links_dir / f"{name}.yaml"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        # split into chunks: a record starts at a column-0 "- ", a comment line at column 0 ends the previous record
        chunks, cur = [], None
        for l in lines:
            if l.startswith("- "):
                cur = {"lines": [l], "rec": True}; chunks.append(cur)
            elif l.startswith("#") or not l.strip():
                chunks.append({"lines": [l], "rec": False}); cur = None
            elif cur is not None:
                cur["lines"].append(l)
            else:
                chunks.append({"lines": [l], "rec": False})
        inblock, moved, left = False, {}, []
        keep = []
        for ch in chunks:
            first = ch["lines"][0]
            if not ch["rec"]:
                if BLOCK_RE.match(first):
                    inblock = not first.startswith("# --- end")
                keep.append(ch); continue
            if inblock:
                keep.append(ch); continue
            rec = yaml.safe_load("".join(ch["lines"]))[0]
            if name == "strong":
                gen = rec.get("origin") == f"agent:{CONTENT_DAY}"
            else:
                gen = rec.get("found_by") == "script:import_corners" and str(rec.get("found_at")) == CONTENT_DAY
            ends = {ent_slug[x] for x in (rec.get("from"), rec.get("to")) if x in ent_slug}
            if gen and len(ends) == 1:
                moved.setdefault(next(iter(ends)), []).append(ch)
            else:
                if gen:
                    left.append(f"{rec.get('from')} {rec.get('type') or rec.get('kind')} {rec.get('to')}")
                keep.append(ch)
        text = "".join("".join(c["lines"]) for c in keep).rstrip("\n") + "\n"
        for slug in sorted(moved):
            text += link_mark(slug) + "".join("".join(c["lines"]) for c in moved[slug]) + BLOCK_END
        path.write_text(text, encoding="utf-8")
        yaml.safe_load(text)
        report[name] = {**{s: len(v) for s, v in sorted(moved.items())}, "left": left}
    return report


def content_main(args: list[str]) -> int:
    """python3 tools/import_corners.py --content <corner-slug>=<corner checkout> ...  (all content corners at once)."""
    ents_path = ROOT / "brain" / "entities.yaml"
    ents = yaml.safe_load(ents_path.read_text(encoding="utf-8"))
    ids = {e["id"] for e in ents} | set(STUDY_ENTITY.values())
    if args[:1] == ["--adopt-legacy"]:   # one-time: wrap links written before per-corner markers
        rep = adopt_legacy(ROOT / "brain" / "links", {v[0]: k for k, v in CONTENT.items()})
        print(json.dumps(rep, indent=1, ensure_ascii=False)); return 0
    corners, added, parents = [], [], {}
    for a in args:
        slug, _, path = a.partition("=")
        if slug not in CONTENT:
            print(f"unknown content corner {slug}"); return 2
        ent, prefix, spec, parent = CONTENT[slug]
        if ent not in ids:
            name, name_ru, aliases, *dr = spec
            added.append({"id": ent, "name": name, "name_ru": name_ru, "aliases": aliases + [slug], "kind": "work",
                          "direction": dr[0] if dr else "school-media-journal", "status": "active", "since": None,
                          "home": f"pages/projects/{ent}.md", "origin": f"agent:{CONTENT_DAY}"})
            ids.add(ent)
        c = content_corner(slug, Path(path).resolve())
        corners.append(c)
        if parent and parent[1].startswith("private:"):  # the target is a closed term: read it from private/, else skip
            cfg = ROOT / "private/rules/import-corners.yaml"
            tgt = (yaml.safe_load(cfg.read_text()) or {}).get(parent[1][8:]) if cfg.exists() else None
            parent = (parent[0], tgt) if tgt else None
        if parent:
            rl = next((i for i, l in enumerate((c["root"] / "knowledge" / "README.md").read_text().splitlines(), 1)
                       if "It covers" in l), 1)
            parents[slug] = ({"from": ent, "type": parent[0], "to": parent[1],
                            "source": f"{prefix}/knowledge/README.md:{rl}", "status": "stated",
                            "origin": f"agent:{c['day']}", "note": "the corner covers the texts of this channel"})
        check_block(ROOT / "brain" / "facts" / f"{ent}.yaml", CONTENT_MARK, c["facts"])
        print(f"{slug} → {ent}: {len(c['facts'])} facts ({len(c['kept'])} hub claims), routed to owner {len(c['routed'])}: "
              + ", ".join(cl["id"] for cl, _ in c["routed"]))
    per = content_links(corners, ids)
    plan = []
    for c in corners:
        strong, weak = per[c["slug"]]
        strong = ([parents[c["slug"]]] if c["slug"] in parents else []) + strong
        plan += [(ROOT / "brain" / "links" / "strong.yaml", link_mark(c["slug"]), strong),
                 (ROOT / "brain" / "links" / "weak.yaml", link_mark(c["slug"]), weak)]
    for fp, mark, items in plan:   # dry run of every block first: nothing is written if one file lacks a marker
        check_block(fp, mark, items)
    if added:
        have = {e["id"] for e in ents}
        with ents_path.open("a", encoding="utf-8") as fh:
            fh.write(yaml.safe_dump([e for e in added if e["id"] not in have], allow_unicode=True, sort_keys=False, width=120))
    for c in corners:
        fp = ROOT / "brain" / "facts" / f"{c['ent']}.yaml"
        if not fp.exists():
            fp.write_text(f"entity: {c['ent']}\nvisibility: public\nfacts:\n", encoding="utf-8")
        put_block(fp, CONTENT_MARK, c["facts"], end=True)
    for fp, mark, items in plan:
        put_block(fp, mark, items, end=True)
    for c in corners:
        s, w = per[c["slug"]]
        print(f"{c['slug']}: strong links {len(s) + (c['slug'] in parents)} ({int(c['slug'] in parents)} corner → channel); weak links {len(w)}")
    print(f"new neurons: {[e['id'] for e in added] or 'none'}")
    return 0



def kc_facts(cfacts: list[dict], links: list[dict] | None, old_kc: dict) -> list[dict]:
    """Hub-claim facts to write. `links` None = no public text (or no claims.yaml): keep the kc facts already there.
    Public text present (links a list, maybe empty): write exactly `cfacts`; stale public kc facts go."""
    return list(old_kc.values()) if links is None else cfacts


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__); return 2
    if sys.argv[1] == "--content":
        return content_main(sys.argv[2:])
    hub = Path(sys.argv[1]).resolve()
    corners = [("research-hub", "", hub / "knowledge")] + \
              [(d.name, f"studies/{d.name}/", d / "knowledge") for d in sorted((hub / "studies").iterdir())]
    ents_path = ROOT / "brain" / "entities.yaml"
    ents = yaml.safe_load(ents_path.read_text(encoding="utf-8"))
    ids = {e["id"] for e in ents}
    added_ents, n_facts, ent_of, plan = [], 0, {}, {}   # plan: facts file -> (entity, generated facts)
    hf = ROOT / "brain" / "facts" / "research-hub.yaml"
    old_kc = {f["id"]: f for f in ((yaml.safe_load(hf.read_text(encoding="utf-8")) or {}).get("facts") or [])
              if str(f.get("id", "")).startswith("research-hub.kc-")} if hf.exists() else {}
    excluded = [x["prefix"] for x in yaml.safe_load((ROOT / "rules" / "excluded.yaml").read_text(encoding="utf-8"))]
    for slug, rel, kdir in corners:
        path = f"sources/research-hub/{rel}".rstrip("/")
        if any(path == e or path.startswith(e + "/") for e in excluded):
            print(f"skip {slug}: excluded by owner (rules/excluded.yaml)"); continue
        if not (kdir / "argument.yaml").exists():
            print(f"skip {slug}: no knowledge/"); continue
        ent = ENTITY.get(slug, slug)
        if ent not in ids:
            if slug not in NEW:
                print(f"skip {slug}: no neuron {ent}"); continue
            name, name_ru, kind = NEW[slug]
            ents.append({"id": ent, "name": name, "name_ru": name_ru, "kind": kind, "direction": None,
                         "status": "active", "since": None}); ids.add(ent); added_ents.append(ent)
        fp = ROOT / "brain" / "facts" / f"{ent}.yaml"
        ent_of[slug] = ent
        new = corner_facts(slug, rel, kdir, ent); n_facts += len(new)
        plan[fp] = (ent, new)
    closed, private_facts = {}, []
    from source_links import public_hub_claims_text
    lp = ROOT / "brain" / "links" / "strong.yaml"
    existing = {(l["from"], l["type"], l["to"]): l for l in yaml.safe_load(lp.read_text(encoding="utf-8")) or []
                if str(l.get("origin", "")).startswith("hub-claims:")}
    cfacts, links = claims_import(hub, ent_of, public_text=public_hub_claims_text(ROOT), closed=closed, existing=existing,
                                 existing_facts=old_kc, private_facts=private_facts)
    hub_fp = ROOT / "brain" / "facts" / "research-hub.yaml"
    if hub_fp in plan:   # corner facts + hub-claim facts form one block; with no claims keep the kc facts already there
        ent, new = plan[hub_fp]
        plan[hub_fp] = (ent, new + kc_facts(cfacts, links, old_kc))
        n_facts += len(cfacts)
    check_blocks(plan, lp, links)   # validate EVERY target before writing ANY of them
    if private_facts and (ROOT / "private/brain").is_dir():
        write_private_facts(ROOT / "private/brain/facts/research-hub.yaml", private_facts)
        print(f"closed hub-claim facts written to private/brain/facts/research-hub.yaml: {len(private_facts)}")
    elif private_facts:
        print(f"warning: {len(private_facts)} hub-claim fact(s) are closed material and private/ is not checked out: not written")
    if closed and (ROOT / "private/brain").is_dir():
        from closed_sources import MAP, read_map, write_map
        cmap = read_map(MAP)
        for k, v in closed.items():
            old = cmap["links"].get(k)
            if old and str(old.get("source", "")).split("#")[-1] == v["source"].split("#")[-1]:
                continue   # same claim range: keep the reviewed entry (and its pinned sha)
            cmap["links"][k] = {**(old or {}), **v}
        write_map(cmap, MAP)
        print(f"closed locators recorded in private/brain/closed-sources.yaml: {len(closed)}")
    write_blocks(plan)
    if links is None:
        print("warning: the public hub claims.yaml at the pin is not available (submodule not checked out, no gh): "
              "hub-claims links left untouched")
        links = [l for l in existing.values()]
    else:
        put_block(lp, LINK_MARK, links)   # replaces only this block; content-corner blocks stay
    print(f"hub claims: {len(cfacts)} facts on research-hub, {len(links)} strong links between studies "
          f"({sum(l['type'] == 'supports' for l in links)} supports, {sum(l['type'] == 'contradicts' for l in links)} contradicts)")
    if added_ents:
        with ents_path.open("a", encoding="utf-8") as fh:
            fh.write(yaml.safe_dump([e for e in ents if e["id"] in added_ents], allow_unicode=True, sort_keys=False, width=120))
    print(f"imported {n_facts} facts from {len(corners)} corners; new neurons: {added_ents or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
