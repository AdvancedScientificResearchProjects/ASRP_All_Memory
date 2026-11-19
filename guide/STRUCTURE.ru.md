**[English](STRUCTURE.md) | Русский**

[← asrp.memory](../README.ru.md) · [Индекс руководства](README.ru.md)

<div align="center">

# Структура: дерево папок

</div>

## Структура папок

Дерево ниже генерирует `tools/build_facts.py` по файлам, которые знает git, и по посчитанным фактам: несуществующий путь или отсутствующая в списке запись верхнего уровня останавливают сборку.

<!-- tree -->
```
asrp.memory/
├── README.md                     # главная страница (английская)
├── README.ru.md                  # главная страница (русская)
├── guide/                        # страницы-детали X.md + X.ru.md; assets/ = сгенерированные SVG
├── ONBOARDING.md                 # вход для кураторов
├── AGENTS.md                     # схема frontmatter + процессы Ingest/Query/Lint; протокол навигации
├── CLAUDE.md                     # протокол навигации (наследует AGENTS.md)
├── memory-policy.md              # что входит / запрещено, чувствительность, Conflict Rule, Trust Order
├── _taxonomy.md                  # закрытый словарь: 16 типов сущностей
├── log.md                        # журнал изменений только на дописывание
├── index.md                      # ГЕНЕРИРУЕМАЯ точка входа (frontmatter + .gitmodules); руками не править
├── llms.txt                      # ГЕНЕРИРУЕМАЯ краткая машинная сводка, руками не править
├── ECOSYSTEM_GRAPH_SEED.md       # seed онтологии (147 сущностей / 256 связей), исходник для maps/entities/
├── decisions/                    # ADR, архитектурные решения (ADR-0001..0004)
├── materials/                    # реестры, дом фактов (ключ — внешние ID)
│   ├── identifiers.md            # юрлица, патенты, авторские права, DOI + caveat-флаги (a–h)
│   ├── chronology.md             # даты и хронология
│   ├── glossary.md               # термины и именные методы
│   ├── channels.md               # соцсети и каналы
│   ├── partnerships-registry.md  # партнёры
│   ├── claims-ledger.md          # заявления ASRP против проверенных фактов
│   ├── open-questions.md         # открытые вопросы внутри study-репо + очередь решений владельца
│   ├── aliases.md                # алиасы сущностей (вход link-harvest.py)
│   ├── evidence-map.md           # ГЕНЕРИРУЕТСЯ: сущность → документы-источники (scripts/link-harvest.py)
│   ├── relations-ledger.md       # ГЕНЕРИРУЕТСЯ: связи с источником (scripts/apply-harvest.py)
│   ├── repositories.md           # ГЕНЕРИРУЕТСЯ: репозитории организации ↔ сущности (scripts/gen-repositories.py)
│   ├── harvest/                  # записи находок харвеста (BRIEF.md + 21 корпусных *.json)
│   └── presentations/            # деки, хранимые в мозге (gfs-founder-catalyst-2026/)
├── maps/                         # навигационный слой
│   ├── overview.md               # чем занимается ASRP, как работает экосистема
│   ├── publication-lineage.md    # что добавляет каждая статья, какой продукт питает
│   ├── home.md                   # вторичный MOC-of-MOCs
│   ├── clusters/                 # 6 карт кластеров (rnd/media/commerce/consciousness/science/education)
│   ├── entities/                 # 181 entity-страниц (147 из seed + 1 ручная + черновики из источников)
│   ├── studies/                  # 15 досье исследований
│   ├── stories/                  # истории-смысл (по одной на исследование) + README
│   ├── threads/                  # сквозные нити смысла между проектами + README
│   ├── company-overview.md       # картина компании на одной странице
│   ├── patents/                  # 7 досье патентных семейств
│   ├── courses/                  # 15 досье курсов
│   ├── articles/                 # связи материалов: статьи школы и СМИ
│   └── hub-drafts/               # 4 черновика связей экосистемы для study-хабов + README.md
├── investigations/               # процессные снимки — map→adversarial-verify, НЕ канон; статус каждого файла: investigations/README.md
├── docs/                         # исторический бриф проекта (README.md + 01..10), НЕ канон
├── scripts/                      # 13 скриптов (все *.py): gen-index · gen-llms · gen-entities · gen-repositories · gen-material-links · lint · verify-freshness · link-harvest · apply-harvest · bump-submodules · coverage-manifest · submodule_walk
├── .github/workflows/            # CI: regen, lint, bump-submodules, freshness (+ README.md)
├── .eval/                        # замер навигации: golden.json, run_eval.py, results/
├── graph/                        # ГЕНЕРИРУЕМЫЙ интерактивный граф памяти (index.html открывается с диска; README.md); приватный, не публикуется
├── tools/                        # инструменты витрины: факты, визуалы, выдержки, проверка без потерь, сборка графа; ci/verify.yml
├── tests/                        # регрессионный гейт витрины (python3 -m unittest discover -s tests)
├── archive/                      # прежний README, сохранён дословно
└── sources/                      # слой материалов, 21 субмодуль, см. index.md § Источники
```
<!-- /tree -->

Сверено с деревом 2026-11-19.

## Генерируемые и ручные файлы

Генерируемые файлы называют свой генератор и руками не правятся: `index.md` и `llms.txt` (`scripts/gen-index.py`, `scripts/gen-llms.py`), `materials/evidence-map.md`, `materials/relations-ledger.md`, `materials/repositories.md`, `maps/articles/`, а в этой витрине — числа в README.md и `guide/` (`tools/build_facts.py`), диаграммы (`tools/build_visuals.py`) и выдержки на главной (`tools/build_readme_excerpts.py`). Генерируемый файл чинится правкой генератора, а не результата.

`maps/entities/` — производная проекция реестров только для чтения (ADR-0002, один записываемый дом на факт); `scripts/gen-entities.py` при перегенерации стирает ручные правки, поэтому закрыт флагом `--force`.
