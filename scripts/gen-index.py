#!/usr/bin/env python3
"""
gen-index.py — генерирует index.md (курируемый мастер-каталог, стиль wirebee/Karpathy)
из frontmatter всех .md-файлов курируемого слоя (maps/, materials/, decisions/, корень) +
обход .gitmodules (submodule_walk) для секции источников sources/ с graceful degradation.

Запуск: python3 scripts/gen-index.py   (из корня репозитория)
"""
import re
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml  # PyYAML — если недоступен, см. fallback ниже

sys.path.insert(0, str(Path(__file__).resolve().parent))
from submodule_walk import walk as submodule_walk_fn  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "index.md"

TYPE_LABELS = {
    "project": "Проекты", "channel": "Каналы", "institution": "Институции",
    "person·external": "Внешние лица", "person·team": "Команда", "patent": "Патенты",
    "publication": "Публикации", "outreach": "Аутрич", "funding-source": "Финансирование",
    "theory-anchor": "Теоретический каркас", "cluster": "Целевые кластеры (рынок)",
    "event": "События", "legal-entity": "Юрлица", "tooling-class": "Контент-тулинг",
    "accreditation": "Аккредитации", "legal-disclosure": "Раскрытия", "moc": "Карты (MOC)",
}
TYPE_ORDER = ["moc", "project", "publication", "patent", "theory-anchor", "institution",
              "person·team", "person·external", "funding-source", "outreach", "event",
              "cluster", "channel", "tooling-class", "legal-entity", "accreditation",
              "legal-disclosure"]

CLUSTER_LABELS = {
    "education": "🎓 Education", "science": "🔬 Science", "media": "📰 Media",
    "rnd": "⚙️ R&D / Deep Tech", "consciousness": "🎨 Consciousness Technology",
    "commerce": "💱 Commerce & Lifestyle",
}
CLUSTER_ORDER = ["education", "science", "media", "rnd", "consciousness", "commerce"]


# Маршрутизация «тип вопроса → дом факта → источник-подтверждение». Статична намеренно:
# это контракт навигации (AGENTS.md §Query), а не производная от frontmatter.
ROUTES = [
    ("Обзор: чем занимается ASRP, как устроена экосистема, «расскажи о проекте X»",
     "`maps/overview.md` (факт / заявлено / дизайн; таблица 18 проектов сайта) → `maps/entities/<slug>.md`",
     "`sources/ecosystem-map/README.md` · `sources/website-content/tech/pages/projects/`"),
    ("Исследование или патент в деталях: дизайн, выборка, результаты, стадия, формула",
     "`maps/studies/<slug>.md` · `maps/patents/<slug>.md` · `maps/courses/<slug>.md` (досье по первоисточнику)",
     "`sources/research-hub/studies/<slug>/` · `sources/legal/patents-hub/patents/kazpatent/documents/`"),
    ("Общая картина компании: что такое ASRP, что доказано vs заявлено, что работает сегодня, IP-статус, как говорить снаружи, риски (напр. подготовка краудфандинга)",
     "`maps/company-overview.md` (одна страница; каждое утверждение со ссылкой на историю / нить / реестр; не канон)",
     "`maps/stories/README.md` · `maps/threads/README.md` · `materials/identifiers.md` · `materials/claims-ledger.md`"),
    ("Как связаны проекты между собой: цепочка «сон → прогноз», Kapusta/QRL, гиперболическое семейство и каналы, FBHFS как хаб, «ТОО держит» vs заявители, стек Inspira-X/drift/DAAT, журнал ↔ исследования, UAP-рёбра, «соседство ≠ зависимость»",
     "`maps/threads/README.md` → `maps/threads/<нить>.md` (сквозные нити с отметками ✅/🟡/❌; не канон)",
     "истории `maps/stories/<slug>.md` → `materials/relations-ledger.md` · `materials/claims-ledger.md`"),
    ("Смысл / зачем / как говорить о проекте снаружи: зачем исследование, что доказано vs заявлено, откуда и куда ведёт цепочка (✅/🟡/❌)",
     "`maps/stories/README.md` → `maps/stories/<slug>.md` (одна история на исследование; не канон)",
     "досье `maps/studies/<slug>.md` → `sources/research-hub/studies/<slug>/`"),
    ("Статьи школы и СМИ: серии, темы, какая статья о каком курсе / исследовании / патенте",
     "`maps/articles/README.md` → `maps/articles/school.md` · `maps/articles/media.md` (связи проверены цитатой)",
     "`sources/knowledge/arcanum12th-documents/documents/` · `sources/knowledge/media-documents/documents/`"),
    ("Как связаны публикации, на чём основан продукт, какая эмпирическая база",
     "`maps/publication-lineage.md`",
     "`sources/research-hub/reports/<slug>/*.pdf`"),
    ("Как X связано с Y; где X упоминается в источниках; как X называется в текстах",
     "`materials/relations-ledger.md` (связи A→B с path:line) · `materials/evidence-map.md` · `materials/aliases.md`",
     "пути в самих реестрах"),
    ("Где лежит код/репозиторий проекта; какие репозитории есть у организации",
     "`materials/repositories.md` (262 репо → сущность → путь в `sources/`)",
     "`materials/repositories.json` (снимок GitHub API)"),
    ("Юрлица: рег. номера, EIN/BIN, статус, участники",
     "`materials/identifiers.md` § Юридические лица",
     "`sources/legal/corporate/entities/<slug>/metadata.yaml`"),
    ("Патенты: номера, стадии, заявители",
     "`materials/identifiers.md` § Kazpatent / PCT (+ caveat h) · `materials/claims-ledger.md` C1, C13",
     "`sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md`"),
    ("US Copyright, товарный знак, ROR, ORCID, лицензии",
     "`materials/identifiers.md` § Реестровые / US Copyright",
     "`sources/legal/corporate/copyrights/<номер>/metadata.yaml`"),
    ("Публикации: DOI, журнал, дата, авторы",
     "`materials/identifiers.md` § DOI публикаций → `maps/entities/pub-*.md`",
     "`sources/research-hub/reports/<slug>/metadata.yaml` · `sources/research-hub/README.md`"),
    ("Что не сходится / открытые вопросы: расхождения цифр и статусов внутри study-репо, устаревшая документация, неподтверждённые патентные статусы, очередь решений владельца",
     "`materials/open-questions.md` (по исследованиям, с классом: data-inconsistency / documentation-stale / legal-status / needs-owner; раздел «Решения владельца — очередь») · граница доказанного — `materials/claims-ledger.md` S-строки",
     "`guide/OPEN.md` и `guide/EVIDENCE.md` в репо `github.com/AdvancedScientificResearchProjects/<репо>` (ветка main)"),
    ("«Правда ли, что…»: партнёрство, доход, победа, работающий продукт",
     "`materials/claims-ledger.md` (заявление ≠ факт)", "см. колонку Provenance в реестре"),
    ("Деньги: доход, патроны, сделки, pipeline",
     "`maps/clusters/commerce.md` + `materials/claims-ledger.md` C4–C7",
     "`sources/ecosystem-map` (MONEY_FLOW) · `sources/legal/contracts/asrp` (private)"),
    ("Даты и хронология", "`materials/chronology.md`", "`sources/website-content/tech/pages/chronology/`"),
    ("Партнёры", "`materials/partnerships-registry.md`", "`sources/partnerships-hub` · `sources/website-content/tech`"),
    ("Люди: роль, связи, соавторство",
     "`maps/entities/<slug>.md` (списки «Команда» / «Внешние лица» ниже)",
     "`sources/website-content/tech/pages/team/` · `sources/ecosystem-map/whitepaper/README.md`"),
    ("Проекты и исследования: что это, результаты",
     "`maps/clusters/rnd.md` (или MOC кластера) → `maps/entities/<slug>.md`",
     "`sources/research-hub/studies/<study>` · `sources/research-hub/README.md`"),
    ("Курсы и образование", "`maps/clusters/education.md`", "`sources/courses-hub` · `sources/website-content/arcanum12th`"),
    ("Термины и именные методы", "`materials/glossary.md`", "—"),
    ("Соцсети и каналы", "`materials/channels.md`", "`sources/ecosystem-map/README.md`"),
    ("Пресса и публичные упоминания", "`maps/clusters/media.md`", "`sources/press/press-mentions/` · `sources/knowledge/media-documents`"),
    ("Договоры и контрагенты", "`maps/clusters/commerce.md` (без PII — см. `memory-policy.md`)", "`sources/legal/contracts/asrp` (private)"),
    ("Правила записи, PII, схема frontmatter", "`AGENTS.md` · `memory-policy.md` · `_taxonomy.md`", "—"),
]

# Что лежит в каждом субмодуле (паспорт = README.md / metadata.yaml в его корне).
SOURCE_NOTES = {
    "sources/commerce-hub": "проектные документы commerce-кластера (Body Food System)",
    "sources/courses-hub": "15 course-репо школы Arcanum12th (вложенные субмодули `courses/`)",
    "sources/ecosystem-map": "граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed",
    "sources/knowledge/arcanum12th-documents": "статьи/документы Arcanum12th (EN/RU, по темам)",
    "sources/knowledge/av-archive": "⬜ стаб: только README-спецификация аудио/видео-архива",
    "sources/knowledge/books": "⬜ стаб: только README-спецификация книг",
    "sources/knowledge/brand": "бренд-система: логотипы, токены, brand-system.md",
    "sources/knowledge/media-documents": "редакционные материалы ASRP.media (EN/RU, по темам)",
    "sources/knowledge/presentations": "деки ASRP (master / research / investor), исходники и планы",
    "sources/legal/contracts/asrp": "🔒 договоры и сделки (HFAS): deals/, templates/, schemes/ — PII контрагентов НЕ выписывать",
    "sources/legal/corporate": "корпоративные записи: 3 юрлица, 4 US Copyright, лицензии, ROR, снимки реестров",
    "sources/legal/data-dumps/education-backup": "🔒 дамп БД Arcanum 12 Academy — содержит PII студентов, НЕ цитировать",
    "sources/legal/grants": "⬜ стаб: только README-спецификация грантов",
    "sources/legal/patents-hub": "патентный портфель: снимок кабинета Kazpatent, Atlant (вложенный субмодуль)",
    "sources/partnerships-hub": "партнёрские репо-доки (OSNOVA, Wirebee — вложенные субмодули)",
    "sources/press": "упоминания в прессе: 29 записей (`press-mentions/`, index.json)",
    "sources/research-hub": "реестр публикаций (DOI), 14 study-репо (`studies/`), PDF-отчёты (`reports/`), журнал",
    "sources/website-content/arcanum12th": "извлечённый контент сайта arcanum12th (каталог курсов, страницы)",
    "sources/website-content/media": "извлечённый контент сайта asrp.media",
    "sources/website-content/science": "⬜ стаб: сайт asrp.science (контент не извлечён)",
    "sources/website-content/tech": "извлечённый контент asrp.tech: team, patents, collaborations, chronology, projects",
}


def one_liner(path: Path, limit: int = 150) -> str:
    """Первая фраза строки «**Что:**» entity-страницы — чтобы факт был виден без открытия файла."""
    m = re.search(r"^\*\*Что:\*\*\s*(.+)$", path.read_text(encoding="utf-8"), flags=re.M)
    if not m or m.group(1).startswith("_("):
        return ""
    txt = re.sub(r"[*`]", "", m.group(1)).replace("|", "/").strip()
    return txt if len(txt) <= limit else txt[:limit].rsplit(" ", 1)[0] + "…"


def entity_row(d) -> str:
    slug = d["path"].stem
    fm = d["fm"]
    row = f"- [[{slug}]] — {fm.get('title', slug)}"
    fact = one_liner(ROOT / d["path"])
    if fact:
        row += f" · {fact}"
    if fm.get("status") and fm.get("status") != "verified":
        row += f" · `{fm['status']}`"
    return row


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    fm_text = text[3:end].strip()
    try:
        fm = yaml.safe_load(fm_text) or {}
    except Exception as e:
        print(f"WARNING: bad frontmatter in {path}: {e}", file=sys.stderr)
        return None
    return fm


def collect_docs():
    docs = []
    for pattern in ["maps/**/*.md", "materials/**/*.md", "decisions/**/*.md",
                    "investigations/**/*.md", "*.md"]:
        for p in ROOT.glob(pattern):
            if p.name == "index.md" or p.is_dir():
                continue
            fm = parse_frontmatter(p)
            if fm is None:
                continue
            docs.append({"path": p.relative_to(ROOT), "fm": fm})
    return docs


def render_sources_section():
    lines = ["## Источники (`sources/`, git submodules)", ""]
    lines.append("Bulk-контент и первичные документы. Папка может быть ПУСТА (приватные субмодули, "
                 "`update=none`): проверь `git submodule status`, затем "
                 "`git submodule update --init --checkout --depth 1 sources/<x>` (флаг `--checkout` "
                 "обязателен; предразрешено, см. AGENTS.md). Внутри — сначала паспорт (`README.md` / "
                 "`metadata.yaml`), потом Grep.")
    lines.append("")
    entries = submodule_walk_fn()
    lines.append("| путь | репозиторий | что внутри | update | SHA |")
    lines.append("|---|---|---|---|---|")
    for e in sorted(entries, key=lambda e: e["path"]):
        sha = (e["sha"] or "—")[:10]
        repo = (e["url"] or "").rsplit("/", 1)[-1].removesuffix(".git")
        note = SOURCE_NOTES.get(e["path"], "—")
        lines.append(f"| `{e['path']}` | `{repo}` | {note} | `{e['update']}` | `{sha}` |")
    lines.append("")
    lines.append(f"_Всего субмодулей: {len(entries)}._")
    return "\n".join(lines)


def main():
    docs = collect_docs()
    entities = [d for d in docs if str(d["path"]).startswith("maps/entities/")]
    other_docs = [d for d in docs if not str(d["path"]).startswith("maps/entities/")]

    lines = []
    lines.append("---")
    lines.append('title: "Index — Master Catalog"')
    lines.append('title_ru: "Индекс — мастер-каталог"')
    lines.append("type: moc")
    lines.append("lang: en")
    lines.append("status: verified")
    lines.append(f"updated: {date.today().isoformat()}")
    lines.append("---")
    lines.append("")
    lines.append("# index.md — курируемый мастер-каталог")
    lines.append("")
    lines.append("> Сгенерировано `scripts/gen-index.py` из frontmatter `maps/`, `materials/`, "
                 "`decisions/`, корня. НЕ редактировать руками — перегенерировать после изменений.")
    lines.append("")
    lines.append("## С чего начать — маршрутизация вопроса")
    lines.append("")
    lines.append("Единая точка входа. Найди тип вопроса → открой «дом факта» → подтверди источником. "
                 "Затем, если нужно: `maps/clusters/<cluster>.md` (MOC) → `maps/entities/<slug>.md`.")
    lines.append("")
    lines.append("**Порядок доверия:** источник в `sources/` (или живой реестр) > реестр `materials/` > "
                 "MOC `maps/clusters/` > entity-страница `maps/entities/` > `investigations/`, `docs/` "
                 "(снимки, НЕ канон). При расхождении прав тот, кто левее; расхождение называй в ответе. "
                 "Заявления ASRP о себе (доход, партнёрства, победы) — сверяй с `materials/claims-ledger.md`.")
    lines.append("")
    lines.append("| Вопрос про… | Дом факта (читать) | Источник-подтверждение |")
    lines.append("|---|---|---|")
    for q, home, src in ROUTES:
        lines.append(f"| {q} | {home} | {src} |")
    lines.append("")

    lines.append("## Карты по кластерам экосистемы")
    lines.append("")
    for cl in CLUSTER_ORDER:
        cluster_ents = sorted(
            [d for d in entities if d["fm"].get("cluster") == cl],
            key=lambda d: d["fm"].get("title", ""),
        )
        moc_doc = next((d for d in other_docs if d["fm"].get("cluster") == cl and d["fm"].get("type") == "moc"), None)
        lines.append(f"### {CLUSTER_LABELS.get(cl, cl)}")
        if moc_doc:
            lines.append(f"MOC: [{moc_doc['fm'].get('title', cl)}](./{moc_doc['path']})")
        lines.append("")
        if cluster_ents:
            lines.append("Сущности: " + ", ".join(f"[[{d['path'].stem}]]" for d in cluster_ents))
        else:
            lines.append("_(нет entity-страниц с этим cluster-тегом — см. MOC выше)_")
        lines.append("")

    lines.append("## Все сущности по типу (`maps/entities/`)")
    lines.append("")
    lines.append("Строка = wikilink на страницу — название · факт-однострочник (из entity-страницы). Счётчик в "
                 "заголовке — число entity-СТРАНИЦ, а не объектов реального мира. Полные списки — в "
                 "`materials/identifiers.md`: патентных заявок Kazpatent — 7 (по одной из них, Axionetic, есть "
                 "ещё международная PCT; это НЕ «8 патентов», выданных патентов нет), публикаций — 10, "
                 "US Copyright — 4.")
    lines.append("")
    by_type = defaultdict(list)
    for d in entities:
        by_type[d["fm"].get("type", "unknown")].append(d)
    for t in TYPE_ORDER:
        if t not in by_type:
            continue
        items = sorted(by_type[t], key=lambda d: d["fm"].get("title", ""))
        lines.append(f"### {TYPE_LABELS.get(t, t)} ({len(items)})")
        for d in items:
            lines.append(entity_row(d))
        lines.append("")
    unknown_types = set(by_type) - set(TYPE_ORDER)
    for t in sorted(unknown_types):
        items = by_type[t]
        lines.append(f"### {t} ({len(items)})")
        for d in items:
            slug = d["path"].stem
            lines.append(f"- [[{slug}]] — {d['fm'].get('title', slug)}")
        lines.append("")

    dossiers = sorted([d for d in docs if str(d["path"]).startswith(("maps/studies/", "maps/patents/", "maps/courses/"))],
                      key=lambda d: str(d["path"]))
    if dossiers:
        lines.append("## Досье по первоисточникам (`maps/studies/`, `maps/patents/`, `maps/courses/`)")
        lines.append("")
        lines.append("Что говорит сам репозиторий исследования / сама патентная заявка: дизайн, выборка, результаты «как "
                     "заявлено», оговорки, расхождения с остальной памятью — всё с путями. `status: draft` — не утверждено владельцем.")
        lines.append("")
        for d in dossiers:
            fm = d["fm"]
            lines.append(f"- [{fm.get('title_ru') or fm.get('title', d['path'].stem)}](./{d['path']})")
        lines.append("")

    stories = sorted([d for d in docs if str(d["path"]).startswith("maps/stories/") and d["path"].name != "README.md"],
                     key=lambda d: str(d["path"]))
    if stories:
        lines.append("## Истории исследований (`maps/stories/`)")
        lines.append("")
        lines.append("Слой смысла: зачем проект, что доказано / заявлено, откуда и куда, как говорить снаружи. "
                     "Вход — [maps/stories/README.md](./maps/stories/README.md). `status: draft` — не канон.")
        lines.append("")
        for d in stories:
            fm = d["fm"]
            lines.append(f"- [{fm.get('title_ru') or fm.get('title', d['path'].stem)}](./{d['path']})")
        lines.append("")

    threads = sorted([d for d in docs if str(d["path"]).startswith("maps/threads/") and d["path"].name != "README.md"],
                     key=lambda d: str(d["path"]))
    if threads:
        lines.append("## Нити и картина компании (`maps/threads/`, `maps/company-overview.md`)")
        lines.append("")
        lines.append("Сквозной слой смысла: [maps/company-overview.md](./maps/company-overview.md) — картина компании; "
                     "вход в нити — [maps/threads/README.md](./maps/threads/README.md). `status: draft` — не канон.")
        lines.append("")
        for d in threads:
            fm = d["fm"]
            lines.append(f"- [{fm.get('title_ru') or fm.get('title', d['path'].stem)}](./{d['path']})")
        lines.append("")

    lines.append("## Реестры (`materials/`)")
    lines.append("")
    for d in sorted([x for x in other_docs if str(x["path"]).startswith("materials/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
    lines.append("")

    rest = sorted([x for x in other_docs if not str(x["path"]).startswith("materials/")
                   and not str(x["path"]).startswith("maps/")], key=lambda d: str(d["path"]))
    lines.append("## Канон (корень + decisions/)")
    lines.append("")
    lines.append("- [AGENTS.md](./AGENTS.md) — контракт: схема frontmatter, 3 процесса, именование "
                 "(`CLAUDE.md` наследует его)")
    for d in rest:
        if str(d["path"]).startswith("investigations/"):
            continue
        lines.append(f"- [{d['fm'].get('title', d['path'].stem)}](./{d['path']})")
    lines.append("- [maps/overview.md](./maps/overview.md) — обзор: чем занимается ASRP, как работает экосистема, "
                 "18 проектов сайта · [maps/publication-lineage.md](./maps/publication-lineage.md) — линия публикаций")
    lines.append("- [maps/home.md](./maps/home.md) — вторичный обзорный MOC-of-MOCs · "
                 "[maps/hub-drafts/](./maps/hub-drafts/README.md) — черновики relation-синтезов")
    lines.append("- [ECOSYSTEM_GRAPH_SEED.md](./ECOSYSTEM_GRAPH_SEED.md) — граф-seed (исходник entity-страниц) · "
                 "[docs/](./docs/README.md) — проектный бриф (исторический, НЕ канон)")
    lines.append("")
    lines.append("## Investigations (снимки исследований — НЕ канон)")
    lines.append("")
    lines.append("Статус циркуляции каждого файла — в [investigations/README.md](./investigations/README.md). "
                 "Факт из investigation считается каноном только после переноса в реестр/MOC.")
    lines.append("")
    for d in rest:
        if str(d["path"]).startswith("investigations/") and d["path"].name != "README.md":
            lines.append(f"- [{d['fm'].get('title', d['path'].stem)}](./{d['path']})")
    lines.append("")

    lines.append(render_sources_section())
    lines.append("")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"gen-index: wrote {OUT.relative_to(ROOT)} "
          f"({len(entities)} entities, {len(other_docs)} other docs)")


if __name__ == "__main__":
    main()
