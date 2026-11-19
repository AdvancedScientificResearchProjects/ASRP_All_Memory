---
title: "Story — ASRP.drift (PlayOne): neuro-integration platform, concept + application"
title_ru: "История — ASRP.drift (PlayOne): платформа нейроинтеграции, концепция и заявка"
type: moc
lang: ru
source: "sources/research-hub/studies/asrp-drift/README.md"
related: ["[[asrp-drift]]", "[[drift-patent]]", "[[gfs]]", "[[inspira-x]]", "[[kapustin-markers-algorithm]]"]
status: draft
updated: 2026-11-19
---
# ASRP.drift: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/asrp-drift](../studies/asrp-drift.md). `S/` = `sources/research-hub/studies/asrp-drift/`. При расхождении прав реестр (`materials/`), выше — первичный документ.

## Зачем
drift (он же PlayOne) в README описан как «центральная нейроинтеграционная платформа»: EEG-нейрофидбек + ИИ-аналитика для стресса, когнитивного улучшения и групповой нейросинхронизации (`S/archive/README_2026-11-19_pre-showcase.md:57`). Ценность по самому репо — реляционная: узел, который питает подсистемы, заимствует методы и целится в партнёров (`S/archive/README_2026-11-19_pre-showcase.md:239`). Вопрос, на который работает репо: выдерживает ли каждая связь drift проверку по первичному тексту с обеих сторон (`S/analysis/ecosystem-relations.md:11`).

## Что доказано
- Репо (по собственному описанию) — плоский предварительный синтез: два первичных документа (заявка KZ 413554 и 184-страничный BCI-обзор) (`S/analysis/MASTER_asrp-drift.md:22`).
- Кода, API, roadmap, демо, данных и результатов нет — по собственному заявлению репо (`S/archive/README_2026-11-19_pre-showcase.md:92`).
- Граф связей, по самоотчёту репо: 19 элементов, 20 связей, 0 сирот (пересборка не проверялась); исходник диаграммы в репо (`S/graph/README.md:106`, `S/diagrams/integration-map.mmd:3`).
- Три слоя продукта — перекрёстные ссылки на методы соседей (Grivtsova, Banchenko-sync, Kapustin Markers), а не собственные корпуса (`S/archive/README_2026-11-19_pre-showcase.md:64`, `S/analysis/MASTER_asrp-drift.md:49`).
- Заявка не является патентом; статус экспертизы в репо «TO VERIFY» (`S/metadata.yaml:37`); реестр: `materials/identifiers.md` (2026/0347.1, вх. № 413554), [досье заявки](../patents/drift.md).

## Что заявлено, но не доказано
- «Питает» пять подсистем (Inspira-X, FBHFS, Biophotonic, GFS, ASRP.art) — репо само называет это односторонним утверждением (`S/analysis/ecosystem-relations.md:196`). Со стороны GFS drift в потоке данных не назван (`S/analysis/ecosystem-relations.md:187`).
- DAAT Crystal как «ИИ-слой» drift — механизм не описан ни с одной стороны (`S/analysis/ecosystem-relations.md:130`; claims-ledger C23).
- Многочеловеческая нейрокоординация — со страницы продукта, не из данных (`S/analysis/MASTER_asrp-drift.md:88`).
- Партнёры Phase-4 (Neurable, Paradromics) — контактов в репо нет (`S/analysis/MASTER_asrp-drift.md:133`).
- Правообладатель «ТОО ПНИР» (`S/archive/README_2026-11-19_pre-showcase.md:318`) — противоречит решению владельца: заявители — физлица (`log.md`, запись «решения владельца по патентам»).
- Заявка: формула п. 4 называет серверную подсистему прогнозирования (GFS), но это внешний файл заявки, не study-репо (`sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:5`).

## Откуда и куда
- Метод Grivtsova (ЭЭГ-альфа) → слой «сбор сигнала»: 🟡 README/MASTER (`S/analysis/MASTER_asrp-drift.md:49`); публикация — `materials/identifiers.md`, [[pub-grivtsova-stress]].
- Banchenko dream-sync + Kapustin Markers → слои drift: 🟡 заимствование заявлено только drift'ом (`S/analysis/ecosystem-relations.md:85`); [история сновидений](banchenko-dream-research.md).
- drift → заявка KZ 2026/0347.1: ✅ документы заявки в корпусе ([досье](../patents/drift.md)); срок ответа на запрос ведомства 2026-08-18, исход неизвестен; статус экспертизы не подтверждён (в репо `exam_status: TO VERIFY`).
- drift → GFS: 🟡 только п. 4 формулы и README drift; ❌ в GFS-репо потока данных, называющего drift, нет ([GFS](global-forecasting-system.md)).
- drift ← Inspira-X («респираторный модуль»): 🟡 оба репо согласны, но из одного авторского конвейера (`S/analysis/ecosystem-relations.md:45`); [Inspira-X](inspira-x.md).
- drift → продукт/курс/публикация: ❌ нет в репо; BCI-обзор «reviews drift» — ребро реестровое, PDF не читан (`S/analysis/bci-technical-review.md:65`).

## Как честно говорить снаружи
ASRP.drift — концепция платформы нейросинхронизации с поданной патентной заявкой; прототип, данные и результаты не опубликованы. Заявка в Казахстане не является выданным патентом, статус экспертизы не подтверждён (запрос ведомства, срок ответа 2026-08-18); заявители — физические лица. Связи с другими проектами экосистемы описаны на уровне архитектуры, а не работающего обмена данными.

## Слабые места и открытые вопросы
- Есть ли хоть какой-то прототип (железо/ПО) и какие EEG-устройства предполагаются.
- Метрики и валидация «нейросинхронизации» отсутствуют (досье § Открытые вопросы).
- Исход запроса Kazpatent после 2026-08-18; формулировки отраслей применения (военные, спасательные — только в документах заявки) — решение владельца о публичной формулировке.
- Память непоследовательна по дате подачи (2026-03-24 в `maps/entities/drift-patent.md` vs иное в досье) — не выбираю.

## Материалы
[studies/asrp-drift](../studies/asrp-drift.md) · [patents/drift](../patents/drift.md) · `S/analysis/ecosystem-relations.md` · `S/analysis/MASTER_asrp-drift.md` · [[drift-patent]] · `materials/harvest/deep/asrp-drift.json` (не канон)
