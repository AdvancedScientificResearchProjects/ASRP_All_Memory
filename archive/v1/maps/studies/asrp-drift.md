---
title: "Study dossier — ASRP.drift — Neurointegration Platform Study / ASRP.drift — исследование нейроинтеграционной платформы"
title_ru: "Досье исследования — ASRP.drift — Neurointegration Platform Study / ASRP.drift — исследование нейроинтеграционной платформы"
type: moc
lang: ru
source: "sources/research-hub/studies/asrp-drift/README.md"
related: ["[[asrp-drift]]", "[[drift-patent]]"]
status: draft
updated: 2026-11-19
---
# ASRP.drift — Neurointegration Platform Study / ASRP.drift — исследование нейроинтеграционной платформы

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/FIGURES.md)

> История и смысл: [asrp-drift](../stories/asrp-drift.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть

Репозиторий `ASRP_Drift_Study` описывает ASRP.drift (он же PlayOne) как «центральную нейроинтеграционную платформу экосистемы ASRP»: EEG-нейрофидбек + AI-аналитика для стресс-менеджмента, когнитивного улучшения и «мульти-человеческой нейросинхронизации». Это не экспериментальное исследование, а «плоский» синтез одного data-pack (сбор 2026-07-11) и продуктовой страницы: участников, протокола, данных и результатов в нём нет. Собственный корпус drift — ровно два документа: патентная заявка KZ 413554 и 184-страничный технический обзор BCI (без DOI), причём содержание обзора в репо не разобрано. Ценность платформы репо называет «реляционной»: drift «питает» пять подсистем и «заимствует» три метода у соседних исследований; большинство этих связей само же репо помечает как односторонние или тонкие.

## Статус и хронология

- Бейдж статуса: «Active · Preliminary» — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:13`.
- Итоговый статус: «Active — preliminary synthesis…; BCI technical-review analysis is in progress; EEG hardware specs plus the KZ 413554 examination status remain pending owner verification» — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:419`.
- Версия 1.0 (Flat study structure), Last Updated July 2026 — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:415`, `:417`.
- Data-pack собран 2026-07-11 — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:1`.
- Структура: `structure: flat`, треков нет (`tracks: []`) — `sources/research-hub/studies/asrp-drift/metadata.yaml:14`, `:74`.
- Стадия продукта: «Статус/API/roadmap/код/демо: НЕ опубликованы» — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:18`. Слов «prototype»/«Development» в репо нет.
- Патент: заявка KZ 413554; статус экспертизы «TO VERIFY»; кабинет Kazpatent присвоил той же заявке новый рабочий номер (перенумерация, подтверждена владельцем), экспертиза продолжается — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:18`, `:27`–`:30`, `:41`.
- BCI-обзор: Report №1, дата 2025-10, 184 стр., 8.9 MB, DOI нет («journal article in preparation»), RG 396126506 — `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:23`–`:26`.
- Пре-регистраций нет. Видимость: в метаданных «public», фактически репо private (самопомеченный гэп) — `sources/research-hub/studies/asrp-drift/metadata.yaml:21`.
- Команда: Denis Banchenko (CEO; Program Director), Mykhailo Kapustin (CTO; Kapustin Markers Algorithm), Valeria Ovseannicova (Chief Biomedical Engineer), Ivan Savelyev (Science Director & Editor-in-Chief of ASRP.science) — `sources/research-hub/studies/asrp-drift/metadata.yaml:100`–`:122`.

## Дизайн и протокол

Экспериментального дизайна нет: групп, n, ослепления, конечных точек репо не содержит. Есть только описание архитектуры продукта со страницы `asrp.tech/en/projects/asrp.drift`:

- Слой 1 «Signal Acquisition»: EEG-мониторинг + анализ альфа-ритма по немедикаментозному методу коррекции стресса Grivtsova (DOI 10.58372/2835-6276.1206) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:49`.
- Слой 2 «Dream Synchronization»: Banchenko's Mnemonic Dream Synchronization Method + AI-модель Arcanum12th (DOI 10.33140/iimj.02.01.06) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:50`.
- Слой 3 «AI Prediction»: Kapustin Markers Algorithm / Arcanum12th, «shared analytical layer» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:51`.
- Заявленные возможности: немедикаментозное снижение стресса в реальном времени; мульти-человеческая нейрокоординация; распознавание паттернов снов + корреляция событий; «BCI-integration preparation» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:87`–`:90`.
- Оборудование: «EEG (specific models not published — TO VERIFY)» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:98`.
- Ни один из трёх слоёв не является собственным корпусом исследования: «None of them is an independent corpus of this study» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:37`.

## Данные и артефакты

- В репо: README, SPEC, STYLE_GUIDE, metadata.yaml, 4 файла `analysis/`, `catalog/sources.md`, `graph/README.md`, intake (data-pack + бриф).
- Граф знаний: `graph/asrp-drift-study_kumu.json`, `build_blueprint.py`, `fragments/asrp-drift.py` (в текстовом клоне .py/.json отсутствуют; описаны в `sources/research-hub/studies/asrp-drift/graph/README.md:46`–`:58`).
- Диаграмма `integration-map.png` «not yet rendered» — `sources/research-hub/studies/asrp-drift/diagrams/rendered/README.md:3`.
- PDF BCI-обзора в репо не скопирован, лежит в `asrp.research-hub: reports/bci-systems-and-neural-interfaces-review/` — `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:35`–`:39`.
- Текст формулы патента в репо отсутствует: «Claim text and scope are not included» — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:55`.
- НЕТ в репо: кода, API, демо, roadmap, схем прототипа, моделей EEG-железа, сырых EEG-данных, каких-либо измерений — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:91`–`:95`.
- Контрольные суммы PDF — «TODO: worker» — `sources/research-hub/studies/asrp-drift/catalog/sources.md:38`.

## Результаты — как заявлено в репозитории

Измеренных результатов в репозитории нет. Всё ниже — заявления продуктовой страницы/data-pack и собственные проверки репо.

- «The core neurointegration platform of the ASRP ecosystem» — интерпретация (самоописание продукта) — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:11`.
- drift «питает 5 подсистем»: Inspira-X, Fractal HFS (FBHFS), Biophotonic, GFS, ASRP.art — интерпретация (заявлено только со стороны drift) — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:15`.
- Собственный корпус = 2 документа (патент + обзор) — измерено (инвентаризация репо) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:144`.
- BCI-обзор: 184 стр., 8.9 MB, 3 автора (Banchenko · Ovseannicova · Savelyev) — измерено (библиографическая запись) — `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:26`, `:27`.
- Содержательное резюме обзора — «in progress», намеренно не написано — план — `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:65`.
- Проверка «feeds GFS»: grep по всему корпусу GFS даёт ровно одно упоминание drift — строку патентной таблицы — измерено (текстовая проверка репо) — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:185`.
- Проверка трёхстороннего «shared» слоя Kapustin Markers: подтверждается только двусторонняя связь GFS ↔ Banchenko-Dream — измерено (текстовая проверка) — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:75`–`:79`.
- «BCI-integration preparation»; Phase-4 партнёр-таргеты Neurable и Paradromics — план — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:133`–`:135`.
- «journal article in preparation» по BCI-обзору — план — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:30`.

## Ограничения и оговорки

**Заявленные самим репо:**
- «All findings are preliminary and subject to validation» — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:405`.
- Нет кода/API/roadmap/демо; модели EEG не опубликованы; статус экспертизы патента не задокументирован — `sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:91`–`:95`.
- Связь с Inspira-X — не «independent bidirectional confirmation», а «cross-consistency within one authoring process» (оба репо собраны одним пайплайном из одних продуктовых страниц) — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:44`–`:48`.
- Связь с DAAT Crystal — «thematic/promotional, genuine but shallow»; «zero elaboration of the mechanism» — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:129`, `:133`.
- «feeds GFS» — «promotional/asserted only, one direction» — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:194`.
- Трёхсторонний shared-слой Kapustin Markers — «one-sided/uncorroborated»; три репо используют три разных node-id — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:85`, `:88`–`:93`.
- Цитата «IIMJ 2024» на продуктовой странице drift — это статья о синхронизации снов, принадлежащая другому исследованию — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:70`–`:74`.
- «PlayOne» — только альтернативное имя; игрового/prediction-market фрейминга в корпусе нет — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:223`–`:228`.
- Номер патента: публичный сайт показывает KZ 413554, кабинет — другой рабочий номер; репо его не называет — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:27`.

**Внутренние несостыковки:**
- Обзор BCI записан как «reviews → ASRP.drift» (`sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:51`), но репо признаёт, что PDF не прочитан (`:65`) — связь «обзор описывает drift» содержанием не подтверждена.
- `ecosystem-relations.md` ссылается на строки MASTER-файла (`:100`, `:103,107`, `:110`), которые в текущем MASTER не соответствуют указанному содержанию (связь с Inspira-X — на `:117`, DAAT — на `:131`) — ссылки устарели — `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:33`, `:76`, `:126`.
- `metadata.yaml` требует exam_status «TO VERIFY», а карточка патента уже сообщает «examination is ongoing» и перенумерацию — `sources/research-hub/studies/asrp-drift/metadata.yaml:37` против `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:30`.
- `visibility: "public"` при фактически приватном репо — `sources/research-hub/studies/asrp-drift/metadata.yaml:21`.
- Патент в репо называют «патентом», хотя это заявка с неустановленным статусом — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:146`–`:148`.
- В data-pack обзор описан как «флагманский документ drift», но его авторы — три человека, а Kapustin (автор алгоритма слоя 3) в авторах не значится — `sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:27`, `:32`.

## Связи с экосистемой ASRP

- [[drift-patent]] — ИС-якорь платформы: заявка KZ 413554 «ASRP.drift Neurointegration (… Deep Resonant Sync)» — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:18`
- [[asrp-too-pnir-kazakhstan]] — в репо «держатель и лицензиар ИС» (BIN ***REMOVED***) (источник пишет так; реестр: заявители — физлица, ТОО — адрес/плательщик пошлин; решение владельца 2026-11-19) — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:22`
- [[kazpatent]] — кабинет присвоил заявке новый рабочий номер — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:28`
- [[pub-bci-neural-review]] — «reviews → ASRP.drift»; флагманский собственный документ, содержание не разобрано — `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:51`
- [[daat-crystal]] — «AI interpretation layer → ASRP.drift» (однострочное ребро без описания механизма) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:131`
- [[inspira-x]] — «module of» ASRP.drift (респираторный модуль) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:117`
- [[fbhfs-patent]] — Fractal HFS: «subsystem fed by drift» (URL репо — TODO) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:122`
- [[biophotonic-patent]] — Biophotonic: «subsystem fed by drift» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:123`
- [[gfs]] — «subsystem fed by drift; shares the Kapustin Markers layer» — не подтверждено со стороны GFS — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:124`, `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:185`
- [[asrp-art]] — «subsystem fed by drift» — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:125`
- [[pub-grivtsova-stress]] — источник метода слоя Signal Acquisition (DOI 10.58372/2835-6276.1206) — `sources/research-hub/studies/asrp-drift/catalog/sources.md:62`
- [[irina-grivtsova]] — автор заимствованного метода коррекции стресса по альфа-ритму (в репо — только фамилия метода) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:49`
- [[pub-dream-synchronisation]] — источник слоя Dream Synchronization (DOI 10.33140/iimj.02.01.06) — `sources/research-hub/studies/asrp-drift/catalog/sources.md:63`
- [[arcanum12th-bot]] — AI-модель Arcanum12th в слоях 2–3 (соответствие сущности — предположение) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:50`
- [[neurable]] — Phase-4 партнёр-таргет (consumer-grade нейроинтерфейс) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:133`
- [[paradromics]] — Phase-4 партнёр-таргет (high-bandwidth BCI-имплант) — `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:135`
- [[denis-banchenko]] — CEO, директор программы, соавтор BCI-обзора — `sources/research-hub/studies/asrp-drift/metadata.yaml:102`
- [[mykhailo-kapustin]] — CTO; автор Kapustin Markers Algorithm — `sources/research-hub/studies/asrp-drift/metadata.yaml:108`
- [[valeria-ovseannicova]] — Chief Biomedical Engineer, соавтор BCI-обзора — `sources/research-hub/studies/asrp-drift/metadata.yaml:114`
- [[ivan-savelev]] — Science Director & Editor-in-Chief of ASRP.science, соавтор BCI-обзора — `sources/research-hub/studies/asrp-drift/metadata.yaml:120`
- [[asrp-science]] — собственный Crossref-издатель ASRP (префикс 10.66082); у BCI-обзора DOI нет — `sources/research-hub/studies/asrp-drift/catalog/sources.md:69`

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`b18e8284`. Префикс `S/` = `sources/research-hub/studies/asrp-drift/`. Входные данные: `materials/harvest/deep/asrp-drift.json` (не канон).

ASRP.drift is presented as a central platform combining EEG neurofeedback with AI analytics for stress management and group neuro-synchronization. This repository is a preliminary, flat synthesis: it contains no published data, code, API or measured results. Its two own documents are a patent application and a 184-page technical review that has not yet been summarized; patent status, hardware and several ecosystem relations remain unverified.

### Доказано (есть в репозитории)

- Structure decision recorded: flat single study, no tracks (SPEC section 1) (`S/metadata.yaml:14`)
- Own corpus is two primary documents: patent KZ 413554 and a 184-page BCI technical review (`S/analysis/MASTER_asrp-drift.md:22`)
- Purpose: drift's value is relational; a hub of relations feeding subsystems, borrowing methods, targeting partners (`S/archive/README_2026-11-19_pre-showcase.md:239`)
- Question the study works on: how each drift relation holds up when checked against the primary text on both sides (`S/analysis/ecosystem-relations.md:11`)
- Three product layers are cross-references to sibling methods, not independent corpora of this study (`S/archive/README_2026-11-19_pre-showcase.md:64`)
- DEPENDS ON: Signal Acquisition layer = Grivtsova alpha-rhythm method (primary material elsewhere) (`S/analysis/MASTER_asrp-drift.md:49`)
- DEPENDS ON: Dream Synchronization layer = Banchenko method + Arcanum12th (sibling study) (`S/analysis/MASTER_asrp-drift.md:50`)
- DEPENDS ON: AI Prediction layer = Kapustin Markers Algorithm (shared analytical layer) (`S/analysis/MASTER_asrp-drift.md:51`)
- FEEDS: the KZ 413554 patent is the IP anchor of the platform (`S/analysis/patent-kz-413554.md:66`)
- No drift code, API, roadmap or demo is published (repo's own statement) (`S/archive/README_2026-11-19_pre-showcase.md:92`)
- Patent examination status is not documented in intake; metadata marks it TO VERIFY (`S/metadata.yaml:37`)
- BCI review content is not summarized; the 184-page PDF has not been read in this repo (`S/analysis/bci-technical-review.md:67`)
- Graph invariant: every element needs at least one connection (measured in JSON: 19 elements, 20 connections, 0 orphans) (`S/graph/README.md:106`)
- Diagram source is a Mermaid file with a documented render command; PNG is committed (`S/diagrams/integration-map.mmd:3`)

### Заявлено, но не доказано

- Drift feeds five subsystems (Inspira-X, FBHFS, Biophotonic, GFS, ASRP.art); repo itself calls this one-directional, asserted (`S/analysis/ecosystem-relations.md:196`)
- GFS side: no narrative, data-flow or input statement naming drift (repo grep result, not re-run; GFS corpus not in repo) (`S/analysis/ecosystem-relations.md:187`)
- Inspira-X is a respiratory module of drift; both repos agree, but from one authoring pipeline (not independent) (`S/analysis/ecosystem-relations.md:45`)
- Kapustin Markers shared layer with GFS and dream research: three-way claim by drift only, one-sided (`S/analysis/ecosystem-relations.md:85`)
- DAAT Crystal is the AI interpretation layer of drift; no mechanism described on either side (`S/analysis/ecosystem-relations.md:130`)
- Patent holder is ASRP ТОО ПНИР (BIN ***REMOVED***) and IP is licensed through it (conflicts with owner ruling that applicants are individuals) (`S/archive/README_2026-11-19_pre-showcase.md:318`)
- Patent examination is ongoing (card) while metadata says exam status TO VERIFY (`S/analysis/patent-kz-413554.md:30`)
- BCI review 'reviews' drift (registry edge; review content has not been read) (`S/analysis/bci-technical-review.md:51`)
- Phase-4 partner targets: Neurable and Paradromics (no contact evidence in repo) (`S/analysis/MASTER_asrp-drift.md:133`)
- Product capability: multi-human neuro-coordination (from product page, not evidenced here) (`S/analysis/MASTER_asrp-drift.md:88`)
- GFS publishes an API, used as contrast to drift (owner ruling: GFS forecast API currently down) (`S/analysis/MASTER_asrp-drift.md:101`)
- BCI review: 184 pages, 8.9 MB (file size 8,943,327 B matches 8.9 MB; page count not checked, PDF not opened) (`S/analysis/bci-technical-review.md:26`)

### Статус сейчас

- Repo status: Active, preliminary synthesis (final status line) (`S/archive/README_2026-11-19_pre-showcase.md:419`)
- BCI review content summary: in progress (PDF not read) (`S/analysis/bci-technical-review.md:5`)
- Patent stage per memory cabinet record (not in repo): formal examination as of 2026-07-14 (`memory:maps/entities/drift-patent.md:15`) *(источник — PDF/не сверено текстовым поиском)*
- Memory-only procedural risk: Kazpatent query, response due 2026-08-18 or application deemed withdrawn; outcome not visible in documents (legal decision owner-deferred) (`memory:maps/entities/drift-patent.md:15`) *(источник — PDF/не сверено текстовым поиском)*

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[gfs]] — на уровне заявки (не в study-репо): пункт 4 формулы изобретения (FormulaSynchroV1.docx, внешний файл `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:5`) называет серверную подсистему прогнозирования (GFS); study-репо drift потока данных в GFS не описывает (`S/archive/README_2026-11-19_pre-showcase.md:302`, см. ниже)
- [[global-forecasting-system]] — описывает: claimed feed; GFS side silent (`S/archive/README_2026-11-19_pre-showcase.md:302`: «Subsystem fed by drift (shares Kapustin Markers)»)
- [[axionetic-art]] — описывает: ASRP.art study; claimed feed (`S/analysis/MASTER_asrp-drift.md:125`: «ASRP.art — subsystem fed by drift»)
- [[fbhfs]] — описывает: repo URL TODO; memory has patent page fbhfs-patent (`S/archive/README_2026-11-19_pre-showcase.md:300`: «Fractal HFS (FBHFS) / Фрактальная HFS»)
- [[biophotonic]] — описывает: repo URL TODO; memory has patent page only (`S/analysis/MASTER_asrp-drift.md:123`: «Biophotonic — subsystem fed by drift»)
- [[banchenko-dream-research]] — зависит от: borrowed layer; not re-analyzed here (`S/analysis/MASTER_asrp-drift.md:50`: «Banchenko's Mnemonic Dream Synchronization Method + Arcanum12th AI model»)
- [[kapustin-markers-algorithm]] — зависит от: shared layer; three-way claim one-sided (`S/analysis/MASTER_asrp-drift.md:51`: «Kapustin Markers Algorithm / Arcanum12th — shared analytical layer»)
- [[gms]] — упоминает: flat-form precedent (`S/archive/README_2026-11-19_pre-showcase.md:82`: «`Global_Mental_System_Study`), organized as `analysis/` sections rather than tracks.»)
- [[uap-reverse-engineering]] — упоминает: style and graph precedent (`S/STYLE_GUIDE.md:4`: «Derived from the reference hub `UAP_Reverse_Engineering_Study`»)
- [[axionetic-patent]] — упоминает: ecosystem portfolio row; PCT question deferred (`S/archive/README_2026-11-19_pre-showcase.md:339`: «ASRP.art / ПНИР.искусство** | KZ 2025/0592.1 + PCT»)
- [[gfs-patent]] — упоминает: ecosystem portfolio row (`S/archive/README_2026-11-19_pre-showcase.md:341`: «GFS / ГСП** | KZ 2025/1096.1»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** держатель и лицензиар ИС (BIN ***REMOVED***) [memory:maps/studies/asrp-drift.md:91] → **В репозитории:** IP is licensed through ASRP ТОО ПНИР (`S/archive/README_2026-11-19_pre-showcase.md:318`) → **Поправка:** Owner ruling (memory log.md:26): applicants stay individuals, no assignment to the TOO yet. Re-label the dossier link; repo README, metadata and diagram 'holds & licenses IP' arrow need owner-approved wording.
- **Было:** includes forecasting subsystem* → [[gfs]] [memory:maps/entities/drift-patent.md:40] → **В репозитории:** no data-flow claim, nothing describing drift as an input (`S/analysis/ecosystem-relations.md:187`) → **Поправка:** Claim para 4 of external FormulaSynchroV1.docx names 'серверную подсистему прогнозирования (GFS)'. Repo patent card holds no claim text. Add claim-level GFS link to ecosystem-relations section 5; GFS-side silence still stands.
- **Было:** names field of use* → military-operational and rescue structures [memory:maps/entities/drift-patent.md:44] → **В репозитории:** EEG neurofeedback combined with AI analytics for stress management, cognitive (`S/archive/README_2026-11-19_pre-showcase.md:57`) → **Поправка:** Description para 8 of external OpisanieSynchroV1.docx lists sports, military-operational and rescue fields. Repo public framing omits them. Owner decision on public wording; do not present as validated.
- **Было:** кабинетный номер 2026/0347.1 [memory:maps/studies/asrp-drift.md:116] → **В репозитории:** examination is ongoing. Reconcile the current number and status with the owner (`S/analysis/patent-kz-413554.md:30`) → **Поправка:** Owner-confirmed renumbering (memory). Once owner confirms, card gives KZ 2026/0347.1 as working number. Memory is inconsistent on filing date: drift-patent.md says подана 2026-03-24, dossier says подача 12.11.2025.
- **Было:** срок ответа 2026-08-18 [memory:maps/entities/drift-patent.md:15] → **В репозитории:** Claim text and scope are (`S/analysis/patent-kz-413554.md:55`) → **Поправка:** Repo has no Kazakh-attorney request or deadline. Owner has deferred the legal decision: report as fact only, unresolved. Per memory the deadline has passed (today 2026-11-19).
- **Было:** GFS forecast API currently down [brief:BRIEF-deepread.md:11] → **В репозитории:** unlike GFS) / **Статус / API / roadmap / код / демо: не опубликованы** (`S/analysis/MASTER_asrp-drift.md:101`) → **Поправка:** Write 'GFS publishes an API, currently down' rather than implying a working API. Owner ruling respected: no resolution.
- **Было:** is presented as nutrition module of [memory:maps/entities/asrp-drift.md:44] → **В репозитории:** (FBHFS), Biophotonic, GFS (Global Forecasting System), and ASRP.art (`S/archive/README_2026-11-19_pre-showcase.md:63`) → **Поправка:** Repo lists five fed subsystems; Body Food appears nowhere in the repo, and Biophotonic is 'subsystem fed by drift', not 'module'. Keep the Body Food edge unverified, not a drift subsystem (owner decision deferred).
- **Было:** стадия drift «Development» [memory:maps/studies/asrp-drift.md:114] → **В репозитории:** Status / API / roadmap / code / demo: not published (`S/archive/README_2026-11-19_pre-showcase.md:187`) → **Поправка:** Study repo never says 'Development'. Keep stage as 'not published / not documented in study repo'.
- **Было:** в текстовом клоне .py/.json отсутствуют [memory:maps/studies/asrp-drift.md:46] → **В репозитории:** is the single source of truth: (`S/graph/README.md:71`) → **Поправка:** Graph is in the repo: build_blueprint.py, fragments/asrp-drift.py, asrp-drift-study_kumu.json (19 elements, 20 connections). Refresh dossier data section and 'what was not read' list.
- **Было:** not yet rendered [memory:maps/studies/asrp-drift.md:47] → **В репозитории:** PNG exports / экспорт PNG (TODO: render) (`S/archive/README_2026-11-19_pre-showcase.md:224`) → **Поправка:** PNG is committed (diagrams/rendered/integration-map.png, 69,560 B, 784x444). diagrams/rendered/README.md and README:224 are stale; both still say not rendered. Update dossier and repo.
- **Было:** нейромодуль в ASRP.drift [memory:maps/studies/asrp-drift.md:119] → **В репозитории:** Inspira-X — `[[inspira-x]] --module of--> ASRP.drift` (respiratory module (`S/analysis/MASTER_asrp-drift.md:117`) → **Поправка:** Repo says respiratory module of drift. Owner to confirm canonical label before memory uses 'нейромодуль'.


## Расхождения с памятью

- Память: `maps/overview.md:85` — стадия drift «Development». Репо: «Статус/API/roadmap/код/демо: НЕ опубликованы» (`sources/research-hub/studies/asrp-drift/intake/asrp-drift-data-pack.md:18`); слова «Development» в репо нет — стадия из study-репо не подтверждается.
- Память: `maps/publication-lineage.md:30` — BCI-обзор обосновывает [[asrp-drift]] «по реестру хаба; в тексте PDF drift не упомянут», «каталог ЭЭГ-устройств и рынок BCI». Репо: «[[pub-bci-neural-review]] --reviews--> [[asrp-drift]]» (`sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:51`) и одновременно признание, что PDF не прочитан (`:65`). Память здесь точнее репо; ребро «reviews» следует считать реестровым, не содержательным.
- Память: `materials/identifiers.md:55` и `maps/clusters/rnd.md:41` — кабинетный номер 2026/0347.1, стадия «Формальная экспертиза», подача 12.11.2025. Репо: новый номер не называет, статус «TO VERIFY» (`sources/research-hub/studies/asrp-drift/metadata.yaml:37`). Память дополняет репо; противоречия нет.
- Память: `maps/overview.md:85` — «нейроинтеграция для синхронизации команд», «ИИ-слой стека DAAT». Репо: то же ребро DAAT, но с оценкой «zero elaboration of the mechanism» (`sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:129`) — в памяти оговорки нет.
- Память: `maps/overview.md:38` относит drift к кластеру «Технологии сознания». Репо добавляет то, чего в памяти нет: три слоя (Grivtsova / dream-sync / Kapustin Markers) и претензию «питает 5 подсистем» с пометкой об односторонности (`sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:270`–`:283`).
- Память: `maps/clusters/rnd.md:136` — Inspira-X как «нейромодуль в ASRP.drift». Репо: «respiratory module» (`sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:117`).

## Открытые вопросы

- Существует ли вообще прототип drift (железо, прошивка, ПО) или только концепция + заявка? Репо говорит лишь «не опубликованы».
- Какие EEG-устройства используются; есть ли записи сессий, сколько участников?
- Что заявлено в формуле KZ 413554 и каков её текущий номер/статус в Kazpatent?
- Упоминает ли 184-страничный обзор ASRP.drift и содержит ли он собственные эксперименты?
- Что конкретно означает «AI interpretation layer» DAAT Crystal и что передаётся между drift, Inspira-X, GFS, ASRP.art, FBHFS, Biophotonic?
- Что такое «Phase-4» (какие фазы 1–3, сроки) и были ли контакты с Neurable/Paradromics?
- Откуда имя «PlayOne» и используется ли оно где-то кроме заголовка?
- Как измеряется «мульти-человеческая нейросинхронизация» — метрики и валидация отсутствуют.

## Что не прочитано

- `SPEC.md` (325 строк) и `STYLE_GUIDE.md` (158) — шаблон/план сборки; SPEC просмотрен grep-ом.
- `README.md` — прочитаны обзор (строки 55–125), связи (270–300), дисклеймер/статус (400–420); остальное — grep по ключевым словам (дублирует MASTER).
- `intake/fable-brief.md` — бриф архитектору, не читался.
- `graph/*.py`, `graph/*.json`, `diagrams/*.mmd` — отсутствуют в текстовом клоне.
- PDF BCI-обзора (184 стр.) и патентное репо Kazpatent — вне клона; не читались.
