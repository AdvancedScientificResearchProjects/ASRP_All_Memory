#!/usr/bin/env python3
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
Re-running replaces all `<entity>.k-*` / `kc-*` facts and the generated link block (idempotent). Sources are paths under sources/research-hub/;
they resolve once the hub pin is bumped to a commit that contains the corners.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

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
        out.append({"id": f"{ent}.k-context", "claim": ctx["summary_en"], "status": "stated",
                    "source": src(th["id"]), "as_of": TODAY, "checked": TODAY, "external": "no",
                    "say_en": ctx["summary_en"], "say_ru": ctx.get("summary_ru") or ctx["summary_en"],
                    "note": f"Independent literature for the thesis: {len(ctx.get('for') or [])} for, "
                            f"{len(ctx.get('against') or [])} against (ADR-0007 D8; a sample, not a full review).",
                    "supersedes": None, "origin": f"corner:{slug}:{th['id']}"})
    return out


LINK_MARK = "# --- knowledge-claims import (tools/import_corners.py, ADR-0007 D3): generated below, do not edit ---\n"
AGREE, DISAGREE = ("same", "supports"), ("undermines",)


def claims_import(hub: Path, ent_of: dict[str, str]) -> tuple[list[dict], list[dict]]:
    """Hub claim registry → facts on `research-hub` + strong links between study neurons.

    A claim joins findings of several corners. Two corners AGREE on a claim when both have members with relation
    same/supports; they DISAGREE when one supports it and the other undermines it. One link per corner pair and
    relation (`supports` for agreement, `contradicts` for disagreement), listing the claim ids in `note`.
    Everything is stated: the registry is agent-made (ADR-0006 D8)."""
    cp = hub / "knowledge" / "claims.yaml"
    if not cp.exists():
        return [], []
    claims = yaml.load(cp.read_text(encoding="utf-8"), Loader=Y12)["claims"]
    src = lambda cid: f"sources/research-hub/knowledge/claims.yaml:{line_of(cp, cid)}"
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
        facts.append({
            "id": f"research-hub.kc-{cl['id'].removeprefix('c-')}"[:120], "claim": cl["claim_en"], "status": "stated",
            "source": src(cl["id"]), "as_of": TODAY, "checked": TODAY, "external": "no",
            "say_en": f"Cross-study claim ({verdict}, {len(corners)} studies): {cl['claim_en']} — {lv}.",
            "say_ru": f"Утверждение нескольких исследований ({ {'contested': 'спорное', 'supported': 'согласованное', 'qualified': 'уточнённое'}[verdict]}, "
                      f"исследований {len(corners)}): {cl['claim_ru']} — {lv_ru}.",
            "note": f"Hub claim registry {cl['id']} (ADR-0007 D3); members are findings in the study corners, by global id.",
            "supersedes": None, "origin": f"hub-claim:{cl['id']}"})
        for i, a in enumerate(corners):
            for b in corners[i + 1:]:
                if a in pro and b in pro:
                    pairs.setdefault((a, b, "supports"), []).append(cl["id"])
                if (a in pro and b in con) or (a in con and b in pro):
                    pairs.setdefault((a, b, "contradicts"), []).append(cl["id"])
    links = []
    for (a, b, typ), ids in sorted(pairs.items()):
        links.append({"from": ent_of[a], "type": typ, "to": ent_of[b], "source": src(ids[0]), "status": "stated",
                      "origin": "hub-claims:" + TODAY,
                      "note": (f"{'agree' if typ == 'supports' else 'disagree'} on {len(ids)} hub claim(s): "
                               + ", ".join(ids[:8]) + (" …" if len(ids) > 8 else ""))})
    return facts, links


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__); return 2
    hub = Path(sys.argv[1]).resolve()
    corners = [("research-hub", "", hub / "knowledge")] + \
              [(d.name, f"studies/{d.name}/", d / "knowledge") for d in sorted((hub / "studies").iterdir())]
    ents_path = ROOT / "brain" / "entities.yaml"
    ents = yaml.safe_load(ents_path.read_text(encoding="utf-8"))
    ids = {e["id"] for e in ents}
    added_ents, n_facts, ent_of, hub_facts = [], 0, {}, None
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
        text = fp.read_text(encoding="utf-8") if fp.exists() else f"entity: {ent}\nfacts:\n"
        text = text.split(MARK)[0].rstrip("\n") + "\n"   # drop the previous import block; other facts stay byte-identical
        ent_of[slug] = ent
        new = corner_facts(slug, rel, kdir, ent); n_facts += len(new)
        if slug == "research-hub":
            hub_facts = (fp, text, new)
        fp.write_text(text + MARK + yaml.safe_dump(new, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
        yaml.safe_load(fp.read_text(encoding="utf-8"))  # must still parse
    cfacts, links = claims_import(hub, ent_of)
    if hub_facts and cfacts:
        fp, text, new = hub_facts
        fp.write_text(text + MARK + yaml.safe_dump(new + cfacts, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
        yaml.safe_load(fp.read_text(encoding="utf-8")); n_facts += len(cfacts)
    lp = ROOT / "brain" / "links" / "strong.yaml"
    ltext = lp.read_text(encoding="utf-8").split(LINK_MARK)[0].rstrip("\n") + "\n"
    lp.write_text(ltext + (LINK_MARK + yaml.safe_dump(links, allow_unicode=True, sort_keys=False, width=120) if links else ""),
                  encoding="utf-8")
    yaml.safe_load(lp.read_text(encoding="utf-8"))
    print(f"hub claims: {len(cfacts)} facts on research-hub, {len(links)} strong links between studies "
          f"({sum(l['type'] == 'supports' for l in links)} supports, {sum(l['type'] == 'contradicts' for l in links)} contradicts)")
    if added_ents:
        with ents_path.open("a", encoding="utf-8") as fh:
            fh.write(yaml.safe_dump([e for e in ents if e["id"] in added_ents], allow_unicode=True, sort_keys=False, width=120))
    print(f"imported {n_facts} facts from {len(corners)} corners; new neurons: {added_ents or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
