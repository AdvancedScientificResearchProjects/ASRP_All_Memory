#!/usr/bin/env python3
"""
gen-index.py — генерирует index.md (курируемый мастер-каталог, стиль wirebee/Karpathy)
из frontmatter всех .md-файлов курируемого слоя (maps/, materials/, decisions/, корень) +
обход .gitmodules (submodule_walk) для секции источников sources/ с graceful degradation.

Запуск: python3 scripts/gen-index.py   (из корня репозитория)
"""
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
    lines.append("Обход `.gitmodules` через `scripts/submodule_walk.py` — graceful degradation: "
                 "приватные/неинициализированные субмодули помечены явно, а не битой ссылкой.")
    lines.append("")
    entries = submodule_walk_fn()
    by_group = defaultdict(list)
    for e in entries:
        top = e["path"].split("/")[1] if e["path"].startswith("sources/") else e["path"].split("/")[0]
        by_group[top].append(e)
    lines.append("| путь | update | SHA | статус |")
    lines.append("|---|---|---|---|")
    for group in sorted(by_group):
        for e in by_group[group]:
            sha = (e["sha"] or "—")[:10]
            lines.append(f"| `{e['path']}` | `{e['update']}` | `{sha}` | {e['status']} |")
    lines.append("")
    lines.append(f"_Всего субмодулей: {len(entries)}. "
                 "Инициализация: `git submodule update --init --checkout --depth 1 sources/<x>` "
                 "(флаг `--checkout` обязателен: без него субмодули с `update=none` тихо "
                 "пропускаются с exit 0; предразрешено, см. AGENTS.md)._")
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
    lines.append("Навигационный протокол: `index.md` → `maps/clusters/<cluster>.md` (MOC) → "
                 "`maps/entities/<entity>.md`. См. `CLAUDE.md`.")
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
            for d in cluster_ents:
                slug = d["path"].stem
                title = d["fm"].get("title", slug)
                lines.append(f"- [[{slug}]] — {title}")
        else:
            lines.append("_(нет entity-страниц с этим cluster-тегом — см. MOC выше)_")
        lines.append("")

    lines.append("## Все сущности по типу (`maps/entities/`)")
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
            slug = d["path"].stem
            title = d["fm"].get("title", slug)
            lines.append(f"- [[{slug}]] — {title}")
        lines.append("")
    unknown_types = set(by_type) - set(TYPE_ORDER)
    for t in sorted(unknown_types):
        items = by_type[t]
        lines.append(f"### {t} ({len(items)})")
        for d in items:
            slug = d["path"].stem
            lines.append(f"- [[{slug}]] — {d['fm'].get('title', slug)}")
        lines.append("")

    lines.append("## Реестры (`materials/`)")
    lines.append("")
    for d in sorted([x for x in other_docs if str(x["path"]).startswith("materials/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
    lines.append("")

    lines.append("## Канон (корень + decisions/)")
    lines.append("")
    for d in sorted([x for x in other_docs if not str(x["path"]).startswith("materials/")
                     and not str(x["path"]).startswith("maps/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
    lines.append("")

    lines.append(render_sources_section())
    lines.append("")

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"gen-index: wrote {OUT.relative_to(ROOT)} "
          f"({len(entities)} entities, {len(other_docs)} other docs)")


if __name__ == "__main__":
    main()
