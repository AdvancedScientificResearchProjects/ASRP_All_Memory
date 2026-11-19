**[English](README.md) | Русский**

<div align="center">

<img src="guide/assets/banner/hero-banner.ru.svg" width="100%" alt="asrp.memory: шесть узлов кластеров вокруг одного узла мозга с числом entity-страниц и три посчитанных числа (сгенерированная иллюстрация)">

# asrp.memory

**Вторая память холдинга ASRP — курируемый навигационный слой + агрегатор материалов**

| Репозиторий | Статус |
|---|---|
| `asrp.memory` | АКТИВЕН |

**Организация:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%2F%2FRU-brightgreen)]()
[![Mode](https://img.shields.io/badge/Mode-Private%20Brain-lightgrey)]()
[![Status](https://img.shields.io/badge/Status-Living%20Canon-success)]()
<!-- badges -->
![Entities](https://img.shields.io/badge/entity--%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86-181-1f6feb?style=flat-square)
![Sources](https://img.shields.io/badge/%D1%81%D1%83%D0%B1%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D0%B5%D0%B9_%D0%B8%D1%81%D1%82%D0%BE%D1%87%D0%BD%D0%B8%D0%BA%D0%BE%D0%B2-21-8957e5?style=flat-square)
![Eval](https://img.shields.io/badge/%D1%82%D0%BE%D1%87%D0%BD%D0%BE%D1%81%D1%82%D1%8C_%D0%B0%D0%B3%D0%B5%D0%BD%D1%82%D0%B0-97%25_%E2%86%92_97%25-34d399?style=flat-square)
<!-- /badges -->

</div>

Часть Экосистемы ASRP

> Этот репозиторий — приватный курируемый канон знания организации. **Он никогда не публикуется** — будущая публичная поверхность (если появится) будет отдельным, специально построенным репозиторием поверх уже публичных сиблинг-репо, а не клоном/зеркалом этого.

## Коротко

- **Что это.** Вторая память холдинга ASRP: курируемый навигационный слой (<!--n:entities-->181<!--/n--> entity-страниц, <!--n:clusters-->6<!--/n--> карт кластеров, <!--n:dossiers-->37<!--/n--> досье, <!--n:registries-->11<!--/n--> реестров, <!--n:adrs-->4<!--/n--> ADR) над <!--n:submodules-->21<!--/n--> репозиторием-источником в `sources/`. Приватный, не публикуется.
- **Что в нём сейчас.** <!--n:relations-->1047<!--/n--> связей с источником из <!--n:corpora-->21<!--/n--> корпусов, <!--n:articles_total-->96<!--/n--> статей школы и СМИ со связями (<!--n:links_total-->193<!--/n-->) к курсам, исследованиям, патентам и сущностям, <!--n:repos-->262<!--/n--> репозиториев организации, сопоставленных сущностям и путям.
- **Как найти факт.** Открой `index.md`: его первая таблица маршрутизирует тип вопроса в дом факта и в источник, который его подтверждает. Затем карта кластера, затем entity-страница, реестр или досье, затем первичный документ в `sources/`.
- **Что подтверждает факты.** Факты лежат в реестрах с ключом по внешним ID (DOI, номер патента, регистрационный номер); досье написаны по первичным документам; каждая связь статьи между проектами проверена дословной цитатой. Не всё ещё утверждено: <!--n:ent_draft-->36<!--/n--> entity-страниц и все <!--n:dossiers-->37<!--/n--> досье в статусе `draft`, <!--n:ent_unverified-->7<!--/n--> страниц — `external-unverified`.
- **Как память держат в порядке.** Отчётный линт, еженедельная сверка свежести внешних ID и замер на эталонном наборе чистым агентом: верных ответов <!--n:eval_before-->97<!--/n-->% → <!--n:eval_after-->97<!--/n-->%, ложных утверждений <!--n:eval_false_before-->0.0<!--/n-->% → <!--n:eval_false_after-->0.0<!--/n-->% (<!--n:eval_questions-->70<!--/n--> вопроса, по <!--n:eval_reps-->3<!--/n--> прогона).
- **Что открыто.** <!--n:owner_decisions-->14<!--/n--> решений владельца (уступка патентов, сроки Kazpatent, просмотр файлов в `sources/legal/` на персональные данные, утверждение черновиков), два открытых governance-пункта (таблица управления: 2 открыты · 1 решён, материалы ожидаются · 1 закрыт), слабые места замера (сначала DAAT Crystal). См. [Управление](guide/GOVERNANCE.ru.md).

## Быстрая навигация

| &nbsp;&nbsp;Иконка&nbsp;&nbsp; | Раздел | Что внутри |
|:---:|---|---|
| <img src="guide/assets/icons/architecture.svg" width="44" alt="иконка архитектуры"> | **[Архитектура](guide/ARCHITECTURE.ru.md)** | мозг и материалы, два слоя, порядок доверия, Conflict Rule |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="иконка навигации"> | **[Навигация](guide/NAVIGATION.ru.md)** | как агент или человек находит факт; реестры, досье, карты |
| <img src="guide/assets/icons/sources.svg" width="44" alt="иконка источников"> | **[Источники](guide/SOURCES.ru.md)** | <!--n:submodules-->21<!--/n--> субмодуль в <!--n:groups-->9<!--/n--> группах, режимы update, стандарт паспорта |
| <img src="guide/assets/icons/learning.svg" width="44" alt="иконка обучения"> | **[Обучение](guide/LEARNING.ru.md)** | алиасы, записи харвеста, реестр связей, реестр репозиториев, связи материалов |
| <img src="guide/assets/icons/quality.svg" width="44" alt="иконка качества"> | **[Качество](guide/QUALITY.ru.md)** | линт, свежесть, замер на агенте и числа было → стало |
| <img src="guide/assets/icons/governance.svg" width="44" alt="иконка управления"> | **[Управление](guide/GOVERNANCE.ru.md)** | caveat-флаги и их состояние, открытые решения владельца |
| <img src="guide/assets/icons/security.svg" width="44" alt="иконка безопасности"> | **[Безопасность](guide/SECURITY.ru.md)** | три уровня чувствительности, что никогда не попадает в git |
| <img src="guide/assets/icons/structure.svg" width="44" alt="иконка структуры"> | **[Структура](guide/STRUCTURE.ru.md)** | дерево папок, генерируемые файлы |
| <img src="guide/assets/icons/maintenance.svg" width="44" alt="иконка обслуживания"> | **[Обслуживание](guide/MAINTENANCE.ru.md)** | ритуал записи preflight/postflight, три процесса, CI, пересборка этой страницы |
| <img src="guide/assets/icons/ecosystem.svg" width="44" alt="иконка экосистемы"> | **[Экосистема ASRP](guide/ECOSYSTEM.ru.md)** | связанные репозитории, связь со study-хабами |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="иконка графа"> | **[Граф](graph/README.ru.md)** | интерактивный граф сущностей, досье и ссылок статей (локальный файл, приватный) |

Полный список: [индекс руководства](guide/README.ru.md).

**На этой странице:** [Архитектура](#архитектура) · [Навигация](#навигация) · [Слой материалов](#слой-материалов) · [Обучение](#обучение) · [Качество](#качество-и-замер) · [Управление](#управление-и-открытые-вопросы) · [Структура](#структура) · [Безопасность](#безопасность) · [Обслуживание](#обслуживание) · [Экосистема ASRP](#экосистема-asrp) · [Контакты](#контакты)

---

## Архитектура

<!-- excerpt ARCHITECTURE 0 -->
<div align="center">
<img src="guide/assets/diagrams/two-layers.ru.svg" width="100%" alt="Два слоя: мозг (индекс, карты, реестры, решения) слева, материалы (sources/, 21 субмодуль) справа; указатели идут вправо, первичные документы подтверждают факты влево; внизу порядок доверия от первичного документа до снимков">
</div>

Вторая память холдинга **ASRP** (Advanced Scientific Research Projects) — единый агрегатор знания организации: исследований, курсов, публикаций, патентов, юридических документов, контента сайтов, партнёрств и медиа-упоминаний. Одно дерево, из которого человек или AI-агент читает всё накопленное знание холдинга, при этом каждый источник сохраняет собственную приватность (материалы — отдельные git-репозитории со своими правами доступа).

По состоянию на 2026-11-19: <!--n:entities-->181<!--/n--> entity-страниц (<!--n:ent_verified-->138<!--/n--> verified, <!--n:ent_draft-->36<!--/n--> draft, <!--n:ent_unverified-->7<!--/n--> external-unverified) в <!--n:clusters-->6<!--/n--> кластерах, <!--n:dossiers-->37<!--/n--> досье, <!--n:registries-->11<!--/n--> реестров `materials/` (<!--n:reg_curated-->8<!--/n--> курируемых + <!--n:reg_generated-->3<!--/n--> генерируемых), <!--n:adrs-->4<!--/n--> ADR, <!--n:submodules-->21<!--/n--> source-субмодуль. Здоровье канона, свежесть и открытый backlog отслеживаются в [`investigations/README.md`](investigations/README.md) — последний [аудит готовности](investigations/2026-07-19-readiness-audit.md).

Репозиторий двухслойный:

1. **«Мозг»** (этот суперпроект, редактируется постоянно) — курируемый навигационный слой, который целиком влезает в контекст AI-агента: карты по кластерам, реестры идентификаторов, глоссарий, политика памяти, <!--n:entities-->181<!--/n--> entity-страниц (<!--n:seed_entities-->147<!--/n--> сгенерированы из графа онтологии, 1 ручная, остальные добавлены из первоисточников как черновики).
2. **«Материалы»** (`sources/`, «холодное хранилище») — <!--n:submodules-->21<!--/n--> git-субмодуль: study-репозитории, курсы, контент сайтов, юридические документы, пресса. Большинство подключены с `update = none` — регистрируются в `.gitmodules`, но не клонируются по умолчанию; агент подгружает конкретный источник по запросу.
<!-- /excerpt -->

Полная страница: [Архитектура](guide/ARCHITECTURE.ru.md)

---

## Навигация

<!-- excerpt NAVIGATION 0 -->
<div align="center">
<img src="guide/assets/diagrams/question-route.ru.svg" width="100%" alt="Маршрут вопроса: вопрос, затем index.md, затем MOC кластера, затем entity-страница, реестр или досье, затем первичный документ в sources/. Пунктирный короткий путь из index.md сразу в реестр или досье">
</div>

**AI-агент:** единая точка входа [`index.md`](index.md) (первая таблица маршрутизирует тип вопроса → дом факта → источник; [`llms.txt`](llms.txt) — краткая машинная сводка со ссылкой на него) → кластерный MOC в [`maps/clusters/`](maps/clusters/) → конкретная entity-страница в [`maps/entities/`](maps/entities/). Факты (номера, даты, ID) — из реестров [`materials/`](materials/). Обзоры: [`maps/overview.md`](maps/overview.md) (чем занимается ASRP), [`maps/publication-lineage.md`](maps/publication-lineage.md), [`maps/home.md`](maps/home.md) (вторичный MOC-of-MOCs). Протокол навигации и правила конфликтов — в [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) и [`memory-policy.md`](memory-policy.md).

**Человек:** тот же путь: [`index.md`](index.md) для маршрутизации, либо прямо в интересующий кластер; кураторам/мейнтейнерам — начинать с [`ONBOARDING.md`](ONBOARDING.md).

Факты и контекст лежат в разных местах. Факт (номер, дата, DOI, статус) берётся из реестра в `materials/`; связи и контекст — из MOC кластера, затем из entity-страницы. Entity-страница тоньше реестра: при расхождении прав реестр, а над ним — первичный документ в `sources/`.
<!-- /excerpt -->

Полная страница: [Навигация](guide/NAVIGATION.ru.md)

---

## Слой материалов

<!-- excerpt SOURCES 0 -->
<!--n:submodules-->21<!--/n--> запись в `.gitmodules`, сгруппированные по темам (не по чувствительности — приватность — атрибут конкретного репозитория, не папки):

| Группа | Субмодулей | Содержание |
|---|---|---|
| [`ecosystem-map/`](sources/ecosystem-map) | <!--n:grp_ecosystem_map-->1<!--/n--> | Граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed; единственный публичный, полностью клонированный субмодуль (`update = checkout`) |
| [`knowledge/`](sources/knowledge) | <!--n:grp_knowledge-->6<!--/n--> | Редакционные материалы (`media-documents/`, `arcanum12th-documents/`, статьи EN/RU), презентации (`presentations/`), бренд-система (`brand/`); `books/` и `av-archive/` — стабы (только README-спецификация) |
| [`courses-hub/`](sources/courses-hub) | <!--n:grp_courses_hub-->1<!--/n--> | Хаб из 15 course-репо школы Arcanum12th (вложенные субмодули, здесь один указатель) |
| [`research-hub/`](sources/research-hub) | <!--n:grp_research_hub-->1<!--/n--> | Реестр публикаций по DOI, 14 study-репо (`studies/`), PDF-отчёты (`reports/`) |
| [`website-content/`](sources/website-content) | <!--n:grp_website_content-->4<!--/n--> | Извлечённый контент сайтов: `tech/`, `media/`, `arcanum12th/`; `science/` — стаб (контент не извлечён) |
| [`press/`](sources/press) | <!--n:grp_press-->1<!--/n--> | Внешние упоминания в СМИ (`press-mentions/`, `index.json`) + лог аутрича |
| [`partnerships-hub/`](sources/partnerships-hub) | <!--n:grp_partnerships_hub-->1<!--/n--> | Хаб B2B-партнёрств (Wirebee×2, Osnova — вложенные субмодули) |
| [`commerce-hub/`](sources/commerce-hub) | <!--n:grp_commerce_hub-->1<!--/n--> | Проектные документы commerce-кластера (Body Food System, BFS) |
| [`legal/`](sources/legal) | <!--n:grp_legal-->5<!--/n--> | `contracts/asrp/` (🔒 договоры, PII контрагентов не выписывать), `corporate/` (корпоративные записи), `patents-hub/` (патентный портфель), `grants/` (стаб), `data-dumps/education-backup/` (🔒 архивный дамп БД, PII студентов — не цитировать) |

Итого <!--n:grp_sum-->1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21<!--/n-->. Построчно по каждому субмодулю (путь · репозиторий · содержимое · режим update · SHA) — в генерируемой таблице [`index.md` § Источники](index.md).

Полный список путей/URL — в `.gitmodules`. Два репо в организации пусты и не подключены (`sub-contracts`, `patents-reverse-engineering`); Kazpatent-портфель (7 репо) — governance-заглушка, см. [Управление](guide/GOVERNANCE.ru.md). `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — удалены из `sources/` по решению владельца (2026-07-09).
<!-- /excerpt -->

### Стандарт паспорта субмодуля

<!-- excerpt SOURCES 2 -->
У каждого субмодуля в `sources/` одинаковый паспорт (проверяет `scripts/lint.py` (g), когда субмодуль инициализирован):

- **`metadata.yaml`** — общие ключи верхнего уровня: `id` (имя репо) · `title` · `title_ru` · `organization` · `type` · `status` (`active|stub|planned|archived`) · `data_classification` (`PUBLIC|INTERNAL|RESTRICTED`) · `description` · `description_ru` · `language` · `memory_path` (точка монтирования в asrp.memory) · `last_updated`. Далее могут идти блоки, специфичные для репо.
- **`README.md`** — сразу под H1 паспортная строка (`<!-- asrp.memory:passport -->`): id · status · classification · путь монтирования · ссылка на `metadata.yaml`; репо `RESTRICTED` добавляют предупреждение о PII, стабы — баннер стаба. Целевой порядок разделов полного README: QUICK NAVIGATION → OVERVIEW → реестр/каталог → STRUCTURE → SECURITY → ASRP ECOSYSTEM → CONTACT → NAVIGATION INDEX.
- Что лежит в каждом субмодуле — в [`index.md` § Источники](index.md). `asrp.contracts` игнорирует `*.md` по замыслу, поэтому его паспорт — только `metadata.yaml`.
<!-- /excerpt -->

Полная страница: [Источники](guide/SOURCES.ru.md)

---

## Обучение

<!-- excerpt LEARNING 0 -->
<div align="center">
<img src="guide/assets/diagrams/learning-loop.ru.svg" width="100%" alt="Четыре дорожки от sources/ к мозгу: алиасы через link-harvest в карту свидетельств; записи харвеста через apply-harvest в реестр связей; тексты статей через gen-material-links в maps/articles; GitHub API через gen-repositories в реестр репозиториев">
</div>

Память учится по четырём дорожкам. Каждая читает первичные документы в `sources/`, проходит через скрипт и оставляет **генерируемый файл**, который называет свой генератор и руками не правится:

- **Алиасы → карта свидетельств.** [`materials/aliases.md`](materials/aliases.md) перечисляет имена, под которыми сущность встречается в текстах. `scripts/link-harvest.py` ищет их в источниках и пишет [`materials/evidence-map.md`](materials/evidence-map.md): сущность → документы, где она упомянута, плюс кандидаты в связи. На entity-страницах появляется блок «Упоминания в источниках».
- **Записи харвеста → реестр связей.** Читающие агенты пишут записи находок — <!--n:harvest_files-->21<!--/n--> JSON-файлов в [`materials/harvest/`](materials/harvest/). `scripts/apply-harvest.py` превращает их в [`materials/relations-ledger.md`](materials/relations-ledger.md): <!--n:relations-->1047<!--/n--> связей из <!--n:corpora-->21<!--/n--> корпусов, у каждой `path:line`, плюс <!--n:candidates-->144<!--/n--> кандидатов в новые сущности и <!--n:conflicts-->145<!--/n--> расхождений между документами.
- **Реестр репозиториев.** [`materials/repositories.md`](materials/repositories.md) перечисляет все <!--n:repos-->262<!--/n--> репозиториев организации по снимку GitHub API; <!--n:repos_linked-->134<!--/n--> привязаны к сущности и <!--n:repos_mounted-->45<!--/n--> подключены в `sources/`.
- **Связи материалов.** `scripts/gen-material-links.py` пишет [`maps/articles/`](maps/articles/README.md): <!--n:articles_total-->96<!--/n--> статей школы и СМИ с сериями и темами внутри проекта и <!--n:links_total-->193<!--/n--> связей от статей к курсам, исследованиям, патентам и сущностям. Каждая связь между проектами проверена дословной цитатой из статьи; без цитаты отброшено <!--n:school_dropped-->0<!--/n-->.

Связь в реестре — это то, что утверждает документ, а не проверенный факт: маркетинговые тексты и пресса говорят о планах как о сделанном. Проверяемые факты — в [`materials/identifiers.md`](materials/identifiers.md), статус заявлений — в [`materials/claims-ledger.md`](materials/claims-ledger.md). Реестр связей имеет `status: draft`.
<!-- /excerpt -->

Полная страница: [Обучение](guide/LEARNING.ru.md)

---

## Качество и замер

<!-- excerpt QUALITY 0 -->
<div align="center">
<img src="guide/assets/diagrams/eval-before-after.ru.svg" width="100%" alt="Столбцы верных ответов было и стало: факты 99,1 до 99,1 процента, обзор и проекты 87,5 до 94,9, глубина 95,8 до 95,8, все вопросы (52 было, 70 стало) 96,8 до 97,1; ложные утверждения 0,0 до 0,0 процента; вызовов инструментов на вопрос 6,70 до 6,60">
</div>

Цель работы над навигируемостью: новый агент, которому сказали только «иди в asrp.memory», сам находит верный и подтверждённый источником контекст об ASRP. Мерили на эталонном наборе из <!--n:eval_questions-->70<!--/n--> вопросов; отвечал чистый агент (`claude -p`, без памяти и истории, только чтение репозитория).

| Группа | Верно: было → стало | Ложные утверждения: было → стало | Вызовов инструментов на вопрос |
|---|---|---|---|
| Факты (<!--n:eval_questions_facts-->36<!--/n--> вопросов) | <!--n:eval_facts_before-->99.1<!--/n-->% → <!--n:eval_facts_after-->99.1<!--/n-->% | <!--n:eval_facts_false_before-->0.0<!--/n-->% → <!--n:eval_facts_false_after-->0.0<!--/n-->% | <!--n:eval_facts_calls_before-->6.85<!--/n--> → <!--n:eval_facts_calls_after-->6.58<!--/n--> |
| Обзор и проекты (<!--n:eval_questions_overview-->26<!--/n-->) | <!--n:eval_overview_before-->87.5<!--/n-->% → <!--n:eval_overview_after-->94.9<!--/n-->% | <!--n:eval_overview_false_before-->0.0<!--/n-->% → <!--n:eval_overview_false_after-->0.0<!--/n-->% | <!--n:eval_overview_calls_before-->5.29<!--/n--> → <!--n:eval_overview_calls_after-->6.44<!--/n--> |
| Глубина: исследования, патенты, код (<!--n:eval_questions_depth-->8<!--/n-->) | <!--n:eval_depth_before-->95.8<!--/n-->% → <!--n:eval_depth_after-->95.8<!--/n-->% | <!--n:eval_depth_false_before-->0.0<!--/n-->% → <!--n:eval_depth_false_after-->0.0<!--/n-->% | <!--n:eval_depth_calls_before-->7.42<!--/n--> → <!--n:eval_depth_calls_after-->7.25<!--/n--> |
| **Все <!--n:eval_questions-->70<!--/n--> вопроса** | **<!--n:eval_before_1-->96.8<!--/n-->% → <!--n:eval_after_1-->97.1<!--/n-->%** | **<!--n:eval_false_before-->0.0<!--/n-->% → <!--n:eval_false_after-->0.0<!--/n-->%** | **<!--n:eval_calls_before-->6.70<!--/n--> → <!--n:eval_calls_after-->6.60<!--/n-->** |

Основная модель замера — Haiku, <!--n:eval_reps-->3<!--/n--> повтора на вопрос (<!--n:eval_runs-->210<!--/n--> прогонов); дешёвая модель чувствительнее к навигации.
<!-- /excerpt -->

Полная страница: [Качество](guide/QUALITY.ru.md)

---

## Управление и открытые вопросы

<!-- excerpt GOVERNANCE 0 -->
Зафиксированы как caveat-флаги в [`materials/identifiers.md`](materials/identifiers.md) (§ CAVEAT-ФЛАГИ, пункты a–h), не блокируют работу памяти. Таблица ведёт governance-пункты и их текущее состояние; закрытые строки оставлены для истории, источник истины — реестр:

| # | Вопрос | Детали | Состояние |
|---|---|---|---|
| 1 | **UK-юрлицо РАСТВОРЕНО** | `Companies House 11022831` — DISSOLVED (2019); прежние внутренние данные о reinstatement опровергнуты прямым запросом в реестр | ✅ Закрыт 2026-07-14 — caveat (a) |
| 2 | **IP под личными аккаунтами** | 7 патентных репозиториев (`denisbanchenko`) и 3 из 4 регистраций US Copyright оформлены не на организацию — единая точка отказа для ядра IP-портфеля | 🔴 Открыт, решение владельца — caveat (b) |
| 3 | **`SUBMODULE_PAT` не настроен** | Без него `bump-submodules.yml` не может обновлять указатели приватных субмодулей (workflow безопасно завершается no-op) | 🔴 Открыт — не caveat реестра; наличие секрета из репо не проверяется, см. [`.github/workflows/README.md`](.github/workflows/README.md) |
| 4 | **Патенты Inspira-X + Body Food в ожидании** | Отсутствуют в кабинете Kazpatent — owner-ruling: находятся в другом патентном аккаунте, материалы ожидаются | ⚖️ Решён 2026-07-15, ⏳ материалы ожидаются — caveat (h) |
<!-- /excerpt -->

Полная страница: [Управление](guide/GOVERNANCE.ru.md) — остальные caveat-флаги и <!--n:owner_decisions-->14<!--/n--> открытых решений владельца.

---

## Структура

<!-- excerpt STRUCTURE 0 -->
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
├── scripts/                      # 14 скриптов (все *.py): gen-index · gen-llms · gen-entities · gen-repositories · gen-material-links · lint · verify-freshness · link-harvest · apply-harvest · bump-submodules · coverage-manifest · submodule_walk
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
<!-- /excerpt -->

Полная страница: [Структура](guide/STRUCTURE.ru.md)

---

## Безопасность

<!-- excerpt SECURITY 0 -->
Этот репозиторий использует собственную 3-уровневую модель чувствительности ([`memory-policy.md`](memory-policy.md)), не типовое деление public/internal:

| Уровень | Значение |
|---|---|
| 🟢 **Публичный факт** | Верифицированный факт из живого источника, внешний ID или публичный сайт — без PII |
| 🟡 **`sensitivity: internal`** | Собственные верифицированные, но чувствительные бизнес-факты — черновые условия сделок, pipeline-прогнозы, неподтверждённые revenue-claim'ы. Никогда — персональные PII контрагента (имена, ИИН, банковские реквизиты), даже если сам факт сделки записан |
| ⛔ **Запрещено** | Секреты/токены/креды, PII студентов (EEG/генетика/GSR/дневники снов), неопубликованные онкологические наблюдения (pending IP) — никогда в git |

Видимость репозитория на уровне GitHub — **Private**, и по устоявшемуся решению — **этот мозг никогда не публикуется**, вне зависимости от настроек видимости GitHub. Будущая публичная поверхность (если появится) будет отдельным, специально построенным репозиторием поверх уже публичных сиблинг-репо, а не клоном/зеркалом этого.
<!-- /excerpt -->

Полная страница: [Безопасность](guide/SECURITY.ru.md)

---

## Обслуживание

<!-- excerpt MAINTENANCE 0 -->
Preflight — прочитай `index.md` и нужный раздел. После значимой работы — обнови наименьший релевантный файл (entity / реестр / `log.md`), не пиши память для транзиентных изменений. Полный процесс — в `memory-policy.md` (Write Pattern, After-Work Update Prompt).

В [`AGENTS.md`](AGENTS.md) определены три процесса:

- **Ingest.** Новое знание: определи `type` и `cluster`, напиши или обнови наименьший релевантный файл (entity-страницу или реестр `materials/`), ключуй по внешнему ID, добавь минимум один wikilink в MOC (нет сирот), допиши строку в [`log.md`](log.md). Механика: запись находки, затем её дом, затем готовый патч в канон с аппрувом владельца (`investigations/2026-07-14-m1-cheap-ingest-design.md`).
- **Query.** Вопрос идёт в `index.md`, затем в карту кластера, затем на entity-страницу; bulk-контент — через стаб источника (см. [Навигация](guide/NAVIGATION.ru.md)).
- **Lint.** Frontmatter валиден по схеме, `type` из словаря, нет битых wikilinks и сирот, реестры ключуются по внешним ID, пары EN/RU не разошлись по `updated` (см. [Качество](guide/QUALITY.ru.md)).

Долговременные выводы коммитятся в `log.md` или `decisions/`. Секреты и PII студентов — никогда (см. [Безопасность](guide/SECURITY.ru.md)).
<!-- /excerpt -->

Полная страница: [Обслуживание](guide/MAINTENANCE.ru.md)

---

## Экосистема ASRP

<!-- excerpt ECOSYSTEM 0 -->
Часть Экосистемы ASRP (Advanced Scientific Research Projects). Организация: Advanced Scientific Research Projects (ASRP).

| Репозиторий | Роль |
|---|---|
| [AdvancedScientificResearchProjects](https://github.com/AdvancedScientificResearchProjects) | Организация ASRP на GitHub |
| [`asrp.tech`](https://asrp.tech) | Публичный сайт — портфолио, меценаты, прозрачность |
| [`asrp.brand`](https://github.com/AdvancedScientificResearchProjects/asrp.brand) | Брендбук — логотип, цвета, токены (акцент `#7B6AE0`) |
| [`asrp.docs-templates`](https://github.com/AdvancedScientificResearchProjects/asrp.docs-templates) | Фирменный бланк (LaTeX) + конвейер CV |
| [`ASRP_Track_Hub_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Track_Hub_Template) / [`ASRP_Single_Study_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Single_Study_Template) / [`ASRP_Portfolio_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Portfolio_Template) | Стандарт README/репо, которому следуют страницы этого репозитория |
| `asrp.press` · `asrp.media-documents` · `arcanum12th-documents` · `asrp.corporate-records` · `asrp.research-hub` | Сиблинг-репо, стандартизированные в том же стиле (Phase-1, 2026-07-17) |
| [`denisbanchenko/Kazpatent_*`](https://github.com/denisbanchenko?tab=repositories&q=Kazpatent) | Репозитории патентов (основа IP) |

Все <!--n:repos-->262<!--/n--> репозиториев организации с сущностью, к которой каждый относится, и путём монтирования в `sources/` — в [`materials/repositories.md`](materials/repositories.md).
<!-- /excerpt -->

Полная страница: [Экосистема ASRP](guide/ECOSYSTEM.ru.md)

---

## Контакты

| Поле | Значение |
|---|---|
| **Организация** | ТОО «Перспективные Научно-Исследовательские Разработки» (Advanced Scientific Research Projects LLP) |
| **Страна** | Республика Казахстан |
| **Сайт** | [asrp.tech](https://asrp.tech) |
| **Почта** | [info@asrp.tech](mailto:info@asrp.tech) |
| **Юридический адрес (юрлицо КАЗ)** | Кызылординская область, г. Байконур, Республика Казахстан |

---

## Отказ от ответственности

Этот репозиторий — внутренний рабочий канон, а не готовая публикация. Он намеренно несёт явные caveat-флаги, отмеченные как таковые неподтверждённые заявления (`external-unverified`, `founder-disclosed`) и открытые вопросы управления — цель честная, самокорректирующаяся память, а не отполированный фасад. Содержимое предварительно и подлежит изменению по мере изменения исходных источников (Conflict Rule: канон уступает живому источнику, затем обновляется по его результату).

---

Последнее обновление: 2026-11-19

Статус: Живой канон, режим устойчивого сопровождения (харвест исчерпан 2026-07-15; MVP-проход 2026-07-19)

---

**ASRP RESEARCH STANDARD v2.1**

---

## Навигационный индекс

[Архитектура](#архитектура) · [Навигация](#навигация) · [Слой материалов](#слой-материалов) · [Обучение](#обучение) · [Качество](#качество-и-замер) · [Управление](#управление-и-открытые-вопросы) · [Структура](#структура) · [Безопасность](#безопасность) · [Обслуживание](#обслуживание) · [Экосистема ASRP](#экосистема-asrp) · [Контакты](#контакты)

Язык: [EN](README.md) · [RU](README.ru.md)
