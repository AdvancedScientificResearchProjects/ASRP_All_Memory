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

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

## Суть

Репозиторий `ASRP_Drift_Study` описывает ASRP.drift (он же PlayOne) как «центральную нейроинтеграционную платформу экосистемы ASRP»: EEG-нейрофидбек + AI-аналитика для стресс-менеджмента, когнитивного улучшения и «мульти-человеческой нейросинхронизации». Это не экспериментальное исследование, а «плоский» синтез одного data-pack (сбор 2026-07-11) и продуктовой страницы: участников, протокола, данных и результатов в нём нет. Собственный корпус drift — ровно два документа: патентная заявка KZ 413554 и 184-страничный технический обзор BCI (без DOI), причём содержание обзора в репо не разобрано. Ценность платформы репо называет «реляционной»: drift «питает» пять подсистем и «заимствует» три метода у соседних исследований; большинство этих связей само же репо помечает как односторонние или тонкие.

## Статус и хронология

- Бейдж статуса: «Active · Preliminary» — `sources/research-hub/studies/asrp-drift/README.md:13`.
- Итоговый статус: «Active — preliminary synthesis…; BCI technical-review analysis is in progress; EEG hardware specs plus the KZ 413554 examination status remain pending owner verification» — `sources/research-hub/studies/asrp-drift/README.md:419`.
- Версия 1.0 (Flat study structure), Last Updated July 2026 — `sources/research-hub/studies/asrp-drift/README.md:415`, `:417`.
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
- НЕТ в репо: кода, API, демо, roadmap, схем прототипа, моделей EEG-железа, сырых EEG-данных, каких-либо измерений — `sources/research-hub/studies/asrp-drift/README.md:91`–`:95`.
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
- «All findings are preliminary and subject to validation» — `sources/research-hub/studies/asrp-drift/README.md:405`.
- Нет кода/API/roadmap/демо; модели EEG не опубликованы; статус экспертизы патента не задокументирован — `sources/research-hub/studies/asrp-drift/README.md:91`–`:95`.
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
- [[asrp-too-pnir-kazakhstan]] — держатель и лицензиар ИС (BIN ***REMOVED***) — `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:22`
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
