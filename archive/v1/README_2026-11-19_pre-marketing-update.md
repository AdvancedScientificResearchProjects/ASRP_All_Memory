# asrp.memory

**Вторая память холдинга ASRP — курируемый навигационный слой + агрегатор материалов**
**ASRP's second memory — curated navigation layer + materials aggregator**

---

<div align="center">

| Repository / Репозиторий | Status / Статус |
|---|---|
| `asrp.memory` | ACTIVE / АКТИВЕН |

**Organization / Организация:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%2F%2FRU-brightgreen)]()
[![Mode](https://img.shields.io/badge/Mode-Private%20Brain-lightgrey)]()
[![Status](https://img.shields.io/badge/Status-Living%20Canon-success)]()

</div>

---

Part of Advanced Scientific Research Projects (ASRP) Ecosystem / Часть Экосистемы ASRP

> **EN:** This repository is the organization's private curated knowledge canon. **It never goes
> public** — a future public-facing surface would be a separate, purpose-built repository over
> already-public sibling repos, never a clone or mirror of this one.
> **RU:** Этот репозиторий — приватный курируемый канон знания организации. **Он никогда не
> публикуется** — будущая публичная поверхность (если появится) будет отдельным, специально
> построенным репозиторием поверх уже публичных сиблинг-репо, а не клоном/зеркалом этого.

---

## QUICK NAVIGATION / БЫСТРАЯ НАВИГАЦИЯ

| Section / Раздел | Description / Описание | Status / Статус |
|---|---|---|
| [Overview / Обзор](#overview--обзор) | What this repo is and why it's two-layered / Что это за репо и почему он двухслойный | Available / Доступно |
| [Architecture / Архитектура](#architecture--архитектура-мозг--материалы) | «Мозг» vs «материалы» / "Brain" vs "materials" | Available / Доступно |
| [Navigation / Навигация](#navigation--как-навигировать) | Entry points for AI agents and humans / Точки входа для ИИ-агентов и людей | Available / Доступно |
| [Materials Layer / Слой материалов](#materials-layer-sources--слой-материалов-sources) | 21 submodules in 9 topic groups / 21 субмодуль в 9 тематических группах | Available / Доступно |
| [Governance / Управление](#governance--open-questions--управление-и-открытые-вопросы) | Caveat-flags and their state / Caveat-флаги и их состояние | 2 open · 1 ruled (materials pending) · 1 resolved / 2 открыты · 1 решён (материалы ожидаются) · 1 закрыт |
| [Structure / Структура](#structure--структура) | Folder layout / Структура папок | Verified against the tree 2026-11-19 / Сверено с деревом 2026-11-19 |
| [Security / Безопасность](#security--sensitivity--безопасность-и-чувствительность) | Data-sensitivity policy / Политика чувствительности данных | Standard / Стандарт |
| [Maintenance / Обслуживание](#maintenance--обслуживание) | Preflight/postflight write ritual / Ритуал preflight/postflight | Standard / Стандарт |
| [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp) | Related repos / Связанные репозитории | Available / Доступно |
| [Contact / Контакты](#contact--контакты) | Org contact details / Контакты организации | Standard / Стандарт |

---

## OVERVIEW / ОБЗОР

### ENGLISH

The second memory of the ASRP holding (Advanced Scientific Research Projects) — a unified knowledge
aggregator for the organization: research, courses, publications, patents, legal documents, website
content, partnerships, and media mentions. One tree from which a human or an AI agent reads the
holding's accumulated knowledge, while every source keeps its own privacy (materials are separate
git repositories with their own access rights).

As of 2026-11-19: 148 entity pages (147 seed-generated + 1 hand-curated) across 6 clusters, 9 `materials/`
registries (7 curated + 2 generated), 4 ADRs, 21 source submodules, 235 tracked `.md` files outside `sources/`
(~138k words). Canon health, freshness, and open backlog are tracked in
[`investigations/README.md`](investigations/README.md) — latest [readiness audit](investigations/2026-07-19-readiness-audit.md).

### РУССКИЙ

Вторая память холдинга **ASRP** (Advanced Scientific Research Projects) — единый агрегатор знания
организации: исследований, курсов, публикаций, патентов, юридических документов, контента сайтов,
партнёрств и медиа-упоминаний. Одно дерево, из которого человек или AI-агент читает всё накопленное
знание холдинга, при этом каждый источник сохраняет собственную приватность (материалы — отдельные
git-репозитории со своими правами доступа).

По состоянию на 2026-11-19: 148 entity-страниц (147 из seed + 1 ручная) в 6 кластерах, 9 реестров `materials/`
(7 курируемых + 2 генерируемых), 4 ADR, 21 source-субмодуль, 235 отслеживаемых `.md`-файлов вне `sources/`
(~138 тыс. слов). Здоровье канона, свежесть и открытый backlog отслеживаются в
[`investigations/README.md`](investigations/README.md) — последний [аудит готовности](investigations/2026-07-19-readiness-audit.md).

---

## ARCHITECTURE / АРХИТЕКТУРА: «МОЗГ» ≠ «МАТЕРИАЛЫ»

**EN:** The repository is two-layered:

1. **"Brain"** (this superproject, edited continuously) — a curated navigation layer that fits
   entirely in an AI agent's context: cluster maps, identifier registries, glossary, memory policy,
   148 entity pages (147 generated from the ontology graph + 1 hand-curated).
2. **"Materials"** (`sources/`, "cold storage") — 21 git submodules: study repos, courses, website
   content, legal documents, press. Most are registered `update = none` — listed in `.gitmodules`
   but not cloned by default; an agent fetches a specific source on demand.

**RU:** Репозиторий двухслойный:

1. **«Мозг»** (этот суперпроект, редактируется постоянно) — курируемый навигационный слой, который
   целиком влезает в контекст AI-агента: карты по кластерам, реестры идентификаторов, глоссарий,
   политика памяти, 148 entity-страниц (147 сгенерированы из графа онтологии + 1 ручная).
2. **«Материалы»** (`sources/`, «холодное хранилище») — 21 git-субмодуль: study-репозитории, курсы,
   контент сайтов, юридические документы, пресса. Большинство подключены с `update = none` —
   регистрируются в `.gitmodules`, но не клонируются по умолчанию; агент подгружает конкретный
   источник по запросу.

---

## NAVIGATION / КАК НАВИГИРОВАТЬ

**EN — AI agent:** single entry point [`index.md`](index.md) (its first table routes question type → fact home → source; [`llms.txt`](llms.txt) is the short machine summary pointing to it) →
cluster MOC in [`maps/clusters/`](maps/clusters/) → a specific entity page in [`maps/entities/`](maps/entities/).
Facts (numbers, dates, IDs) come from the registries in [`materials/`](materials/). Overviews:
[`maps/overview.md`](maps/overview.md) (what ASRP does), [`maps/publication-lineage.md`](maps/publication-lineage.md),
[`maps/home.md`](maps/home.md) (secondary MOC-of-MOCs). Navigation protocol and conflict rules
— in [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) and [`memory-policy.md`](memory-policy.md).

**EN — Human:** same path — [`index.md`](index.md) for routing, or straight into the cluster
of interest; curators/maintainers start at [`ONBOARDING.md`](ONBOARDING.md).

**RU — AI-агент:** единая точка входа [`index.md`](index.md) (первая таблица маршрутизирует тип вопроса → дом факта → источник; [`llms.txt`](llms.txt) — краткая машинная сводка со ссылкой на него) →
кластерный MOC в [`maps/clusters/`](maps/clusters/) → конкретная entity-страница в [`maps/entities/`](maps/entities/).
Факты (номера, даты, ID) — из реестров [`materials/`](materials/). Обзоры:
[`maps/overview.md`](maps/overview.md) (чем занимается ASRP), [`maps/publication-lineage.md`](maps/publication-lineage.md),
[`maps/home.md`](maps/home.md) (вторичный MOC-of-MOCs). Протокол навигации и правила
конфликтов — в [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) и [`memory-policy.md`](memory-policy.md).

**RU — Человек:** тот же путь: [`index.md`](index.md) для маршрутизации, либо прямо в интересующий кластер;
кураторам/мейнтейнерам — начинать с [`ONBOARDING.md`](ONBOARDING.md).

---

## MATERIALS LAYER (`sources/`) / СЛОЙ МАТЕРИАЛОВ (`sources/`)

**EN:** 21 entries in `.gitmodules`, grouped by topic (not by sensitivity — privacy is an attribute
of the specific repository, not the folder):

**RU:** 21 запись в `.gitmodules`, сгруппированные по темам (не по чувствительности — приватность —
атрибут конкретного репозитория, не папки):

| Group / Группа | Submodules / Субмодулей | Content / Содержание |
|---|---|---|
| [`ecosystem-map/`](sources/ecosystem-map) | 1 | Ecosystem graph (kumu), whitepaper, MONEY_FLOW, marketing map — the seed source; the only public, fully-cloned submodule (`update = checkout`) / Граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed; единственный публичный, полностью клонированный субмодуль |
| [`knowledge/`](sources/knowledge) | 6 | `media-documents/`, `arcanum12th-documents/` (editorial articles EN/RU), `presentations/` (decks), `brand/` (brand system), `books/` and `av-archive/` (stubs: README spec only) / Редакционные материалы, презентации, бренд-система; `books/` и `av-archive/` — стабы (только README-спецификация) |
| [`courses-hub/`](sources/courses-hub) | 1 | Hub of 15 Arcanum12th school course repos (nested submodules, one pointer here) / Хаб из 15 course-репо школы Arcanum12th (вложенные субмодули, здесь один указатель) |
| [`research-hub/`](sources/research-hub) | 1 | DOI publication registry, 14 study repos (`studies/`), PDF reports (`reports/`) / Реестр публикаций по DOI, 14 study-репо (`studies/`), PDF-отчёты (`reports/`) |
| [`website-content/`](sources/website-content) | 4 | Extracted site content: `tech/`, `media/`, `arcanum12th/`; `science/` is a stub (content not extracted) / Извлечённый контент сайтов: `tech/`, `media/`, `arcanum12th/`; `science/` — стаб (контент не извлечён) |
| [`press/`](sources/press) | 1 | External media mentions (`press-mentions/`, `index.json`) + outreach log / Внешние упоминания в СМИ + лог аутрича |
| [`partnerships-hub/`](sources/partnerships-hub) | 1 | B2B partnership repo-docs (Wirebee×2, Osnova — nested submodules) / Хаб B2B-партнёрств (Wirebee×2, Osnova — вложенные субмодули) |
| [`commerce-hub/`](sources/commerce-hub) | 1 | Commerce-cluster project documents (Body Food System, BFS) / Проектные документы commerce-кластера (Body Food System) |
| [`legal/`](sources/legal) | 5 | `contracts/asrp/` (🔒 contracts and deals — never copy counterparty PII), `corporate/` (corporate records), `patents-hub/` (patent portfolio), `grants/` (stub), `data-dumps/education-backup/` (🔒 DB dump with student PII — never quote) / Договоры (🔒 PII контрагентов не выписывать), корпоративные записи, патентный портфель, гранты (стаб), архивный дамп БД (🔒 PII студентов — не цитировать) |

**EN:** Total 1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21. Per-submodule rows (path · repository · contents · update mode · pinned SHA) —
in the generated table [`index.md` § Источники](index.md).
**RU:** Итого 1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21. Построчно по каждому субмодулю (путь · репозиторий · содержимое · режим update ·
SHA) — в генерируемой таблице [`index.md` § Источники](index.md).

Full list of paths/URLs — in `.gitmodules`. Two org repos are empty and not connected
(`sub-contracts`, `patents-reverse-engineering`); the Kazpatent portfolio (7 repos) is a governance
stub, see below. `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — removed
from `sources/` by owner decision (2026-07-09).

Полный список путей/URL — в `.gitmodules`. Два репо в организации пусты и не подключены
(`sub-contracts`, `patents-reverse-engineering`); Kazpatent-портфель (7 репо) — governance-заглушка,
см. ниже. `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — удалены из
`sources/` по решению владельца (2026-07-09).

### Submodule passport standard / Стандарт паспорта субмодуля

Every submodule under `sources/` carries the same passport (checked by `scripts/lint.py` (g) when the
submodule is initialized) / У каждого субмодуля в `sources/` одинаковый паспорт (проверяет `scripts/lint.py` (g)):

- **`metadata.yaml`** — common top-level keys / общие ключи верхнего уровня:
  `id` (repo name) · `title` · `title_ru` · `organization` · `type` · `status` (`active|stub|planned|archived`) ·
  `data_classification` (`PUBLIC|INTERNAL|RESTRICTED`) · `description` · `description_ru` · `language` ·
  `memory_path` (mount point in asrp.memory) · `last_updated`. Repo-specific blocks may follow.
- **`README.md`** — right under the H1 a passport line (`<!-- asrp.memory:passport -->`): id · status ·
  classification · mount path · link to `metadata.yaml`; `RESTRICTED` repos add a no-PII warning, stubs a stub
  banner. Target section order for full READMEs: QUICK NAVIGATION → OVERVIEW → registry/catalog → STRUCTURE →
  SECURITY → ASRP ECOSYSTEM → CONTACT → NAVIGATION INDEX.
- What each submodule contains is listed in [`index.md` § Источники](index.md). `asrp.contracts` ignores `*.md`
  by design, so its passport is `metadata.yaml` only.

---

## GOVERNANCE & OPEN QUESTIONS / УПРАВЛЕНИЕ И ОТКРЫТЫЕ ВОПРОСЫ

**EN:** Recorded as caveat-flags in [`materials/identifiers.md`](materials/identifiers.md) (§ CAVEAT-ФЛАГИ, items a–h) — they
don't block the memory's operation. The table tracks the governance items and their current state; resolved rows are
kept for history, the registry is the source of truth:

**RU:** Зафиксированы как caveat-флаги в [`materials/identifiers.md`](materials/identifiers.md) (§ CAVEAT-ФЛАГИ, пункты a–h), не
блокируют работу памяти. Таблица ведёт governance-пункты и их текущее состояние; закрытые строки оставлены для истории,
источник истины — реестр:

| # | Item / Вопрос | Detail / Детали | State / Состояние |
|---|---|---|---|
| 1 | **UK entity DISSOLVED** / **UK-юрлицо РАСТВОРЕНО** | `Companies House 11022831` — DISSOLVED (2019); the earlier internal "reinstatement" data was refuted by a direct registry check / DISSOLVED (2019); прежние внутренние данные о reinstatement опровергнуты прямым запросом в реестр | ✅ Resolved 2026-07-14 — caveat (a) / Закрыт 2026-07-14 — caveat (a) |
| 2 | **IP under personal accounts** / **IP под личными аккаунтами** | 7 patent repos (`denisbanchenko`) + 3 of 4 US Copyright registrations are not on the org — single point of failure for the core IP portfolio / 7 патентных репозиториев и 3 из 4 регистраций US Copyright оформлены не на организацию | 🔴 Open, owner decision — caveat (b) / Открыт, решение владельца — caveat (b) |
| 3 | **`SUBMODULE_PAT` not configured** / **`SUBMODULE_PAT` не настроен** | Without it `bump-submodules.yml` can't update private-submodule pointers (workflow no-ops safely) / Без него workflow не может обновлять указатели приватных субмодулей (завершается no-op) | 🔴 Open — not a registry caveat; secret state is not checkable from the repo, see [`.github/workflows/README.md`](.github/workflows/README.md) / Открыт — не caveat реестра; наличие секрета из репо не проверяется |
| 4 | **Inspira-X + Body Food patents pending** / **Патенты Inspira-X + Body Food в ожидании** | Absent from the Kazpatent cabinet — owner-ruling: they exist in another patent account, materials pending / Отсутствуют в кабинете Kazpatent — owner-ruling: находятся в другом патентном аккаунте, материалы ожидаются | ⚖️ Ruled 2026-07-15, ⏳ materials pending — caveat (h) / Решён 2026-07-15, материалы ожидаются — caveat (h) |

---

## STRUCTURE / СТРУКТУРА

```
asrp.memory/
│
├── README.md                    # this file / этот файл
├── ONBOARDING.md                # front door for curators/maintainers / вход для кураторов
├── AGENTS.md / CLAUDE.md        # frontmatter schema + Ingest/Query/Lint processes; navigation protocol
├── memory-policy.md             # what belongs / is forbidden, sensitivity, Conflict Rule, Trust Order
├── _taxonomy.md                 # closed vocabulary — 16 entity types
├── log.md                       # append-only change journal
├── index.md / llms.txt          # GENERATED entry points (from frontmatter + .gitmodules) — do not edit by hand
├── ECOSYSTEM_GRAPH_SEED.md      # ontology seed (147 entities / 256 edges) — source for maps/entities/
│
├── decisions/                   # ADR — architectural decisions (ADR-0001..0004)
│
├── materials/                   # registries — the home of facts (keyed by external IDs)
│   ├── identifiers.md           #   legal entities, patents, copyrights, DOIs + caveat-flags (a–h)
│   ├── chronology.md · glossary.md · channels.md · partnerships-registry.md · claims-ledger.md
│   ├── aliases.md               #   entity aliases (input for link-harvest.py)
│   ├── evidence-map.md          #   GENERATED: entity → source documents (scripts/link-harvest.py)
│   ├── relations-ledger.md      #   GENERATED: sourced relations (scripts/apply-harvest.py)
│   ├── harvest/                 #   harvest finding-records (BRIEF.md + 6 corpus *.json)
│   └── presentations/           #   decks kept in the brain (gfs-founder-catalyst-2026/)
│
├── maps/
│   ├── overview.md              # what ASRP does, how the ecosystem works
│   ├── publication-lineage.md   # what each paper adds, which product it feeds
│   ├── home.md                  # secondary MOC-of-MOCs
│   ├── clusters/                # 6 cluster maps (rnd/media/commerce/consciousness/science/education)
│   ├── entities/                # 148 entity pages (147 seed-generated + 1 hand-curated)
│   └── hub-drafts/              # 4 ecosystem-relations drafts for study hubs + README.md
│
├── investigations/              # process snapshots — map→adversarial-verify, NOT canon;
│                                #   status of every file: investigations/README.md
├── docs/                        # historical project brief (README.md + 01..10) — NOT canon
│
├── scripts/                     # gen-index · gen-llms · gen-entities · lint · verify-freshness ·
│                                #   link-harvest · apply-harvest · bump-submodules · coverage-manifest ·
│                                #   submodule_walk (all *.py)
├── .github/workflows/           # CI: regen, lint, bump-submodules, freshness (+ README.md)
├── .eval/                       # navigation eval: golden.json, run_eval.py, results/
│
└── sources/                     # materials layer — 21 submodules, see index.md § Источники
```

---

## SECURITY & SENSITIVITY / БЕЗОПАСНОСТЬ И ЧУВСТВИТЕЛЬНОСТЬ

**EN:** This repo uses its own 3-tier sensitivity model (`memory-policy.md`), not a generic
public/internal split:

**RU:** Этот репозиторий использует собственную 3-уровневую модель чувствительности
(`memory-policy.md`), не типовое деление public/internal:

| Level / Уровень | Meaning / Значение |
|---|---|
| 🟢 **Public fact / Публичный факт** | Verified fact from a live source, external ID, or public site — no PII / Верифицированный факт из живого источника, внешний ID или публичный сайт — без PII |
| 🟡 **`sensitivity: internal`** | Own verified-but-sensitive business facts — draft deal terms, pipeline forecasts, unconfirmed revenue claims. Never counterparty/personal PII (names, IIN, bank details) even when the deal fact itself is recorded / Собственные верифицированные, но чувствительные бизнес-факты — черновые условия сделок, pipeline-прогнозы, неподтверждённые revenue-claim'ы. Никогда — персональные PII контрагента |
| ⛔ **Forbidden / Запрещено** | Secrets/tokens/credentials, student PII (EEG/genetics/GSR/dream diaries), unpublished pending-IP oncology observations — never in git, ever / Секреты/токены/креды, PII студентов, неопубликованные онко-наблюдения (pending IP) — никогда в git |

**EN:** Repository visibility is **Private** at the GitHub level, and — per standing decision — **this
brain never publishes**, regardless of GitHub visibility settings.
**RU:** Видимость репозитория на уровне GitHub — **Private**, и по устоявшемуся решению — **этот
мозг никогда не публикуется**, вне зависимости от настроек видимости GitHub.

---

## MAINTENANCE / ОБСЛУЖИВАНИЕ

**EN:** Preflight — read `index.md` and the relevant section. After meaningful work, update the
smallest relevant file (entity / registry / `log.md`); don't write memory for transient changes.
Full process — in `memory-policy.md` (Write Pattern, After-Work Update Prompt).

**RU:** Preflight — прочитай `index.md` и нужный раздел. После значимой работы — обнови наименьший
релевантный файл (entity / реестр / `log.md`), не пиши память для транзиентных изменений. Полный
процесс — в `memory-policy.md` (Write Pattern, After-Work Update Prompt).

---

## ASRP ECOSYSTEM / ЭКОСИСТЕМА ASRP

| Repository / Репозиторий | Role / Роль |
|---|---|
| [AdvancedScientificResearchProjects](https://github.com/AdvancedScientificResearchProjects) | ASRP GitHub organization / Организация ASRP на GitHub |
| [`asrp.tech`](https://asrp.tech) | Public site — portfolio, patrons, transparency / Публичный сайт — портфолио, меценаты, прозрачность |
| [`asrp.brand`](https://github.com/AdvancedScientificResearchProjects/asrp.brand) | Brand system — logo, colors, tokens (accent `#7B6AE0`) / Брендбук — логотип, цвета, токены |
| [`asrp.docs-templates`](https://github.com/AdvancedScientificResearchProjects/asrp.docs-templates) | Document letterhead (LaTeX) + CV pipeline / Фирменный бланк (LaTeX) + конвейер CV |
| [`ASRP_Track_Hub_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Track_Hub_Template) / [`ASRP_Single_Study_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Single_Study_Template) / [`ASRP_Portfolio_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Portfolio_Template) | House README/repo standard this file follows / Стандарт README/репо, которому следует этот файл |
| `asrp.press` · `asrp.media-documents` · `arcanum12th-documents` · `asrp.corporate-records` · `asrp.research-hub` | Sibling repos standardized under the same house style (Phase-1, 2026-07-17) / Сиблинг-репо, стандартизированные в том же стиле |
| [`denisbanchenko/Kazpatent_*`](https://github.com/denisbanchenko?tab=repositories&q=Kazpatent) | Patent repositories (IP basis) / Репозитории патентов (основа IP) |

---

## CONTACT / КОНТАКТЫ

| Field / Поле | Value / Значение |
|---|---|
| **Organization / Организация** | ТОО «Перспективные Научно-Исследовательские Разработки» / Advanced Scientific Research Projects LLP |
| **Country / Страна** | Republic of Kazakhstan / Республика Казахстан |
| **Website / Сайт** | [asrp.tech](https://asrp.tech) |
| **Email / Почта** | [info@asrp.tech](mailto:info@asrp.tech) |
| **Registered legal address (KZ entity) / Юридический адрес (юрлицо КАЗ)** | Kyzylorda Oblast, Baikonur, Republic of Kazakhstan / Кызылординская область, г. Байконур, Республика Казахстан |

---

## DISCLAIMER / ОТКАЗ ОТ ОТВЕТСТВЕННОСТИ

**EN:** This repository is an internal working canon, not a finished publication. It carries
explicit caveat-flags, unverified claims marked as such (`external-unverified`, `founder-disclosed`),
and open governance questions by design — the goal is an honest, self-correcting memory, not a
polished façade. Content is provisional and subject to change as the underlying sources change
(Conflict Rule: canon defers to the live source, then updates itself).

**RU:** Этот репозиторий — внутренний рабочий канон, а не готовая публикация. Он намеренно несёт
явные caveat-флаги, отмеченные как таковые неподтверждённые заявления
(`external-unverified`, `founder-disclosed`) и открытые вопросы управления — цель честная,
самокорректирующаяся память, а не отполированный фасад. Содержимое предварительно и подлежит
изменению по мере изменения исходных источников (Conflict Rule: канон уступает живому источнику,
затем обновляется по его результату).

---

Last Updated / Последнее обновление: 2026-11-19
Status / Статус: Living canon, steady-state maintenance (harvest exhausted 2026-07-15; MVP pass 2026-07-19) / Живой канон, режим устойчивого сопровождения

---

**ASRP RESEARCH STANDARD v2.1**

---

## NAVIGATION INDEX / НАВИГАЦИОННЫЙ ИНДЕКС

[Overview / Обзор](#overview--обзор) · [Architecture / Архитектура](#architecture--архитектура-мозг--материалы) · [Navigation / Навигация](#navigation--как-навигировать) · [Materials Layer / Слой материалов](#materials-layer-sources--слой-материалов-sources) · [Governance / Управление](#governance--open-questions--управление-и-открытые-вопросы) · [Structure / Структура](#structure--структура) · [Security / Безопасность](#security--sensitivity--безопасность-и-чувствительность) · [Maintenance / Обслуживание](#maintenance--обслуживание) · [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp) · [Contact / Контакты](#contact--контакты)
