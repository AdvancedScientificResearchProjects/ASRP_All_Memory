#!/usr/bin/env python3
"""
link-harvest.py — детерминированное «обучение связей» памяти по корпусу источников.

Что делает (без сети, без LLM, без внешних сервисов):
  1. читает словарь `materials/aliases.md` (slug → написания сущности в текстах);
  2. сканирует документы в whitelisted-субмодулях `sources/` (см. CORPUS) и считает упоминания;
  3. пишет `materials/evidence-map.md`:
       • сущность → топ документов-источников (куда идти за подтверждением),
       • кандидаты в связи: пары сущностей, часто встречающиеся в одних документах, но ещё
         НЕ связанные в графе (`related:`) — вход для куратора/агента (подтвердить → ребро в
         seed + entity-страницы; отклонить → строка в REJECTED ниже);
  4. с флагом --write-entities обновляет на entity-страницах блок «Упоминания в источниках»
     между маркерами <!-- evidence:start --> / <!-- evidence:end -->.

PII-граница (memory-policy): договоры и дампы БД НЕ сканируются никогда (EXCLUDE).
Субмодули приватны, поэтому скрипт запускается локально/агентом при инициализированных
`sources/` (в CI содержимого нет): `python3 scripts/link-harvest.py --write-entities`.
Неинициализированный субмодуль пропускается с пометкой в шапке evidence-map.
"""
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENT = ROOT / "maps" / "entities"
ALIASES = ROOT / "materials" / "aliases.md"
OUT = ROOT / "materials" / "evidence-map.md"

# Корпус: (путь субмодуля, вид документов). Порядок = приоритет при равном числе упоминаний.
CORPUS = [
    ("sources/research-hub", "публикации и исследования"),
    ("sources/ecosystem-map", "карта экосистемы, whitepaper"),
    ("sources/website-content/tech", "сайт asrp.tech"),
    ("sources/website-content/media", "сайт asrp.media"),
    ("sources/website-content/arcanum12th", "сайт arcanum12th"),
    ("sources/knowledge/media-documents", "статьи ASRP.media"),
    ("sources/knowledge/arcanum12th-documents", "статьи Arcanum12th"),
    ("sources/press", "пресса"),
    ("sources/knowledge/presentations", "презентации"),
    ("sources/commerce-hub", "документы commerce"),
    ("sources/courses-hub", "курсы"),
    ("sources/legal/corporate", "корпоративные записи"),
    ("sources/legal/patents-hub", "патенты"),
    ("sources/partnerships-hub", "партнёрства"),
]
# НИКОГДА не сканировать: PII контрагентов / студентов.
EXCLUDE = ("sources/legal/contracts", "sources/legal/data-dumps")
SKIP_PARTS = {".git", "node_modules", "scripts", ".github"}
EXTS = {".md", ".yaml", ".yml"}
TOP_DOCS = 6          # документов на сущность в evidence-map / на странице
MIN_SHARED = 2        # минимум общих документов для кандидата в связь
MAX_DOC_ENTITIES = 12 # документ с большим числом сущностей — обзорный, для кандидатов не годится
# Сущности-«хабы», которые встречаются почти везде и дают шум в кандидатах.
HUBS = {"denis-banchenko", "asrp-tech", "asrp-media", "arcanum12th-education", "mykhailo-kapustin"}
# Отклонённые куратором пары (чтобы не всплывали снова): {("slug-a", "slug-b"), ...} в алф. порядке.
REJECTED = set()


def load_aliases():
    out = {}
    for line in ALIASES.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*([a-z0-9-]+)\s*\|\s*(.+?)\s*\|$", line)
        if not m or m.group(1) == "slug" or set(m.group(1)) == {"-"}:
            continue
        pats = []
        for a in (x.strip() for x in m.group(2).split(";")):
            if not a:
                continue
            if re.fullmatch(r"[A-Z0-9]{2,5}", a):       # аббревиатура: регистр + границы слова
                pats.append(re.compile(rf"(?<![A-Za-z0-9_.]){re.escape(a)}(?![A-Za-z0-9_])"))
            else:
                pats.append(re.compile(rf"(?<![A-Za-zА-Яа-я0-9]){re.escape(a)}", re.I))
        out[m.group(1)] = pats
    return out


_BILINGUAL = {}


def doc_key(path: Path) -> str:
    """Папка двуязычного документа (content.en.md / article.ru.md + index.md, metadata) = ОДИН документ."""
    d = path.parent
    if d not in _BILINGUAL:
        _BILINGUAL[d] = any(re.fullmatch(r"(content|article)\.[a-z]{2}\.md", x.name) for x in d.iterdir())
    if _BILINGUAL[d]:
        return d.relative_to(ROOT).as_posix() + "/"
    return path.relative_to(ROOT).as_posix()


def is_catalog(doc: str) -> bool:
    """Каталожные/обзорные файлы перечисляют всё подряд — для кандидатов в связи не годятся."""
    name = doc.rstrip("/").rsplit("/", 1)[-1]
    return name in {"README.md", "CLAUDE.md", "metadata.yaml", "meta.yaml", "index.md"} or "/topics/" in doc


def scan(aliases):
    mentions = defaultdict(Counter)   # slug -> {doc: count}
    doc_ents = defaultdict(set)       # doc -> {slug}
    skipped, n_files = [], 0
    for base, _kind in CORPUS:
        d = ROOT / base
        if not d.exists() or not any(d.iterdir()):
            skipped.append(base)
            continue
        for f in sorted(d.rglob("*")):
            rel = f.relative_to(ROOT).as_posix()
            if (not f.is_file() or f.suffix not in EXTS or SKIP_PARTS & set(f.parts)
                    or any(rel.startswith(x) for x in EXCLUDE)):
                continue
            try:
                text = f.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            n_files += 1
            key = doc_key(f)
            for slug, pats in aliases.items():
                c = sum(len(p.findall(text)) for p in pats)
                if c:
                    mentions[slug][key] += c
                    doc_ents[key].add(slug)
    return mentions, doc_ents, skipped, n_files


def related_pairs():
    pairs = set()
    for f in ENT.glob("*.md"):
        m = re.search(r"^related: \[(.*)\]$", f.read_text(encoding="utf-8"), re.M)
        for other in re.findall(r"\[\[([a-z0-9-]+)\]\]", m.group(1) if m else ""):
            pairs.add(tuple(sorted((f.stem, other))))
    return pairs


def title_of(slug):
    m = re.search(r'^title: "(.*)"$', (ENT / f"{slug}.md").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else slug


def kind_of(doc):
    return next((k for b, k in CORPUS if doc.startswith(b)), "")


def top_docs(counter):
    order = {b: i for i, (b, _) in enumerate(CORPUS)}
    rank = lambda kv: (-kv[1], next((i for b, i in order.items() if kv[0].startswith(b)), 99), kv[0])
    return sorted(counter.items(), key=rank)[:TOP_DOCS]


# Витрины study-репозиториев (guide/EVIDENCE · OPEN · FIGURES на main, 2026-11-19). Статичный указатель:
# куда идти за границей «заявлено vs показано». Не скан sources/ — страницы лежат только на GitHub.
ORG_URL = "github.com/AdvancedScientificResearchProjects/"
SHOWCASE = [  # (slug досье, репо, страницы витрины: E=EVIDENCE O=OPEN F=FIGURES)
    ("axionetic-art", "ASRP_Axionetic_Sensing_Reactions_Platform_in_Art", "EOF"),
    ("asrp-drift", "ASRP_Drift_Study", "EOF"),
    ("hyperbolic-agricultural", "ASRP_Hyperbolic_Field_Agricultural_Study", "EOF"),
    ("hyperbolic-blood-plasma", "ASRP_Hyperbolic_Field_BloodPlasma_Study", "EOF"),
    ("hyperbolic-daat-crystal", "ASRP_Hyperbolic_Field_DAAT_Crystal_Study", ""),
    ("hyperbolic-emitter-programs", "ASRP_Hyperbolic_Field_Emitter_Programs", "EOF"),
    ("hyperbolic-platform", "ASRP_Hyperbolic_Field_Platform_Study", "EOF"),
    ("hyperbolic-saccharomyces", "ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study", "EOF"),
    ("qtdsa", "ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA", "E"),
    ("uap-reverse-engineering", "ASRP_UAP_Reverse_Engineering_Study", "EOF"),
    ("banchenko-dream-research", "Banchenko_Dream_Research_Study", "EOF"),
    ("global-forecasting-system", "Global_Forecasting_System_Study", "EOF"),
    ("gms", "Global_Mental_System_Study", "EOF"),
    ("inspira-x", "Inspira-X_Study", "EOF"),
    ("asrp-science-journal", "asrp.science-documents", "EOF"),
]


def showcase_lines():
    L = ["## Витрины study-репозиториев (guide/)", "",
         "Каждое study-репо после рестуктуризации держит страницы `guide/EVIDENCE.md` (заявлено vs показано, строки с путями), "
         "`guide/OPEN.md` (неувязки внутри репо), `guide/FIGURES.md`. Ссылка: `" + ORG_URL + "<репо>/blob/main/<путь>`. "
         "Строки границы доказанного — `materials/claims-ledger.md` (`S-…`); открытые вопросы — `materials/open-questions.md`. "
         "Нет страниц: `hyperbolic-daat-crystal` (guide/ в репо нет), `qtdsa` — только EVIDENCE.", "",
         "| досье | репо | README | EVIDENCE | OPEN | FIGURES |", "|---|---|---|---|---|---|"]
    for slug, repo, pages in SHOWCASE:
        base = ORG_URL + repo + "/blob/main/"
        cells = ["`" + base + "README.md`"]
        for ch, name in (("E", "EVIDENCE"), ("O", "OPEN"), ("F", "FIGURES")):
            cells.append("`" + base + "guide/" + name + ".md`" if ch in pages else "—")
        L.append("| [studies/%s](../maps/studies/%s.md) | %s | %s |" % (slug, slug, repo, " | ".join(cells)))
    L.append("")
    return L


def main():
    aliases = load_aliases()
    missing = [s for s in aliases if not (ENT / f"{s}.md").exists()]
    if missing:
        sys.exit(f"link-harvest: алиасы для несуществующих сущностей: {missing}")
    mentions, doc_ents, skipped, n_files = scan(aliases)
    linked = related_pairs()

    shared = Counter()
    for doc, ents in doc_ents.items():
        if len(ents) > MAX_DOC_ENTITIES or is_catalog(doc):
            continue
        for a, b in combinations(sorted(ents - HUBS), 2):
            shared[(a, b)] += 1
    cands = [(p, n) for p, n in shared.most_common() if n >= MIN_SHARED and p not in linked and p not in REJECTED]

    L = ["---", 'title: "Evidence Map"', 'title_ru: "Карта свидетельств: сущность → источники"', "type: moc",
         "lang: en", 'source: "scripts/link-harvest.py"', "status: verified", f"updated: {date.today().isoformat()}", "---", "",
         "# materials/evidence-map.md — где в источниках говорится о сущности", "",
         "> Сгенерировано `scripts/link-harvest.py` из `materials/aliases.md` + документов `sources/`. НЕ редактировать "
         "руками — дополняй алиасы и перегенерируй. Упоминание ≠ подтверждённый факт: это указатель, КУДА идти читать.", "",
         f"Просканировано файлов: {n_files} · сущностей со словарём: {len(aliases)} · с упоминаниями: "
         f"{sum(1 for s in aliases if mentions.get(s))}. Договоры и дампы БД не сканируются (PII, `memory-policy.md`)."]
    if skipped:
        L.append(f"⚠️ Не инициализированы и пропущены: {', '.join('`'+s+'`' for s in skipped)}.")
    L += ["", "## Сущность → документы-источники", "",
          "Формат: путь (вид корпуса) × число упоминаний. Путь с `/` на конце — папка двуязычного документа.", ""]
    for slug in sorted(aliases, key=lambda s: -sum(mentions.get(s, Counter()).values())):
        c = mentions.get(slug)
        if not c:
            continue
        L.append(f"### [[{slug}]] — {title_of(slug)} · документов: {len(c)}, упоминаний: {sum(c.values())}")
        for doc, n in top_docs(c):
            L.append(f"- `{doc}` ({kind_of(doc)}) ×{n}")
        L.append("")
    silent = sorted(s for s in aliases if not mentions.get(s))
    if silent:
        L += ["## Сущности без единого упоминания в источниках", "",
              "Есть в графе, но корпус о них молчит (только граф-seed либо приватные репо):", "",
              ", ".join(f"[[{s}]]" for s in silent), ""]
    L += showcase_lines()
    L += ["## Кандидаты в связи (обучение графа)", "",
          f"Пары, встречающиеся вместе в ≥{MIN_SHARED} документах (без обзорных документов и хабов), но НЕ связанные "
          "в `related:`. Это гипотезы: открой общие документы, и если связь подтверждается текстом — добавь типизированное "
          "ребро в `ECOSYSTEM_GRAPH_SEED.md` и на обе entity-страницы (с путём-источником в подписи ребра); если нет — "
          "внеси пару в `REJECTED` в `scripts/link-harvest.py`.", "",
          "| A | B | общих документов | примеры |", "|---|---|---|---|"]
    for (a, b), n in cands[:60]:
        ex = [d for d, e in doc_ents.items() if a in e and b in e and len(e) <= MAX_DOC_ENTITIES and not is_catalog(d)][:2]
        L.append(f"| [[{a}]] | [[{b}]] | {n} | " + " · ".join(f"`{d}`" for d in ex) + " |")
    L.append("")
    OUT.write_text("\n".join(L), encoding="utf-8")

    if "--write-entities" in sys.argv:
        for slug in aliases:
            f = ENT / f"{slug}.md"
            s = f.read_text(encoding="utf-8")
            c = mentions.get(slug)
            block = ""
            if c:
                rows = "\n".join(f"- `{d}` ({kind_of(d)}) ×{n}" for d, n in top_docs(c))
                block = ("<!-- evidence:start -->\n## Упоминания в источниках\n\n"
                         f"Топ документов по числу упоминаний (всего документов: {len(c)}; полная карта — "
                         "`materials/evidence-map.md`). Упоминание ≠ подтверждённый факт.\n\n"
                         f"{rows}\n<!-- evidence:end -->\n\n")
            s = re.sub(r"<!-- evidence:start -->.*?<!-- evidence:end -->\n\n", "", s, flags=re.S)
            if block:
                if "\n---\n_Сгенерировано" in s:
                    s = s.replace("\n---\n_Сгенерировано", "\n" + block.rstrip("\n") + "\n\n---\n_Сгенерировано", 1)
                else:
                    s = s.rstrip("\n") + "\n\n" + block.rstrip("\n") + "\n"
            f.write_text(s, encoding="utf-8")
    print(f"link-harvest: {n_files} files, {sum(1 for s in aliases if mentions.get(s))}/{len(aliases)} entities with "
          f"evidence, {len(cands)} link candidates → {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
