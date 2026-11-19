#!/usr/bin/env python3
"""Folder tree for guide/STRUCTURE*.md, built from the real tree and the computed facts.

`render(lang, F)` walks the files git knows about (tracked or not ignored), checks every path of the
spec exists, and aborts when a tracked top-level entry is missing from the spec, so the printed tree
cannot drift from the repository. Comments are in `en` / `ru`; `{key}` placeholders are facts.
"""
import glob
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (path, English comment, Russian comment, children)   path "" = no own line
SPEC = [
    ("README.md", "front page (English)", "главная страница (английская)"),
    ("README.ru.md", "front page (Russian)", "главная страница (русская)"),
    ("guide/", "detail pages X.md + X.ru.md; assets/ = generated SVG",
     "страницы-детали X.md + X.ru.md; assets/ = сгенерированные SVG", []),
    ("ONBOARDING.md", "front door for curators/maintainers", "вход для кураторов"),
    ("AGENTS.md", "frontmatter schema + Ingest/Query/Lint processes; navigation protocol", "схема frontmatter + процессы Ingest/Query/Lint; протокол навигации"),
    ("CLAUDE.md", "navigation protocol (inherits AGENTS.md)", "протокол навигации (наследует AGENTS.md)"),
    ("memory-policy.md", "what belongs / is forbidden, sensitivity, Conflict Rule, Trust Order",
     "что входит / запрещено, чувствительность, Conflict Rule, Trust Order"),
    ("_taxonomy.md", "closed vocabulary: 16 entity types", "закрытый словарь: 16 типов сущностей"),
    ("log.md", "append-only change journal", "журнал изменений только на дописывание"),
    ("index.md", "GENERATED entry point (frontmatter + .gitmodules); do not edit by hand",
     "ГЕНЕРИРУЕМАЯ точка входа (frontmatter + .gitmodules); руками не править"),
    ("llms.txt", "GENERATED short machine summary, do not edit by hand", "ГЕНЕРИРУЕМАЯ краткая машинная сводка, руками не править"),
    ("ECOSYSTEM_GRAPH_SEED.md", "ontology seed ({seed_entities} entities / {seed_edges} edges), source for maps/entities/",
     "seed онтологии ({seed_entities} сущностей / {seed_edges} связей), исходник для maps/entities/"),
    ("decisions/", "ADR, architectural decisions (ADR-{adr_range})", "ADR, архитектурные решения (ADR-{adr_range})"),
    ("materials/", "registries, the home of facts (keyed by external IDs)", "реестры, дом фактов (ключ — внешние ID)", [
        ("materials/identifiers.md", "legal entities, patents, copyrights, DOIs + caveat flags (a–h)",
         "юрлица, патенты, авторские права, DOI + caveat-флаги (a–h)"),
        ("materials/chronology.md", "dates and chronology", "даты и хронология"),
        ("materials/glossary.md", "terms and named methods", "термины и именные методы"),
        ("materials/channels.md", "social channels", "соцсети и каналы"),
        ("materials/partnerships-registry.md", "partners", "партнёры"),
        ("materials/claims-ledger.md", "what ASRP claims vs what is verified", "заявления ASRP против проверенных фактов"),
        ("materials/open-questions.md", "open questions inside the study repos + owner decision queue",
         "открытые вопросы внутри study-репо + очередь решений владельца"),
        ("materials/aliases.md", "entity aliases (input for link-harvest.py)", "алиасы сущностей (вход link-harvest.py)"),
        ("materials/evidence-map.md", "GENERATED: entity → source documents (scripts/link-harvest.py)",
         "ГЕНЕРИРУЕТСЯ: сущность → документы-источники (scripts/link-harvest.py)"),
        ("materials/relations-ledger.md", "GENERATED: sourced relations (scripts/apply-harvest.py)",
         "ГЕНЕРИРУЕТСЯ: связи с источником (scripts/apply-harvest.py)"),
        ("materials/repositories.md", "GENERATED: organisation repositories ↔ entities (scripts/gen-repositories.py)",
         "ГЕНЕРИРУЕТСЯ: репозитории организации ↔ сущности (scripts/gen-repositories.py)"),
        ("materials/harvest/", "harvest finding-records (BRIEF.md + {harvest_files} corpus *.json)",
         "записи находок харвеста (BRIEF.md + {harvest_files} корпусных *.json)"),
        ("materials/presentations/", "decks kept in the brain (gfs-founder-catalyst-2026/)",
         "деки, хранимые в мозге (gfs-founder-catalyst-2026/)"),
    ]),
    ("maps/", "navigation layer", "навигационный слой", [
        ("maps/overview.md", "what ASRP does, how the ecosystem works", "чем занимается ASRP, как работает экосистема"),
        ("maps/publication-lineage.md", "what each paper adds, which product it feeds",
         "что добавляет каждая статья, какой продукт питает"),
        ("maps/home.md", "secondary MOC-of-MOCs", "вторичный MOC-of-MOCs"),
        ("maps/clusters/", "{clusters} cluster maps (rnd/media/commerce/consciousness/science/education)",
         "{clusters} карт кластеров (rnd/media/commerce/consciousness/science/education)"),
        ("maps/entities/", "{entities} entity pages (147 seed-generated + 1 hand-curated + drafts from sources)", "{entities} entity-страниц (147 из seed + 1 ручная + черновики из источников)"),
        ("maps/studies/", "{studies} study dossiers", "{studies} досье исследований"),
        ("maps/stories/", "meaning-layer stories (one per study) + README", "истории-смысл (по одной на исследование) + README"),
        ("maps/threads/", "cross-project meaning threads + README", "сквозные нити смысла между проектами + README"),
        ("maps/company-overview.md", "company picture on one page", "картина компании на одной странице"),
        ("maps/patents/", "{patents} patent-family dossiers", "{patents} досье патентных семейств"),
        ("maps/courses/", "{courses} course dossiers", "{courses} досье курсов"),
        ("maps/articles/", "material links: school and media articles", "связи материалов: статьи школы и СМИ"),
        ("maps/hub-drafts/", "{hub_drafts} ecosystem-relations drafts for study hubs + README.md",
         "{hub_drafts} черновика связей экосистемы для study-хабов + README.md"),
    ]),
    ("investigations/", "process snapshots — map→adversarial-verify, NOT canon; status of every file: investigations/README.md",
     "процессные снимки — map→adversarial-verify, НЕ канон; статус каждого файла: investigations/README.md"),
    ("docs/", "historical project brief (README.md + {docs_range}), NOT canon",
     "исторический бриф проекта (README.md + {docs_range}), НЕ канон"),
    ("scripts/", "{scripts} scripts (all *.py): gen-index · gen-llms · gen-entities · gen-repositories · gen-material-links · lint · verify-freshness · link-harvest · apply-harvest · bump-submodules · coverage-manifest · submodule_walk",
     "{scripts} скриптов (все *.py): gen-index · gen-llms · gen-entities · gen-repositories · gen-material-links · lint · verify-freshness · link-harvest · apply-harvest · bump-submodules · coverage-manifest · submodule_walk"),
    (".github/workflows/", "CI: regen, lint, bump-submodules, freshness (+ README.md)",
     "CI: regen, lint, bump-submodules, freshness (+ README.md)"),
    (".eval/", "navigation eval: golden.json, run_eval.py, results/", "замер навигации: golden.json, run_eval.py, results/"),
    ("graph/", "GENERATED interactive graph of the memory (open index.html from disk; README.md); private, never deployed",
     "ГЕНЕРИРУЕМЫЙ интерактивный граф памяти (index.html открывается с диска; README.md); приватный, не публикуется"),
    ("tools/", "showcase tooling: facts, visuals, excerpts, no-loss check, graph builder; ci/verify.yml",
     "инструменты витрины: факты, визуалы, выдержки, проверка без потерь, сборка графа; ci/verify.yml"),
    ("tests/", "regression gate for the showcase (python3 -m unittest discover -s tests)",
     "регрессионный гейт витрины (python3 -m unittest discover -s tests)"),
    ("archive/", "the previous README, kept verbatim", "прежний README, сохранён дословно"),
    ("sources/", "materials layer, {submodules} submodules, see index.md § Источники",
     "слой материалов, {submodules} субмодуль, см. index.md § Источники"),
]
IGNORED_TOP = {".git", ".gitignore", ".gitmodules", ".pi", ".DS_Store"}


def tracked():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True,
                         cwd=ROOT).stdout.split("\n")
    return [x for x in out if x]


def docs_range():
    nums = sorted(re.match(r"(\d+)-", os.path.basename(f)).group(1) for f in glob.glob(os.path.join(ROOT, "docs", "[0-9]*.md")))
    return "%s..%s" % (nums[0], nums[-1])


def render(lang, F):
    files = tracked()
    tops = {x.split("/")[0] for x in files}
    spec_tops = {e[0].rstrip("/").split("/")[0] for e in SPEC}
    missing = sorted(t for t in tops - spec_tops if t not in IGNORED_TOP)
    if missing:
        raise SystemExit("tools/tree.py: tracked top-level entries missing from SPEC: %s" % missing)
    vals = dict(F)
    vals["docs_range"] = docs_range()
    col = 1 if lang == "en" else 2
    rows = []

    def exists(path):
        p = path.rstrip("/")
        return any(f == p or f.startswith(p + "/") for f in files) or os.path.exists(os.path.join(ROOT, p))

    def emit(entries, prefix, top):
        for i, e in enumerate(entries):
            last = i == len(entries) - 1
            if not exists(e[0]):
                raise SystemExit("tools/tree.py: path in SPEC does not exist: %s" % e[0])
            name = (e[0] if top else e[0].rstrip("/").split("/")[-1] + ("/" if e[0].endswith("/") else ""))
            rows.append((prefix + ("└── " if last else "├── "), name, e[col].format(**vals)))
            if len(e) > 3 and e[3]:
                emit(e[3], prefix + ("    " if last else "│   "), False)
            elif top:
                pass

    rows.append(("", "asrp.memory/", ""))
    emit(SPEC, "", True)
    width = max(len(a) + len(b) for a, b, c in rows if c) + 2
    out = []
    for a, b, c in rows:
        out.append((a + b).ljust(width) + "# " + c if c else a + b)
    return "\n".join(out)
