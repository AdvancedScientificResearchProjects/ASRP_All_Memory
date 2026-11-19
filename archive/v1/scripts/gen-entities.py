#!/usr/bin/env python3
"""
gen-entities.py — генерирует maps/entities/<slug>.md из ECOSYSTEM_GRAPH_SEED.md

Источник: ECOSYSTEM_GRAPH_SEED.md (147 сущностей по 16 типам + 256 типизированных связей).
Схема frontmatter — docs/10-appendices.md §П2. Типы — _taxonomy.md (16 типов).

Слаги для сущностей, уже упомянутых как [[wikilink]]-заглушки в maps/home.md и
maps/clusters/*.md, ЗАФИКСИРОВАНЫ вручную (SLUGS ниже) — они должны совпасть с
существующими заглушками, иначе MOC не подцепит реальные страницы. Остальные —
получают консистентный ручной слаг (человекочитаемый kebab-case, латиница).

Запуск: python3 scripts/gen-entities.py   (из корня репозитория)
"""
import re
import sys
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent.parent
SEED = ROOT / "ECOSYSTEM_GRAPH_SEED.md"
OUT_DIR = ROOT / "maps" / "entities"
# Дата регенерации, НЕ захардкожена: раньше стояла "2026-07-09", из-за чего любой
# повторный прогон проштамповывал дату рождения (freshness мертва by construction).
# `updated` в генерируемых файлах = «когда файл перегенерирован»; истинную свежесть
# знания (last_verified) даёт git-история / верификатор, не этот штамп. См. ADR-0002.
TODAY = date.today().isoformat()

# taxonomy type header (as it appears in the seed "### <type> (<n>)") -> _taxonomy.md type key
TYPE_MAP = {
    "legal-entity": "legal-entity",
    "person · team": "person·team",
    "person · external": "person·external",
    "project": "project",
    "patent": "patent",
    "publication": "publication",
    "institution": "institution",
    "funding-source": "funding-source",
    "accreditation": "accreditation",
    "theory-anchor": "theory-anchor",
    "cluster": "cluster",
    "event": "event",
    "tooling-class": "tooling-class",
    "channel": "channel",
    "outreach": "outreach",
    "legal-disclosure": "legal-disclosure",
}

# Ordered list of slugs, 1:1 with entity bullet order in ECOSYSTEM_GRAPH_SEED.md (147 total).
# Where an entity is already referenced as [[slug]] in maps/home.md or maps/clusters/*.md,
# the slug below MATCHES that existing wikilink verbatim (verified by grep before writing this).
SLUGS = [
    # legal-entity (3)
    "asrp-llc-florida", "asrp-too-pnir-kazakhstan", "asrp-uk-entity",
    # person · team (10)
    "valeria-ovseannicova", "mykhailo-kapustin", "vlada-bilovodenko", "ivan-savelev",
    "alireza-sepehri", "irina-grivtsova", "denis-banchenko", "kyryl-zmiienko",
    "andrii-kryliuk", "aleksandr-gromyko",
    # person · external (11)
    "robert-cardillo", "garry-nolan", "calendar-admin-stanford",
    "nih-nci-contracting-specialist", "natasha-cortical-labs-contact",
    "alexander-ovsyannikov", "tatyana-burilova", "lev-shishkin",
    "olena-mutsalkhanova-yushchenko", "vadim-chernobrov", "bob-lazar",
    # project (26)
    "arcanum12th-bot", "asrp-media", "asrp-science", "asrp-tech", "arcanum12th-education",
    "asrp-art", "asrp-drift", "gfs", "gms", "body-food-system", "inspira-x", "asrp-dance",
    "asrp-fashion", "daat-crystal", "asrp-exchange", "kapusta-money", "asrp-shop",
    "stock-asrp", "inspira-x-crowdfunding", "uap-reverse-engineering",
    "hyperbolic-blood-plasma", "hyperbolic-saccharomyces", "hyperbolic-daat-crystal",
    "hyperbolic-plants", "hyperbolic-fish-caviar", "hyperbolic-agricultural",
    # patent (9)
    "fbhfs-patent", "inspira-x-patent", "drift-patent", "gfs-patent", "gms-patent",
    "banchenko-technology-patent", "body-food-patent", "biophotonic-patent", "axionetic-patent",
    # publication (8)
    "pub-inspira-x-validation", "pub-bci-neural-review", "pub-gms-gfs-whitepaper",
    "pub-grivtsova-stress", "pub-forecasting-banchenko-technology",
    "pub-dream-synchronisation", "pub-banchenko-market", "pub-lucid-dreaming-induction",
    # institution (21)
    "darpa", "tesla-inc", "nci-nih", "us-doe-lanl", "stanford-university", "cortical-labs",
    "nswc-ihd", "va", "boeing", "jinr-dubna", "osf", "kazpatent", "uspto-copyright-office",
    "czech-cellular-meat-partner", "auction-house-a", "auction-house-b", "saatchi",
    "koniku", "neurable", "paradromics", "michael-j-fox-foundation",
    # funding-source (7)
    "patrons", "investors-non-equity", "crowdfunding-inspira-x", "government-contracts",
    "research-grants", "affiliate-commission", "direct-sales-daat",
    # accreditation (2)
    "darpa-baa-access", "tesla-business-program",
    # theory-anchor (5)
    "temporal-desynchronization", "three-dimensional-time", "channel-19-21-taxonomy",
    "hyperbolic-dispersion-cancer", "quantum-resistant-ledger",
    # cluster (5)
    "cultured-meat-cluster", "big-pharma-functional-foods-cluster", "bioreactor-algae-cluster",
    "seeds-agri-inputs-cluster", "sports-nutrition-cluster",
    # event (4)
    "theta-hackathon-berlin", "astanahub-digital-bridge-2025", "ecp-2026-04-04-session",
    "telegram-broadcast-2026-04-20",
    # tooling-class (3)
    "vidrush", "dohoo", "pinterest-hourly-automation",
    # channel (24)
    "tiktok-asrp-tech", "tiktok-asrp-media", "tiktok-asrp-science", "tiktok-asrp-art",
    "tiktok-arcanum12th", "tiktok-ovseannikova", "youtube-asrptech", "youtube-asrpart",
    "youtube-asrpmedia", "youtube-asrpfashion", "youtube-arcanum12th", "telegram-asrptech",
    "telegram-electronics-md", "linkedin-asrp-llc", "linkedin-asrp-second-company",
    "linkedin-group-asrp-art", "linkedin-group-asrp-science", "facebook-asrp-tech",
    "x-asrptech", "instagram-asrp-media", "researchgate-lab", "pinterest-boards-planned",
    "medium-planned", "vk-planned",
    # outreach (8)
    "cortical-labs-outreach", "nswc-ihd-outreach", "stanford-nolan", "nci-sbir-fy26",
    "doe-los-alamos", "investor-outreach-log", "cultured-meat-outreach", "mjff-outreach",
    # legal-disclosure (1)
    "asrp-group-ubo",
]

# Navigational cluster (education/science/media/rnd/consciousness/commerce) inferred from
# which maps/clusters/<c>.md file already links (or should link) to a given slug. Manual —
# based on the seed's own type semantics + the existing cluster MOCs read during authoring.
NAV_CLUSTER = {
    # education
    "arcanum12th-education": "education", "arcanum12th-bot": "education",
    # science
    "asrp-science": "science", "osf": "science", "kazpatent": "science",
    "researchgate-lab": "science", "uspto-copyright-office": "science",
    # media
    "asrp-media": "media", "asrp-tech": "media",
    # consciousness
    "asrp-art": "consciousness", "asrp-drift": "consciousness", "gms": "consciousness",
    "asrp-dance": "consciousness", "daat-crystal": "consciousness",
    "koniku": "consciousness", "neurable": "consciousness", "paradromics": "consciousness",
    "saatchi": "consciousness", "auction-house-a": "consciousness", "auction-house-b": "consciousness",
    # commerce
    "asrp-exchange": "commerce", "kapusta-money": "commerce", "asrp-fashion": "commerce",
    "body-food-system": "commerce", "asrp-shop": "commerce", "inspira-x-crowdfunding": "commerce",
    "stock-asrp": "commerce", "patrons": "commerce", "investors-non-equity": "commerce",
    "crowdfunding-inspira-x": "commerce", "government-contracts": "commerce",
    "research-grants": "commerce", "affiliate-commission": "commerce", "direct-sales-daat": "commerce",
    "cultured-meat-cluster": "commerce", "big-pharma-functional-foods-cluster": "commerce",
    "bioreactor-algae-cluster": "commerce", "seeds-agri-inputs-cluster": "commerce",
    "sports-nutrition-cluster": "commerce",
    # rnd
    "gfs": "rnd", "inspira-x": "rnd", "uap-reverse-engineering": "rnd",
    "hyperbolic-blood-plasma": "rnd", "hyperbolic-saccharomyces": "rnd",
    "hyperbolic-daat-crystal": "rnd", "hyperbolic-plants": "rnd", "hyperbolic-fish-caviar": "rnd",
    "hyperbolic-agricultural": "rnd", "fbhfs-patent": "rnd", "inspira-x-patent": "rnd",
    "drift-patent": "rnd", "gfs-patent": "rnd", "gms-patent": "rnd", "biophotonic-patent": "rnd",
    "cortical-labs": "rnd", "cortical-labs-outreach": "rnd", "stanford-university": "rnd",
    "stanford-nolan": "rnd", "nswc-ihd": "rnd", "nswc-ihd-outreach": "rnd", "nci-nih": "rnd",
    "nci-sbir-fy26": "rnd", "darpa": "rnd", "boeing": "rnd", "jinr-dubna": "rnd",
    "us-doe-lanl": "rnd", "doe-los-alamos": "rnd", "va": "rnd", "michael-j-fox-foundation": "rnd",
    "mjff-outreach": "rnd", "bob-lazar": "rnd", "vadim-chernobrov": "rnd",
    "temporal-desynchronization": "rnd", "three-dimensional-time": "rnd",
    "channel-19-21-taxonomy": "rnd", "hyperbolic-dispersion-cancer": "rnd",
    "theta-hackathon-berlin": "rnd", "astanahub-digital-bridge-2025": "rnd",
    "ecp-2026-04-04-session": "rnd", "quantum-resistant-ledger": "rnd",
    # channels — cluster of the project/persona the channel publishes for
    "tiktok-asrp-tech": "media", "tiktok-asrp-media": "media", "tiktok-asrp-science": "science",
    "tiktok-asrp-art": "consciousness", "tiktok-arcanum12th": "education",
    "tiktok-ovseannikova": "media", "youtube-asrptech": "media", "youtube-asrpart": "consciousness",
    "youtube-asrpmedia": "media", "youtube-asrpfashion": "commerce", "youtube-arcanum12th": "education",
    "telegram-asrptech": "media", "telegram-electronics-md": "media",
    "linkedin-asrp-llc": "media", "linkedin-asrp-second-company": "media",
    "linkedin-group-asrp-art": "consciousness", "linkedin-group-asrp-science": "science",
    "facebook-asrp-tech": "media", "x-asrptech": "media", "instagram-asrp-media": "media",
    "pinterest-boards-planned": "media", "medium-planned": "media", "vk-planned": "media",
    # tooling-class — ASRP.media content-factory layer
    "vidrush": "media", "dohoo": "media", "pinterest-hourly-automation": "media",
}


# Куда идти за проверяемым фактом, по типу сущности (строка «Канон и источник» на странице).
PROVENANCE = {
    'legal-entity': '`materials/identifiers.md` § Юридические лица (рег. номера, статус, участники) · первичка: `sources/legal/corporate/entities/{slug}/metadata.yaml`',
    'legal-disclosure': '`maps/clusters/commerce.md` (структура группы) · `materials/identifiers.md` § Юридические лица · founder-disclosed, реестрового документа нет',
    'patent': '`materials/identifiers.md` § Kazpatent / PCT и § US Copyright (номера, стадии, caveat h) · `materials/claims-ledger.md` (C1, C13) · первичка: `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md`',
    'publication': '`materials/identifiers.md` § DOI публикаций · первичка: `sources/research-hub/README.md` (реестр) и `sources/research-hub/reports/<slug>/metadata.yaml` (авторы, журнал, даты)',
    'person·team': '`materials/identifiers.md` (ORCID, участники LLC) · первичка: `sources/website-content/tech/pages/team/` и `sources/ecosystem-map/whitepaper/README.md` (роли)',
    'person·external': 'роль и связи — только из граф-seed (`ECOSYSTEM_GRAPH_SEED.md`, маркетинговый граф, не реестр); денежные суммы — founder-disclosed, см. `materials/claims-ledger.md`',
    'project': 'MOC кластера в `maps/clusters/` (контекст, статус) · заявления о продукте сверяй с `materials/claims-ledger.md` · первичка: `sources/research-hub/studies/` (исследования), `sources/website-content/tech/pages/` (сайт)',
    'channel': '`materials/channels.md` (хэндлы, метрики — единственный дом цифр) · первичка: `sources/ecosystem-map/README.md`',
    'outreach': '`materials/claims-ledger.md` (статус подтверждения заявления) · `materials/chronology.md` (даты) · MOC `maps/clusters/rnd.md` / `commerce.md`; сторонних подтверждений может не быть',
    'funding-source': '`maps/clusters/commerce.md` (денежные потоки) · `materials/claims-ledger.md` C4–C7 (все суммы founder-disclosed, независимо не подтверждены)',
    'accreditation': '`materials/partnerships-registry.md` · `materials/chronology.md` (дата) · аккредитация ≠ контракт/грант',
    'event': '`materials/chronology.md` (даты) · `materials/claims-ledger.md` (если заявлен результат/победа)',
    'institution': 'внешняя организация; характер связи с ASRP — в секции «Связи» и в `materials/claims-ledger.md` (партнёрство ≠ подтверждено); источник описания — граф-seed',
    'theory-anchor': '`materials/glossary.md` (определение) · `materials/identifiers.md` § Внешние референс-DOI',
    'cluster': '`maps/clusters/commerce.md` (целевые рынки — намерения, не клиенты); источник — граф-seed',
    'tooling-class': '`maps/clusters/media.md` / `education.md`; источник — граф-seed',
}


def bold_labels(body: str):
    return re.findall(r"^-\s+\*\*(.+?)\*\*(.*)$", body, flags=re.M)


def parse_entities():
    text = SEED.read_text(encoding="utf-8")
    ent_part, _, edge_part = text.partition("## Связи")
    sections = re.split(r"^### ", ent_part, flags=re.M)[1:]
    entities = []
    idx = 0
    for sec in sections:
        header, body = sec.split("\n", 1)
        m = re.match(r"(.+?)\s*\((\d+)\)", header.strip())
        typ_raw, n = m.group(1).strip(), int(m.group(2))
        typ = TYPE_MAP[typ_raw]
        for label, rest in bold_labels(body):
            rest = rest.strip()
            if rest.startswith("·"):
                rest = rest[1:].strip()
            # split meta (before em-dash) / description (after em-dash)
            if " — " in rest:
                meta_str, desc = rest.split(" — ", 1)
            elif rest.startswith("—"):
                meta_str, desc = "", rest[1:].strip()
            else:
                meta_str, desc = rest, ""
            meta = [x.strip() for x in meta_str.split("·") if x.strip()]
            slug = SLUGS[idx]
            entities.append({
                "idx": idx + 1,
                "label": label.strip(),
                "type": typ,
                "meta": meta,
                "desc": desc.strip(),
                "slug": slug,
            })
            idx += 1
    if idx != len(SLUGS):
        print(f"WARNING: parsed {idx} entities but SLUGS has {len(SLUGS)}", file=sys.stderr)
    return entities, edge_part


EDGE_RE = re.compile(r"^-\s+(.+?)\s+--\[(.+?)\]-->\s+(.+?)\s*$", flags=re.M)


def parse_edges(edge_part: str, label2slug: dict):
    edges = []
    unresolved = set()
    for m in EDGE_RE.finditer(edge_part):
        src, etype, dst = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        src_slug = label2slug.get(src)
        dst_slug = label2slug.get(dst)
        if not src_slug:
            unresolved.add(src)
        if not dst_slug:
            unresolved.add(dst)
        edges.append((src, src_slug, etype, dst, dst_slug))
    if unresolved:
        print(f"WARNING: {len(unresolved)} edge endpoints did not resolve to a known label:",
              file=sys.stderr)
        for u in sorted(unresolved):
            print(f"  - {u!r}", file=sys.stderr)
    return edges


ID_PATTERNS = [
    ("doi", re.compile(r"\b(10\.\d{4,9}/\S+)")),
    # требуем цифру сразу после KZ, иначе regex ловил мусор вроде "KZ/UA/US/UK rejections" → "KZ/"
    ("kz_patent", re.compile(r"\bKZ\s?\d[\d/.]*(?:\s?\(No\.\s?\d+\))?")),
    ("pct", re.compile(r"\bPCT\s?\d+")),
    ("us_copyright", re.compile(r"\bTXu\d+|\bVAu\d+")),
    ("registry_url", re.compile(r"https?://\S+")),
]


def extract_ids(entity):
    blob = " ".join(entity["meta"]) + " " + entity["desc"] + " " + entity["label"]
    ids = {}
    for key, pat in ID_PATTERNS:
        mm = pat.findall(blob)
        if mm:
            # dedupe, keep first 3
            vals = list(dict.fromkeys(mm))[:3]
            ids[key] = vals[0] if len(vals) == 1 else vals
    return ids


def yaml_escape(s: str) -> str:
    return s.replace('"', '\\"')


def render_frontmatter(entity, related_slugs):
    lines = ["---"]
    lines.append(f'title: "{yaml_escape(entity["label"])}"')
    lines.append(f'type: {entity["type"]}')
    lines.append("lang: en")
    lines.append('source: "ECOSYSTEM_GRAPH_SEED.md"')
    cl = NAV_CLUSTER.get(entity["slug"])
    if cl:
        lines.append(f"cluster: {cl}")
    ids = extract_ids(entity)
    if ids:
        parts = []
        for k, v in ids.items():
            if isinstance(v, list):
                v = "; ".join(v)
            parts.append(f'{k}: "{yaml_escape(v)}"')
        lines.append("ids: {" + ", ".join(parts) + "}")
    if related_slugs:
        rel = ", ".join(f'"[[{s}]]"' for s in related_slugs)
        lines.append(f"related: [{rel}]")
    lines.append("status: verified")
    lines.append(f"updated: {TODAY}")
    lines.append("---")
    return "\n".join(lines)


def render_body(entity, meta, out_edges, in_edges):
    lines = [f'# {entity["label"]}', ""]
    if meta:
        lines.append(f"**Метаданные:** {' · '.join(meta)}")
        lines.append("")
    desc = entity["desc"] or "_(нет описания в seed — заполнить вручную)_"
    lines.append(f"**Что:** {desc}")
    lines.append("")
    lines.append(f"**Тип:** `{entity['type']}` (см. `_taxonomy.md`)")
    lines.append("")
    prov = PROVENANCE.get(entity["type"])
    if prov:
        lines.append("**Канон и источник:** " + prov.format(slug=entity["slug"]))
        lines.append("")
    if out_edges or in_edges:
        lines.append("## Связи")
        if out_edges:
            lines.append("")
            lines.append("**Исходящие:**")
            for etype, dst_label, dst_slug in out_edges:
                target = f"[[{dst_slug}]]" if dst_slug else f"{dst_label} ⚠️ unresolved"
                lines.append(f"- --[{etype}]--> {target}")
        if in_edges:
            lines.append("")
            lines.append("**Входящие:**")
            for etype, src_label, src_slug in in_edges:
                source = f"[[{src_slug}]]" if src_slug else f"{src_label} ⚠️ unresolved"
                lines.append(f"- {source} --[{etype}]-->")
        lines.append("")
    lines.append("---")
    lines.append("_Сгенерировано `scripts/gen-entities.py` из `ECOSYSTEM_GRAPH_SEED.md`. "
                 "Не редактировать вручную секцию «Связи» — перегенерировать._")
    return "\n".join(lines)


def main():
    # ⚠️ Регенерация ПЕРЕЗАПИСЫВАЕТ страницы целиком: ручные правки (title_ru, уточнённые «Что», ids,
    # source, status) на ~40 страницах будут потеряны. Запуск — только осознанно, с --force, и с
    # последующим просмотром `git diff maps/entities/`.
    if "--force" not in sys.argv:
        sys.exit("gen-entities: отказ без --force — регенерация затрёт ручные правки entity-страниц "
                 "(см. materials/identifiers.md caveat e). Правь страницу и seed синхронно либо запускай с --force.")
    entities, edge_part = parse_entities()
    label2slug = {e["label"]: e["slug"] for e in entities}
    slug2entity = {e["slug"]: e for e in entities}
    edges = parse_edges(edge_part, label2slug)

    out_by_slug = {s: [] for s in slug2entity}
    in_by_slug = {s: [] for s in slug2entity}
    related_by_slug = {s: [] for s in slug2entity}
    for src, src_slug, etype, dst, dst_slug in edges:
        if src_slug:
            out_by_slug[src_slug].append((etype, dst, dst_slug))
            if dst_slug:
                related_by_slug[src_slug].append(dst_slug)
        if dst_slug:
            in_by_slug[dst_slug].append((etype, src, src_slug))
            if src_slug:
                related_by_slug[dst_slug].append(src_slug)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    written = 0
    for e in entities:
        slug = e["slug"]
        # без cap: раньше стоял [:12] и молча резал рёбра у хаб-узлов (asrp-llc-florida −11,
        # asrp-too-pnir −9), создавая асимметрию frontmatter.related ↔ рёбра тела. related теперь
        # полон и совпадает с телом.
        related = list(dict.fromkeys(related_by_slug.get(slug, [])))
        fm = render_frontmatter(e, related)
        body = render_body(e, e["meta"], out_by_slug.get(slug, []), in_by_slug.get(slug, []))
        content = fm + "\n\n" + body + "\n"
        (OUT_DIR / f"{slug}.md").write_text(content, encoding="utf-8")
        written += 1

    print(f"gen-entities: wrote {written} entity pages to {OUT_DIR.relative_to(ROOT)}/")
    print(f"gen-entities: parsed {len(edges)} edges")
    dupes = [s for s in SLUGS if SLUGS.count(s) > 1]
    if dupes:
        print(f"WARNING: duplicate slugs: {sorted(set(dupes))}", file=sys.stderr)


if __name__ == "__main__":
    main()
