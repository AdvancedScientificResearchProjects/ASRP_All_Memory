**[English](SOURCES.md) | Русский**

[← asrp.memory](../README.ru.md) · [Индекс руководства](README.ru.md)

<div align="center">

# Источники: слой материалов (`sources/`)

</div>

## Слой материалов

<!--n:submodules-->21<!--/n--> запись в `.gitmodules`, сгруппированные по темам (не по чувствительности — приватность — атрибут конкретного репозитория, не папки):

| Группа | Субмодулей | Содержание |
|---|---|---|
| [`ecosystem-map/`](../sources/ecosystem-map) | <!--n:grp_ecosystem_map-->1<!--/n--> | Граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed; единственный публичный, полностью клонированный субмодуль (`update = checkout`) |
| [`knowledge/`](../sources/knowledge) | <!--n:grp_knowledge-->6<!--/n--> | Редакционные материалы (`media-documents/`, `arcanum12th-documents/`, статьи EN/RU), презентации (`presentations/`), бренд-система (`brand/`); `books/` и `av-archive/` — стабы (только README-спецификация) |
| [`courses-hub/`](../sources/courses-hub) | <!--n:grp_courses_hub-->1<!--/n--> | Хаб из 15 course-репо школы Arcanum12th (вложенные субмодули, здесь один указатель) |
| [`research-hub/`](../sources/research-hub) | <!--n:grp_research_hub-->1<!--/n--> | Реестр публикаций по DOI, 14 study-репо (`studies/`), PDF-отчёты (`reports/`) |
| [`website-content/`](../sources/website-content) | <!--n:grp_website_content-->4<!--/n--> | Извлечённый контент сайтов: `tech/`, `media/`, `arcanum12th/`; `science/` — стаб (контент не извлечён) |
| [`press/`](../sources/press) | <!--n:grp_press-->1<!--/n--> | Внешние упоминания в СМИ (`press-mentions/`, `index.json`) + лог аутрича |
| [`partnerships-hub/`](../sources/partnerships-hub) | <!--n:grp_partnerships_hub-->1<!--/n--> | Хаб B2B-партнёрств (Wirebee×2, Osnova — вложенные субмодули) |
| [`commerce-hub/`](../sources/commerce-hub) | <!--n:grp_commerce_hub-->1<!--/n--> | Проектные документы commerce-кластера (Body Food System, BFS) |
| [`legal/`](../sources/legal) | <!--n:grp_legal-->5<!--/n--> | `contracts/asrp/` (🔒 договоры, PII контрагентов не выписывать), `corporate/` (корпоративные записи), `patents-hub/` (патентный портфель), `grants/` (стаб), `data-dumps/education-backup/` (🔒 архивный дамп БД, PII студентов — не цитировать) |

Итого <!--n:grp_sum-->1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21<!--/n-->. Построчно по каждому субмодулю (путь · репозиторий · содержимое · режим update · SHA) — в генерируемой таблице [`index.md` § Источники](../index.md).

Полный список путей/URL — в `.gitmodules`. Два репо в организации пусты и не подключены (`sub-contracts`, `patents-reverse-engineering`); Kazpatent-портфель (7 репо) — governance-заглушка, см. [Управление](GOVERNANCE.ru.md). `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — удалены из `sources/` по решению владельца (2026-07-09).

## Режимы update

Из <!--n:submodules-->21<!--/n--> субмодуля <!--n:sub_none-->20<!--/n--> подключены с `update = none` (записаны, зафиксированы, не клонируются) и <!--n:sub_checkout-->1<!--/n--> — с `update = checkout` (`ecosystem-map/`). Чтобы работать с одним источником, инициализируй его: `git submodule update --init --checkout --depth 1 sources/<x>`. Без `--checkout` субмодули с `update = none` тихо пропускаются. Еженедельный workflow `bump-submodules.yml` двигает зафиксированные указатели; ему нужен секрет `SUBMODULE_PAT`, без него он безопасно ничего не делает (см. [Управление](GOVERNANCE.ru.md)).

## Стандарт паспорта субмодуля

У каждого субмодуля в `sources/` одинаковый паспорт (проверяет `scripts/lint.py` (g), когда субмодуль инициализирован):

- **`metadata.yaml`** — общие ключи верхнего уровня: `id` (имя репо) · `title` · `title_ru` · `organization` · `type` · `status` (`active|stub|planned|archived`) · `data_classification` (`PUBLIC|INTERNAL|RESTRICTED`) · `description` · `description_ru` · `language` · `memory_path` (точка монтирования в asrp.memory) · `last_updated`. Далее могут идти блоки, специфичные для репо.
- **`README.md`** — сразу под H1 паспортная строка (`<!-- asrp.memory:passport -->`): id · status · classification · путь монтирования · ссылка на `metadata.yaml`; репо `RESTRICTED` добавляют предупреждение о PII, стабы — баннер стаба. Целевой порядок разделов полного README: QUICK NAVIGATION → OVERVIEW → реестр/каталог → STRUCTURE → SECURITY → ASRP ECOSYSTEM → CONTACT → NAVIGATION INDEX.
- Что лежит в каждом субмодуле — в [`index.md` § Источники](../index.md). `asrp.contracts` игнорирует `*.md` по замыслу, поэтому его паспорт — только `metadata.yaml`.
