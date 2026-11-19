---
title: "Study dossier — GLOBAL MENTAL SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ МЕНТАЛЬНОЙ СИСТЕМЫ"
title_ru: "Досье исследования — GLOBAL MENTAL SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ МЕНТАЛЬНОЙ СИСТЕМЫ"
type: moc
lang: ru
source: "sources/research-hub/studies/gms/README.md"
related: ["[[gms]]", "[[asrp-exchange]]", "[[mental-object]]"]
status: draft
updated: 2026-11-19
---
# GLOBAL MENTAL SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ МЕНТАЛЬНОЙ СИСТЕМЫ

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study/blob/main/guide/FIGURES.md)

> История и смысл: [gms](../stories/gms.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

Все пути даны в смонтированной форме `sources/research-hub/studies/<slug>/<file>:<line>`; сокращение `:N` после пути означает другую строку того же файла.

## Суть

Репозиторий описывает Global Mental System (GMS) — «мета-кластер для синхронизации когнитивных процессов», слой экосистемы ASRP, который, по описанию, объединяет научные, образовательные и творческие проекты через токенизацию состояний сознания («Mental Objects») (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:54-58`). В общей с GFS архитектуре GMS — субстрат/маркетплейс (токенизированные состояния, биржа, реестр прав), а GFS — прогнозный слой поверх него (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:62-64`). Это плоское (без треков) описательное исследование без участников и измерений: оно пересказывает страницу продукта, общий whitepaper и граф памяти. Репозиторий сам заявляет, что маркетплейс GMS и ASRP.exchange — «conceptual / proposed, not deployed» (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:78-83`).

## Статус и хронология

- Статус исследования: «Preliminary / Предварительный», visibility private (исправлено 2026-07-18) — `sources/research-hub/studies/gms/metadata.yaml:8-9`.
- Структура: flat, без треков и без графа — `sources/research-hub/studies/gms/metadata.yaml:2`, `:94-95`.
- Статус продукта по живой странице `asrp.tech/en/projects/gms`: Active, 2023–2026 — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:57`, `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:115`.
- 2024-12-11 подан, 2025-01-13 принят, 2025-01-23 опубликован общий whitepaper GMS/GFS — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:28-30`.
- 2026-07-10 — дата QA-аудита — `sources/research-hub/studies/gms/analysis/QA_REVIEW.md:11`.
- 2026-07-11 — DOI whitepaper сверен через Crossref — `sources/research-hub/studies/gms/metadata.yaml:35`.
- 2026-08-12 — впервые прочитан сам PDF статьи; исправлены обе блок-схемы — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:98-100`, `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:7`.
- Команда исследования: Банченко, Савельев, Капустин, Овсянникова, Змиенко, Громыко — `sources/research-hub/studies/gms/metadata.yaml:62-90`.
- Патент: `patent.connected: false`; номер заявки Kazpatent для GMS не подтверждён и не утверждается — `sources/research-hub/studies/gms/metadata.yaml:23-24`, `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:206-214`.
- Пре-регистрации и версионных тегов нет.

## Дизайн и протокол

- Тип: описательный синтез по трём источникам — живая страница продукта, intake data-pack, каталог источников — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:19-20`.
- Порядок доверия источникам: живой сайт / реестр > активные документы > граф памяти — `sources/research-hub/studies/gms/catalog/sources.md:15-17`.
- Разделы: синтез экосистемы, продуктовый анализ ASRP.exchange, GMS-специфичное ядро whitepaper, каталог источников — `sources/research-hub/studies/gms/metadata.yaml:39-59`.
- Метод проверки связей: каждая связь сопоставлена с источником и «adversarially re-verified» (цитаты проверены) — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:8-10`.
- Правило охвата: полный разбор whitepaper живёт в репозитории GFS; здесь только GMS-сторона — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:4-8`.
- Групп, n, ослепления, оборудования, конечных точек нет — исследование не эмпирическое.

## Данные и артефакты

- В репозитории: `README.md`, `metadata.yaml`, шесть файлов `analysis/`, `catalog/sources.md`, `intake/gms-data-pack.md`, `intake/fable-brief.md`, `SPEC.md`, `STYLE_GUIDE.md`.
- `raw/` нет: первичного материала, кроме `intake/`, не поглощено — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:191-192`.
- PDF whitepaper лежит в другом репозитории ASRP (`Axionetic_Sensing_Reactions_Platform_in_Art:docs/…`) — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:25`.
- Заявлены, но в разреженном клоне отсутствуют: `diagrams/gms-ecosystem-map.mmd`, `diagrams/mental-object-lifecycle.mmd`, PNG-рендеры — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:82`, `sources/research-hub/studies/gms/analysis/QA_REVIEW.md:59`.
- Кода, API, датасетов, ценовых и roadmap-данных GMS / ASRP.exchange нет — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:116`, `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:70-72`.

## Результаты — как заявлено в репозитории

Измеренных результатов нет; ниже — описательные утверждения.

- GMS объединяет пять дочерних проектов: GFS, Arcanum12th, ASRP.science, ASRP.dance / ASRP.art, ASRP.Exchange — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:42`, `:50-60` — **интерпретация** (со страницы продукта и data-pack).
- Потоки данных: Arcanum12th_BOT (сны + биосенсоры) и Arcanum12th.education (био-данные) → аналитический слой GMS; ASRP.art объективирует SPR-сертифицированные состояния как Mental Objects; GFS потребляет GMS как субстрат — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:75-78` — **интерпретация** (из графа памяти, `:69`).
- Whitepaper: 20 стр., 7 авторов (Banchenko, Kapustin, Bilovodenko, Ovseannicova, Savelev, Sepehri, Grivtsova) — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:26-27` — **измерено** (библиографический факт).
- Точное название статьи (с p. 1 PDF): «Technological Transformations, Formation of GMS … and GFS … 'Banchenko-Market' (Global Market of Lucid Dreams and Other Transcendental States of Consciousness)» — `sources/research-hub/studies/gms/metadata.yaml:29` — **измерено**.
- «Banchenko-Market» в смысле whitepaper — маркетплейс токенизированных состояний сознания, считываемых EEG / MEG / fMRI / fNIRS — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:51-53` — **интерпретация** (концепт статьи).
- QRL (подпись XMSS) — реестр токенизации Mental Objects; «Kapusta» — криптовалюта с двойным смыслом названия — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:64-67` — **интерпретация**.
- Figure 4 статьи: ввод ментальной структуры → БД GMS → пост-обработка с генерацией уникального идентификатора → «sell or store?» → полные права или лицензия → токен → назначение прав создателю → учёт в аккаунте создателя — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:50-60` — **измерено** (прочитано по статье).
- У ASRP.exchange собственная БД, отдельная от БД GMS; запрос покупателя сначала попадает на биржу — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:106-108` — **измерено** (по статье).
- ASRP.exchange: классы торгуемого контента — сны, осознанные сны, мистические переживания, предсказания (таро / астрология / ясновидение), интуитивные решения, ASC-арт — `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:23-28` — **интерпретация** (страница продукта).
- Флоу ASRP.exchange: Registration → Content upload → Verification (uniqueness / value) → Exchange / Sale / Rental; расчётный токен — KAPUSTA.money — `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:39`, `:56` — **план / концепт**.
- Рыночная капитализация и выручка: никакие экономические цифры не утверждаются как реализованные — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:81-83`.

## Ограничения и оговорки

- «Conceptual / proposed, not deployed» — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:78`.
- Нет отдельной публикации GMS, нет опубликованного кода/API, номер патента не подтверждён — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:85-88`.
- До 2026-08-12 все утверждения о жизненном цикле Mental Object выводились из двухстрочного резюме data-pack; «The article itself had never been read» — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:5-7`.
- Извлечение PDF: двухколоночная вёрстка, строки колонок перемешиваются; шаги сверены по отрисованным страницам — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:38-41`.
- «Kapusta runs on QRL» — не подтверждено ни одним источником — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:197-204`.
- Описание Kapusta как рейтинг-субстрата не принадлежит собственному MASTER-файлу GMS (он Kapusta не упоминает), а взято из внутренней ecosystem-map — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:192-196`.
- Rebis: понижено до тематической связи; в архитектурных файлах GMS отсутствует — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:257-259`.
- Не установлено, что патент GFS покрывает субстрат GMS — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:40-43`.
- Все файлы: «All findings are preliminary and subject to validation» — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:130`.
- Внутренние несоответствия (найдено при чтении):
  - DOI whitepaper: `verified_against_source: true` в `sources/research-hub/studies/gms/metadata.yaml:35`, но «TO VERIFY» в `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:33-36` и «`verified_against_source: false`» в `sources/research-hub/studies/gms/analysis/QA_REVIEW.md:40`.
  - Название статьи: дано дословно в `sources/research-hub/studies/gms/metadata.yaml:29`, но «not asserted» в `sources/research-hub/studies/gms/analysis/QA_REVIEW.md:41`.
  - Статус: «Preliminary» (`sources/research-hub/studies/gms/metadata.yaml:9`) против «Active, 2023–2026» (`sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:115`).
  - «same patent-holder — ASRP ТОО ПНИР» (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:61`) против исправленного реестра GFS, где заявители — три физлица (`sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32`).
  - Блок-схемы (a)/(b) в `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:88-95` оставлены в тексте, хотя ниже признаны неточными (`:98`).
  - «GFS … has a versioned live API» (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:87-88`) против Трека 4 GFS: на домене продукта нет маршрута анализа (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:70`).

## Связи с экосистемой ASRP

- [[gfs]] — прогнозный слой поверх GMS; потребляет GMS как субстрат — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:78`.
- [[pub-gms-gfs-whitepaper]] — единственная публикация, общая с GFS, DOI `10.33140/JIBF.03.01.03` — `sources/research-hub/studies/gms/metadata.yaml:28`.
- [[gms-patent]] — номер не подтверждён, `connected: false` — `sources/research-hub/studies/gms/metadata.yaml:24`.
- [[gfs-patent]] — не установлено, что покрывает субстрат GMS — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:41`.
- [[asrp-exchange]] — продуктовый слой GMS, биржа состояний сознания — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:60`.
- [[kapusta-money]] — расчётный токен ASRP.exchange — `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:56`.
- [[quantum-resistant-ledger]] — реестр токенизации Mental Objects — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:64`.
- [[arcanum12th-bot]] — заявленный вход: сны + биосенсоры — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:75`.
- [[arcanum12th-education]] — заявленный вход: био-данные — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:76`.
- [[asrp-art]] — объективирует SPR-сертифицированные состояния как Mental Objects; сертифицирует ASC-арт для биржи — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:77`, `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:57`.
- [[axionetic-patent]] — открытое расхождение номеров: «327274 от 18.11.2024» против KZ 2025/0592.1 + PCT 412362 — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:141-146`.
- [[asrp-science]] — дочерний проект (научный журнал) — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:56`.
- [[asrp-dance]] — дочерний проект (творческие практики) — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:57`.
- [[pub-banchenko-market]] — другая статья (DOI `10.55186/2413046X_2023_8_8_414`) под тем же ярлыком «Banchenko-Market»; коллизия имён, TO VERIFY — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:433`.
- [[asrp-too-pnir-kazakhstan]] — в репо «патентодержатель» (BIN ***REMOVED***); реестр: заявители — физлица, ТОО — адрес/плательщик пошлин (решение владельца 2026-11-19) — `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:61-62`.
- [[denis-banchenko]], [[mykhailo-kapustin]], [[vlada-bilovodenko]], [[valeria-ovseannicova]], [[ivan-savelev]], [[alireza-sepehri]], [[irina-grivtsova]] — семь авторов whitepaper — `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:27`.
- [[rebis]] — партнёр по нейроинтерфейсам, указан для ASRP.art и GMS; связь тематическая — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:250-252`.

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`e2c4e463`. Префикс `S/` = `sources/research-hub/studies/gms/`. Входные данные: `materials/harvest/deep/gms.json` (не канон).

GMS is presented as a flat, single-topic study of the ASRP ecosystem layer for tokenized consciousness states. It reads a shared GMS/GFS whitepaper (Figures 4-5 re-read 2026-08-12) and a product page. The repo states that no GMS code, API, dataset or confirmed patent number exists, and that the marketplace is a conceptual proposal, not a deployed product or realised revenue.

### Доказано (есть в репозитории)

- Whitepaper title recorded verbatim from p.1 of the article; the PDF p.1 title matches (re-checked by PyMuPDF). (`S/analysis/whitepaper-figures.md:29`)
- Figure 4 store branch: if the user stores the structure the process ends; rights are assigned only on the sell path (PDF p.14 contains the same sentence). (`S/analysis/whitepaper-figures.md:130`)
- Figure 5: ASRP.exchange initiates transfer of rights from the creator or owner to the buyer (PDF p.15 same wording, re-checked). (`S/analysis/whitepaper-figures.md:160`)
- The repo does not assert a GMS Kazpatent number: metadata sets patent.connected false and says the number is not confirmed. (`S/metadata.yaml:19`)
- No GMS code or API is published in this repo (file listing confirms: markdown, mmd, png only). (`S/archive/README_2026-11-19_pre-showcase.md:87`)
- The lifecycle chains in gms-whitepaper-elements were wrong and are corrected in whitepaper-figures (dated correction 2026-08-12). (`S/analysis/gms-whitepaper-elements.md:98`)
- Primary-source check: the whitepaper p.13 says the Kapusta cryptocurrency is based on QRL. This contradicts the repo's ecosystem-relations claim that no source states it (see memory_gaps). (`S/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf:p13`) *(источник — PDF/не сверено текстовым поиском)*

### Заявлено, но не доказано

- GMS and GFS share one patent-holder, ASRP TOO PNIR. Memory identifiers record that the TOO is address/fee payer and applicants are individuals (owner ruling: do not write that the company owns the patents). (`S/archive/README_2026-11-19_pre-showcase.md:61`)
- GFS has a versioned live API (comparison claim, not checked in this read). (`S/archive/README_2026-11-19_pre-showcase.md:88`)
- Product status Active 2023-2026 per live product page (not re-fetched). The repo's own metadata says Preliminary. (`S/analysis/MASTER_gms-ecosystem.md:115`)
- Whitepaper DOI marked verified via Crossref on 2026-07-11, but the repo's other files say TO VERIFY on the journal page. (`S/metadata.yaml:35`)
- Kapusta.money as the rating-system substrate: the source is an internal ecosystem-map not in this repo. (`S/analysis/ecosystem-relations.md:182`)
- Child-project inbound flows (Arcanum12th, ASRP.art) come from the ASRP memory graph, not a primary document. (`S/analysis/MASTER_gms-ecosystem.md:69`)
- ASRP.art patent number 327274 (18.11.2024) cited by an external media document; not tied to KZ 2025/0592.1 + PCT 412362 in any source reviewed (TO VERIFY). (`S/analysis/ecosystem-relations.md:141`)
- Rebis is a GMS partner: credit on the ASRP collaborations page (external to this repo). (`S/analysis/ecosystem-relations.md:252`)

### Статус сейчас

- Repo status label: Preliminary (metadata; README badge). Product page label Active. The memory overview says Development: three labels, owner decision needed. (`S/metadata.yaml:9`)
- Whitepaper (PDF p.13) says the Kapusta emission 'has been prepared and will be launched soon' (not launched as of the article). (`S/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf:p13`) *(источник — PDF/не сверено текстовым поиском)*
- Patent connection: not connected; GMS Kazpatent number unconfirmed; owner TODO. (`S/metadata.yaml:24`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[global-forecasting-system]] — зависит от: sibling; shares the whitepaper and team (`S/archive/README_2026-11-19_pre-showcase.md:64`: «GFS is the forecasting layer built on top of it.»)
- [[kazpatent]] — упоминает: unconfirmed GMS Kazpatent repo (`S/metadata.yaml:18`: «A denisbanchenko/Kazpatent_* GMS repo is referenced in ASRP memory»)
- [[axionetic-art]] — использует данные: holds the whitepaper PDF (`S/analysis/whitepaper-figures.md:25`: «`Axionetic_Sensing_Reactions_Platform_in_Art:docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf`»)
- [[banchenko-dream-research]] — упоминает: source of the other Banchenko-Market (`S/analysis/ecosystem-relations.md:375`: «sibling `Banchenko_Dream_Research_Study` repo (DOI»)
- [[osf]] — упоминает: do-not-confuse DOI 10.17605/OSF.IO/P9KHU (`S/analysis/gms-whitepaper-elements.md:36`: «with the OSF project DOI»)
- [[rebis]] — упоминает: thematic partner credit, not architecture (`S/analysis/ecosystem-relations.md:252`: «Projects: ASRP.art, Global Mental System»)
- [[hyperbolic-blood-plasma]] — упоминает: ecosystem reference table, no link (`S/archive/README_2026-11-19_pre-showcase.md:260`: «Blood plasma coagulation / Свёртываемость плазмы»)
- [[hyperbolic-agricultural]] — упоминает: ecosystem reference table, no link (`S/archive/README_2026-11-19_pre-showcase.md:261`: «Plant & seed growth / Рост растений и семян»)
- [[kyryl-zmiienko]] — упоминает: team; RU spelling TODO owner (`S/archive/README_2026-11-19_pre-showcase.md:157`: «Senior AI Engineer / Старший ИИ-инженер»)
- [[aleksandr-gromyko]] — упоминает: team; RU spelling TODO owner (`S/archive/README_2026-11-19_pre-showcase.md:158`: «Lead Backend Developer»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** Patent-holder of GMS/GFS is ASRP ТОО ПНИР (dossier maps/studies/gms.md line 102 and asrp-too-pnir-kazakhstan owns gms-patent/gfs-patent edges) → **В репозитории:** same patent-holder — ASRP ТОО ПНИР (repo README, EN and RU) (`S/archive/README_2026-11-19_pre-showcase.md:61`) → **Поправка:** Owner ruling: applicants are individuals. Memory identifiers.md:25 already says TOO is address/fee payer. Drop the company-owns edges; repo wording should say applicants are individuals.
- **Было:** Kapusta.money is NOT stated to run on QRL (maps/entities/kapusta-money.md; repo ecosystem-relations Correction 2) → **В репозитории:** No source states that Kapusta.money itself runs on the QRL; whitepaper p.13 says 'Our cryptocurrency, based on the Quantum Resistant Ledger (QRL)' (`S/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art/docs/2025-J-Invest-Bank-Finance_Vol3_GMS-GFS-Right-Brain-Technologies-Banchenko-Market-EN_RU.pdf:p13; repo analysis/ecosystem-relations.md:198`) → **Поправка:** Repo must retract the negative claim and cite PDF p.13 (primary source). Memory kapusta-money.md should carry 'based on QRL per whitepaper p.13 (narrative, not implemented)'. Also memory quantum-resistant-ledger edge 'substrate for' is consistent with p.13.
- **Было:** Banchenko-Market (whitepaper sense) is a EEG/MEG/fMRI/fNIRS marketplace; the repo's naming-collision section calls it 'settled on the QRL ledger' → **В репозитории:** gms-whitepaper-elements.md section 2 does not mention QRL; the QRL claim sits only in ecosystem-relations section 9. The same section says the label appears in 4 files; grep finds 8 (`S/analysis/ecosystem-relations.md:373`) → **Поправка:** Repo-internal fix: align section 9 with section 2 and correct the file count (8 files: metadata, QA_REVIEW, whitepaper-figures, SPEC, sources, gms-whitepaper-elements, ecosystem-relations, gms-data-pack).
- **Было:** gms-patent entity status: verified; cluster rnd; covers gms → **В репозитории:** patent.connected: false; application number not confirmed (`S/metadata.yaml:24`) → **Поправка:** Memory: set gms-patent status to unconfirmed/draft; no number; keep 'covers' only as a claim.
- **Было:** identifiers.md:63 treats the 327274 (18.11.2024) filing as a priority claim that evolved into KZ 2025/0592.1 → **В репозитории:** The link between 327274 and KZ 2025/0592.1 + PCT 412362 was never tied together in any source reviewed (TO VERIFY) (`S/analysis/ecosystem-relations.md:144`) → **Поправка:** Memory: downgrade to TO VERIFY until the owner checks Kazpatent/PCT registries. Not resolved here (owner decision).
- **Было:** Diagrams (.mmd) and rendered PNGs are absent in the sparse clone (dossier line 48); the study's 'what is not read' lists diagrams as absent → **В репозитории:** diagrams/gms-ecosystem-map.mmd, diagrams/mental-object-lifecycle.mmd and diagrams/rendered/*.png (41.7 KB, 9.3 KB) are present in the working tree at e2c4e46 (`S/diagrams/rendered/gms-ecosystem-map.png`) → **Поправка:** Memory: update the study dossier clone-state note; diagrams are present in the full repo clone.
- **Было:** Dossier 'what is not read' (lines 129-137): whitepaper-figures Figure 5-6 unread; ecosystem-relations sections 2, 3, 7-9 headings only → **В репозитории:** whitepaper-figures.md (266 lines, Figures 4-6, section 15) and ecosystem-relations.md (461 lines, all 10 sections) are full, readable files; both dated 2026-08-12 (`S/analysis/whitepaper-figures.md:45`) → **Поправка:** Memory: re-harvest the study dossier from the full text; the Rebis, Banchenko-Market and ASRP.art sections are substantive.
- **Было:** Rebis: 'сущности в памяти нет' (no Rebis entity page) → **В репозитории:** ecosystem-relations section 6 names Rebis as partner; memory has maps/entities/rebis.md (now present) (`S/analysis/ecosystem-relations.md:252`) → **Поправка:** Memory dossier: drop the 'no entity' note; the Rebis entity exists and cites the collaborations page.
- **Было:** GMS status: three labels (site Development in overview.md:84; repo Preliminary; product page Active) → **В репозитории:** metadata status Preliminary; MASTER states Active, 2023-2026 from the live page (`S/metadata.yaml:9`) → **Поправка:** Owner decision on one canonical status label; not resolved here.
- **Было:** Whitepaper DOI: pub-gms-gfs-whitepaper marked verified; companion OSF DOI 10.31219/osf.io/yq5wt → **В репозитории:** metadata verified_against_source: true (Crossref), but the README, gms-whitepaper-elements section 1 and QA_REVIEW:40 still say TO VERIFY on the journal page (verified false) (`S/metadata.yaml:35`) → **Поправка:** Repo: reconcile the flag. Memory: mark the DOI as Crossref-checked only, pending a journal-page check. The OSF companion DOI is not in this repo; memory-only.
- **Было:** Study map lists the analysis/ files as six; README structure and quick-nav list only four (MASTER, asrp-exchange, whitepaper-core, QA_REVIEW) → **В репозитории:** analysis/whitepaper-figures.md and analysis/ecosystem-relations.md exist but are not in README structure, study-documents table, or metadata sections; QA_REVIEW dated 2026-07-10 predates them (`S/archive/README_2026-11-19_pre-showcase.md:174`) → **Поправка:** Repo: index both files in README and metadata; refresh QA_REVIEW for the 2026-08-12 findings.
- **Было:** Whitepaper lifecycle: the corrected Figure 4 chain (dossier line 61) → **В репозитории:** gms-whitepaper-elements.md sections 4 still shows the old chains (a) and (b) above the correction note (`S/analysis/gms-whitepaper-elements.md:85`) → **Поправка:** Repo: strike or relabel the old chains; the corrected version is in whitepaper-figures.md section 1-2 and diagrams/mental-object-lifecycle.mmd.
- **Было:** GFS has a versioned live API (implied by GMS-has-no-API contrast) → **В репозитории:** claim in repo README; memory GFS Track 4 found no analysis route on the product domain (dossier line 84) (`S/archive/README_2026-11-19_pre-showcase.md:88`) → **Поправка:** Unresolved conflict; check GFS API before the repo states it.


## Расхождения с памятью

- `maps/clusters/rnd.md:111` — «Своей публикации/кода/API нет — координирующая роль» — **согласие** с `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:85-88`.
- `maps/clusters/rnd.md:125` — номер [[gms-patent]] не подтверждён — **согласие** с `sources/research-hub/studies/gms/metadata.yaml:24`.
- `maps/overview.md:84` ставит GMS статус «Development»; репозиторий даёт «Preliminary» (`sources/research-hub/studies/gms/metadata.yaml:9`) и «Active, 2023–2026» по странице продукта (`sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:115`). Три разных ярлыка.
- `maps/clusters/rnd.md:93` и `:127` — «расчёт в Kapusta.money поверх QRL»; репозиторий: «No source states that Kapusta.money itself runs on the QRL» (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198`).
- `maps/clusters/rnd.md:84-85` — «GMS = субстрат/маркетплейс … GFS = форкаст-слой поверх» — **согласие** с `sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:62-64`.
- `maps/publication-lineage.md:29` называет venue «J. of Investment, Banking and Finance (Opast)»; репозиторий пишет «Journal of Investment Banking & Finance» (`sources/research-hub/studies/gms/metadata.yaml:31`) и Crossref-вариант с запятой (`:35`) — различие написания, не сути.
- `materials/identifiers.md:54` трактует «№327274 от 18.11.2024» как priority-claim, эволюционировавший в KZ 2025/0592.1; репозиторий считает связь неустановленной: «never tied together» (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:143-146`).
- Дополнение к памяти: дословное название whitepaper и то, что статья описывает отдельную БД ASRP.exchange и шаги I–IX Figure 4 (`sources/research-hub/studies/gms/analysis/whitepaper-figures.md:65-83`) — в файлах памяти этого уровня детализации нет.
- Дополнение: партнёр Rebis для GMS (`sources/research-hub/studies/gms/analysis/ecosystem-relations.md:250-252`) — в `maps/clusters/rnd.md` не упомянут.
- claims-ledger C14 (ни дизайн GMS, ни Mental Object, ни QRL не реализованы) — репозиторий GMS кода не проверяет, но не противоречит: «no GMS code / API has been published» (`sources/research-hub/studies/gms/archive/README_2026-11-19_pre-showcase.md:87`).

## Открытые вопросы

- Есть ли у GMS собственная заявка Kazpatent и каков её номер.
- Тождественны ли «Banchenko-Market» из статьи 2023 г. и из whitepaper 2025 г., или это два этапа одной концепции.
- Заявляет ли сам whitepaper, что Kapusta работает на QRL (нужна первичная цитата).
- Кто и как определяет автора/правообладателя Mental Object (в статье нет процедуры арбитража — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:97-99`).
- Какие права входят в «full rights» и в «license» (не перечислены — `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:109-110`).
- Существуют ли реальные потоки данных Arcanum12th → GMS, или это только связи графа памяти.
- Какой статус GMS считать каноническим (Preliminary / Active / Planned / Development).

## Что не прочитано

- `SPEC.md`, `STYLE_GUIDE.md`, `intake/fable-brief.md` — служебные шаблоны и постановка задачи.
- `intake/gms-data-pack.md` — не читан напрямую (на русском; его содержание покрыто аналитическими файлами и QA-трассировкой).
- `analysis/whitepaper-figures.md` — прочитаны §0–§1.3 (строки 1–120); Figure 5, Figure 6 и следствия (строки 120–266) не прочитаны.
- `analysis/ecosystem-relations.md` — прочитаны §1, §4, §5, начало §6, §10; §2, §3, §7–§9 — только заголовки.
- `README.md` — прочитаны Overview и Patent Connection; остальное (навигация, контакты, дисклеймер) пропущено.
- `catalog/sources.md` — прочитаны первые 30 строк.
- Диаграммы `.mmd` и PNG в клоне отсутствуют.
