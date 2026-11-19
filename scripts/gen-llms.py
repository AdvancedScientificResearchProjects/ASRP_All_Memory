#!/usr/bin/env python3
"""
gen-llms.py — генерирует llms.txt (входная дверь для агента, формат llmstxt.org:
H1 + блокквот-саммари + H2-секции со ссылками) из того же frontmatter, что gen-index.py.

Запуск: python3 scripts/gen-llms.py   (из корня репозитория)
"""
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "llms.txt"

CLUSTER_LABELS = {
    "education": "Education", "science": "Science", "media": "Media",
    "rnd": "R&D / Deep Tech", "consciousness": "Consciousness Technology",
    "commerce": "Commerce & Lifestyle",
}
CLUSTER_ORDER = ["education", "science", "media", "rnd", "consciousness", "commerce"]


def parse_frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end == -1:
        return None
    try:
        return yaml.safe_load(text[3:end].strip()) or {}
    except Exception as e:
        print(f"WARNING: bad frontmatter in {path}: {e}", file=sys.stderr)
        return None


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


def count_edges():
    """Число рёбер в графе-seed = строки с `--[тип]-->` минус легенда. Считаем, не хардкодим."""
    seed = ROOT / "ECOSYSTEM_GRAPH_SEED.md"
    if not seed.exists():
        return None
    n = 0
    for line in seed.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("- ") and "--[" in s and "]-->" in s and "(from" not in s:
            n += 1
    return n


def main():
    docs = collect_docs()
    entities = [d for d in docs if str(d["path"]).startswith("maps/entities/")]
    other_docs = [d for d in docs if not str(d["path"]).startswith("maps/entities/")]

    lines = []
    lines.append("# asrp.memory")
    lines.append("")
    n_edges = count_edges()
    edges_txt = f" / {n_edges} связей" if n_edges else ""
    lines.append("> Вторая память экосистемы Advanced Scientific Research Projects (ASRP): "
                 f"курируемый навигационный слой + {len(entities)} entity-страниц графа онтологии"
                 f"{edges_txt} поверх субмодулей sources/ (первичные документы).")
    lines.append("")
    lines.append("## Start here")
    lines.append("- [index.md](./index.md) — ЕДИНАЯ точка входа: таблица «тип вопроса → дом факта → "
                 "источник-подтверждение», все сущности с фактами-однострочниками, реестры, субмодули")
    lines.append("- [maps/overview.md](./maps/overview.md) — чем занимается ASRP, как работает экосистема, проекты · "
                 "[maps/publication-lineage.md](./maps/publication-lineage.md) — что на чём стоит")
    lines.append("- [maps/stories/README.md](./maps/stories/README.md) — слой смысла: зачем исследование, "
                 "доказано vs заявлено, откуда и куда, как говорить снаружи (15 историй, не канон)")
    lines.append("- [maps/company-overview.md](./maps/company-overview.md) — картина компании на одной странице: "
                 "что доказано vs заявлено, что работает, IP-статус, как говорить снаружи, риски · "
                 "[maps/threads/README.md](./maps/threads/README.md) — 9 сквозных нитей между проектами (не канон)")
    lines.append("- [materials/open-questions.md](./materials/open-questions.md) — что не сходится внутри study-репо "
                 "(по классам) и очередь решений владельца; граница доказанного — S-строки "
                 "[materials/claims-ledger.md](./materials/claims-ledger.md)")
    lines.append("- Порядок доверия: sources/ (первичный документ) > materials/ (реестры) > maps/clusters/ "
                 "> maps/entities/ > investigations/, docs/ (не канон). Заявления ASRP о себе сверяй с "
                 "materials/claims-ledger.md")
    lines.append("- [AGENTS.md](./AGENTS.md) — контракт (схема, процессы) · "
                 "[memory-policy.md](./memory-policy.md) — что можно/нельзя писать (PII, секреты)")
    lines.append("")

    lines.append("## Реестры (materials/) — дома фактов")
    for d in sorted([x for x in other_docs if str(x["path"]).startswith("materials/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
    lines.append("")

    lines.append("## Карты (MOC)")
    lines.append("- [maps/home.md](./maps/home.md) — вторичный обзорный MOC-of-MOCs")
    for cl in CLUSTER_ORDER:
        moc_doc = next((d for d in other_docs if d["fm"].get("cluster") == cl and d["fm"].get("type") == "moc"), None)
        if moc_doc:
            title = moc_doc["fm"].get("title", cl)
            lines.append(f"- [{title}](./{moc_doc['path']}) — {CLUSTER_LABELS.get(cl, cl)}")
    lines.append("")

    lines.append(f"## Entity-страницы ({len(entities)}, `maps/entities/`)")
    by_type = defaultdict(list)
    for d in entities:
        by_type[d["fm"].get("type", "unknown")].append(d)
    for t in sorted(by_type):
        items = sorted(by_type[t], key=lambda d: d["fm"].get("title", ""))
        lines.append(f"- **{t}** ({len(items)}): " +
                     ", ".join(f"[{d['fm'].get('title', d['path'].stem)}](./{d['path']})" for d in items))
    lines.append("")

    lines.append("## Канон (корень + decisions/)")
    rest = sorted([x for x in other_docs if not str(x["path"]).startswith("materials/")
                   and not str(x["path"]).startswith("maps/")], key=lambda d: str(d["path"]))
    for d in rest:
        if not str(d["path"]).startswith("investigations/"):
            lines.append(f"- [{d['fm'].get('title', d['path'].stem)}](./{d['path']})")
    lines.append("")

    lines.append("## Optional")
    lines.append("- [ECOSYSTEM_GRAPH_SEED.md](./ECOSYSTEM_GRAPH_SEED.md) — сырой граф-онтология "
                 "(источник entity-страниц)")
    lines.append("- [_taxonomy.md](./_taxonomy.md) — 16 типов сущностей + namespaced-теги")
    lines.append("- `sources/` — субмодули материалов (большинство `update=none`, папка может быть пуста; "
                 "что внутри каждого — таблица в конце index.md)")
    lines.append("- [investigations/README.md](./investigations/README.md) — снимки исследований "
                 "(НЕ канон) со статусом циркуляции")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"gen-llms: wrote {OUT.relative_to(ROOT)} ({len(entities)} entities, {len(other_docs)} other docs)")


if __name__ == "__main__":
    main()
