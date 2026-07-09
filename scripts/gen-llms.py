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
    for pattern in ["maps/**/*.md", "materials/**/*.md", "decisions/**/*.md", "*.md"]:
        for p in ROOT.glob(pattern):
            if p.name == "index.md" or p.is_dir():
                continue
            fm = parse_frontmatter(p)
            if fm is None:
                continue
            docs.append({"path": p.relative_to(ROOT), "fm": fm})
    return docs


def main():
    docs = collect_docs()
    entities = [d for d in docs if str(d["path"]).startswith("maps/entities/")]
    other_docs = [d for d in docs if not str(d["path"]).startswith("maps/entities/")]

    lines = []
    lines.append("# asrp.memory")
    lines.append("")
    lines.append("> Вторая память экосистемы Advanced Scientific Research Projects (ASRP): "
                 f"курируемый навигационный слой («мозг») + {len(entities)} entity-страниц, "
                 "сгенерированных из графа онтологии (147 сущностей / 256 связей), поверх "
                 "субмодулей sources/ (материалы, холодное хранилище). Начни с index.md, затем "
                 "иди по кластерным MOC в maps/clusters/, затем в maps/entities/<slug>.md.")
    lines.append("")

    lines.append("## Канон")
    for d in sorted([x for x in other_docs if not str(x["path"]).startswith("materials/")
                     and not str(x["path"]).startswith("maps/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
    lines.append("- [index.md](./index.md) — мастер-каталог (генерируется)")
    lines.append("")

    lines.append("## Карты (MOC)")
    lines.append("- [maps/home.md](./maps/home.md) — точка входа графа (MOC-of-MOCs)")
    for cl in CLUSTER_ORDER:
        moc_doc = next((d for d in other_docs if d["fm"].get("cluster") == cl and d["fm"].get("type") == "moc"), None)
        if moc_doc:
            title = moc_doc["fm"].get("title", cl)
            lines.append(f"- [{title}](./{moc_doc['path']}) — {CLUSTER_LABELS.get(cl, cl)}")
    lines.append("")

    lines.append("## Реестры (materials/)")
    for d in sorted([x for x in other_docs if str(x["path"]).startswith("materials/")],
                     key=lambda d: str(d["path"])):
        title = d["fm"].get("title", d["path"].stem)
        lines.append(f"- [{title}](./{d['path']})")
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

    lines.append("## Optional")
    lines.append("- [ECOSYSTEM_GRAPH_SEED.md](./ECOSYSTEM_GRAPH_SEED.md) — сырой граф-онтология "
                 "(источник entity-страниц)")
    lines.append("- [_taxonomy.md](./_taxonomy.md) — 16 типов сущностей + namespaced-теги")
    lines.append("- `sources/` — субмодули материалов (гигабайты контента; большинство "
                 "`update=none`, см. index.md для статуса каждого)")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"gen-llms: wrote {OUT.relative_to(ROOT)} ({len(entities)} entities, {len(other_docs)} other docs)")


if __name__ == "__main__":
    main()
