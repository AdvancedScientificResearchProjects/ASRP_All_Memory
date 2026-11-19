---
title: "Study dossier — GLOBAL FORECASTING SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ СИСТЕМЫ ПРОГНОЗИРОВАНИЯ"
title_ru: "Досье исследования — GLOBAL FORECASTING SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ СИСТЕМЫ ПРОГНОЗИРОВАНИЯ"
type: moc
lang: ru
source: "sources/research-hub/studies/global-forecasting-system/README.md"
related: ["[[gfs]]", "[[gfs-patent]]", "[[kapusta-money]]"]
status: draft
updated: 2026-11-19
---
# GLOBAL FORECASTING SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ СИСТЕМЫ ПРОГНОЗИРОВАНИЯ

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study/blob/main/guide/FIGURES.md)

> История и смысл: [global-forecasting-system](../stories/global-forecasting-system.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

Все пути даны в смонтированной форме `sources/research-hub/studies/<slug>/<file>:<line>`; сокращение `:N` после пути означает другую строку того же файла.

## Суть

Репозиторий — многотрековый хаб, документирующий Global Forecasting System (GFS): систему ASRP, которая, по описанию, анализирует сны и биосенсорные данные для прогноза социальных, геополитических и экономических событий (B2G/B2B) и позиционируется как конкурент BlackRock Aladdin (`sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:62`). Это не эксперимент с участниками, а исследование «системы как объекта»: публикации и патент (Трек 1), продукт и хакатон-билд (Трек 2), нарративный пайплайн данных (Трек 3) и сплошная сверка «нарратив vs код vs прод» по всей организации (Трек 4, 2026-08-11). Треки 1–3 написаны по вторичному data-pack и графу памяти; только Трек 4 читает код и живые серверы, и он сужает или опровергает ряд утверждений первых трёх треков. Итог Трека 4 в одной фразе репозитория: «GFS is real, substantial, and currently unreachable» (`sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:26`).

## Статус и хронология

- Статус репозитория: Active, visibility private — `sources/research-hub/studies/global-forecasting-system/metadata.yaml:20-21`.
- 2018-08-27 — US Copyright TXu002114560 «Global Foresight System (GFS)», клеймант — Банченко лично — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:47-50`. Трек 4 добавляет вторую регистрацию VAu 001-625-508 той же даты — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:80`.
- 2023-06-16 — статья Капустина на tproger.ru (Pinecone / Elasticsearch / OpenAI) как прекурсор подсистемы похожих снов — `sources/research-hub/studies/global-forecasting-system/analysis/ecosystem-relations.md:11`.
- 2024-07 — Paper 2 (методология прогноза), received 2024-06-21 / accepted 2024-06-30 / published 2024-07-04 — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:7`.
- 2024-11-27 — первая заявка KZ 329742 (2024/1018.1); отозвана 2025-04-01 (пропущен срок ответа на формальную экспертизу) — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:33`.
- 2025-01-23 — Paper 1 (whitepaper GMS/GFS), submitted 2024-12-11 / accepted 2025-01-13 — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jibf-whitepaper.md:10`.
- 2025-09-07…11 — билд на Theta EuroCon Berlin; 2025-09-12 — v0.1.0 MVP — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:3`, `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/version-history.md:9`.
- 2025-10-14 — v1.0.0 «Production»; v2.0.0 — план Q4 2025 – Q3 2026 — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/version-history.md:25`, `:41`.
- 2025-11-08 — переподача как KZ 412106 (2025/1096.1) с приоритетом от отозванной заявки; статус «pending, not granted», кабинет Kazpatent 2026-07-14: «Экспертиза по существу» — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:33`.
- 2026-07-10 — дата сбора data-pack и аудита Треков 1–3 — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/QA_REVIEW.md:57`.
- 2026-08-06 — созданы приватные репозитории `gfs-*`; в тот же день публичный путь `/gfs-api` выключен в `410 Gone` как security-fix — `sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:68`, `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:264-267`.
- 2026-08-11 — дата живой проверки Трека 4 — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:16`.
- 2026-11-17 — в репозиторий добавлена запись питча с хакатона — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:43`.
- Команда исследования: Банченко (директор программы), Савельев, Капустин (CTO), Змиенко, Громыко — `sources/research-hub/studies/global-forecasting-system/metadata.yaml:128-153`. Продуктовая команда шире (Овсянникова, Биловоденко, Сепехри, Гривцова, Крылюк) — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/team-roles.md:13-22`.
- Пре-регистрационных ID у исследования нет (в тексте не найдено).

## Дизайн и протокол

- Формат: track-hub из четырёх треков — `sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:96-101`.
- Трек 4 — «адверсариальная трёхслойная реконсиляция»: 220 репозиториев, 12 коллизий имён, 11 вызывающих, 8 развилок владельцу, 10 кластеров + 4 адверсариальных прохода; все четыре прохода вернули «partially refuted» или «narrowed» — `sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:166`, `:180-184`.
- Методология прогноза по Paper 2 (Stage 1–4): Dream Diary → внешний поток (новости + котировки) → Event Diary → Kapustin Markers Algorithm (сопоставление сущностей сна с событиями, similarity index) — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:14-17`.
- Архитектура по нарративу (страница продукта): 5 проходов Event Extraction → Sphere Classification → NAICS Mapping → News Analysis → Prediction Verification, плюс FAISS-поиск похожих снов и окна GDELT — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/MASTER_product.md:23-31`.
- Архитектура по коду (Трек 4): `gfs-model` (Python/FastAPI) — движок; `gfs-api` (NestJS BFF) — пользователи, ключи, планы; `gfs-website` (Nuxt 3); `gfs-mcp`; `gfs-infrastructure` — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:22-26`.
- Ядро механизма по коду: извлечение событий (PropBank, по умолчанию до 10) → сфера → таксономии NAICS / CAMEO-ACLED / ICD-11 → верификация по новостям (GDELT, NewsAPI, SearXNG и др.) — `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:59-66`.
- Вход: только свободный текст сна + дата + язык; пути ввода EEG/GSR/ANS/генетики в коде нет — `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:78-81`.
- По умолчанию исполняются 3 стадии (неэкономический сон) или 4 стадии с двумя вложенными (экономический); причинный анализ, ставки и поиск похожих снов выключены — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/pass-count.md:39-43`.
- Участников/групп/ослепления нет: это не клиническое исследование. Единственная выборка — в пересказе Paper 2 (см. «Результаты»).

## Данные и артефакты

- В репозитории (текст): аналитические файлы четырёх треков, каталоги идентификаторов и источников, intake data-pack (`sources/research-hub/studies/global-forecasting-system/intake/gfs-data-pack.md`), сырые протоколы Трека 4 (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/raw/*.md`), файлы дизайна (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/design/`).
- Заявлены, но в разреженном клоне отсутствуют: Mermaid-диаграммы `diagrams/*.mmd`, граф `graph/global-forecasting-system-study_kumu.json` (`sources/research-hub/studies/global-forecasting-system/metadata.yaml:159`), видео питча `product-and-build/media/gfs-hackathon-pitch-theta-eurocon.mp4` (`sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:43`).
- PDF статей в репозитории нет: вместо `raw/` — указатели на страницы журналов — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:3`.
- Сырые дампы habr/medium/страницы продукта помечены TODO — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:11`.
- Кода GFS в репозитории нет; код лежит в приватных `gfs-*` (`sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:68`).
- Питч-дек (Techstars / Founder Catalyst 2026) в репозитории отсутствует; он лишь упомянут как несверенный черновик памяти — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:112`.
- По проду: Postgres с 809 МБ живых данных — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:25`; прогнозы на asrp.tech — статический закоммиченный JSON без вызова GFS — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:29`.

## Результаты — как заявлено в репозитории

- Paper 2: проанализировано 158 снов (86 настоящее, 34 недавнее прошлое, 16 ближайшее будущее) — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:36` — **измерено (в статье), не реплицировано**.
- Paper 2: интервалы «сон → событие» группируются около 1, 3, 7, 21, 35 дней; «Beacons of Time» ~30 / 70–80 / 100 лет — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:34-35` — **интерпретация** (в графе `confidence=medium`, `:48`).
- Четыре гипотезы механизма (Gaia, антенна H-поля, симуляция, 11+1D) — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/theoretical-hypotheses.md:47` — **интерпретация** («speculative mechanism proposals»).
- Латентности API: Full 15–25 с, Quick 3–5 с, Verification 50–65 с, Similar 0.5–2 с — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/MASTER_product.md:42-45` — **заявлено страницей продукта**; Трек 4 называет «all 7 passes in 15–25 s» ложным для конфигурации по умолчанию — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/pass-count.md:46`.
- `gfs-model`: 407 коммитов, 14 роутеров, 217 тестовых файлов (в CI не запускаются), нулевая входящая авторизация — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:22` — **измерено (код, 2026-08-11)**.
- Живой BFF сам сообщает 24 пути / 33 операции, среди них нет analyze/forecast/predict — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:73-74` — **измерено (curl, 2026-08-11)**.
- `/gfs-api` → 410 Gone; `/api/public/forecast-requests` и `/api/analyze` → 404; тарифы Free $0 / Pro $29 / Enterprise $299 → 200 — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:48-52` — **измерено**.
- Модули `forecast-requests` и `published-forecasts` описаны спеками, кода нет — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:23` — **измерено**.
- `gfs-mcp`: ровно 71 инструмент (17 публичных + 54 админских) — единственная «головная цифра», совпавшая точно — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:26` — **измерено**.
- Kapusta в коде — целочисленная колонка `users.balance` (миграция 2021-06-23), связи с точностью прогноза нет — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53` — **измерено**.
- Подсистема ставок Polymarket в `gfs-model` реальна (подпись приватным ключом, таблица `dream_bets`), до 2026-08-06 была доступна в проде без авторизации — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:107-114` — **измерено**.
- Хакатон: прототип собран за 5 дней, совпадает с v0.1.0; на AstanaHub / Digital Bridge 2025 отбор не пройден — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:3`, `:32` — **заявлено (data-pack)**.
- Devpost-страница: тег другого хакатона (Polkadot Cloud), подача 2025-10-19, награды нет — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:81` — **измерено**.
- v2.0.0 (causal reasoning, FrameNet, fact-checking) — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/version-history.md:41-47` — **план**.
- Агрегированная точность прогнозов в репозитории не заявлена нигде.

## Ограничения и оговорки

- Все файлы завершаются оговоркой «All findings are preliminary and subject to validation» (напр. `sources/research-hub/studies/global-forecasting-system/analysis/cross-track-synthesis.md:95`).
- Трек 3 прямо признаёт вторичный провенанс: связи взяты из графа памяти и не перепроверены по живым продуктам — `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/QA_REVIEW.md:26`.
- Находки Paper 2 — «published-but-not-independently-replicated» — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:48`.
- В документации `gfs-model` нет заявленного механизма, почему сон несёт прогностический сигнал — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/theory-of-operation.md:755-757`; проектный «Pass 0» (проверка фальсифицируемости) не реализован — `:849`.
- Вопрос о живом «втором входе» (`asrp.tech/public-graphql`, мутации `dreamAnalyse`/`dreamForecast`) остаётся неопределённым без доступа к серверу — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/README.md:203-207`.
- Отсутствие биосенсорного кода может объясняться запретом биоданных в git — оговорка самого репозитория — `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:436-437`.
- Внутренние несоответствия (найдено при чтении):
  - «working product with a live API» (`sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/MASTER_product.md:13`) против «no route that can execute a GFS forecast» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:70`).
  - «5-pass» (`sources/research-hub/studies/global-forecasting-system/archive/README_2026-11-19_pre-showcase.md:129`) против «no single honest number exists» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:109`).
  - «до 3 событий» (`sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/MASTER_product.md:23`) против дефолта 10 в коде (`sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:60`).
  - Держатель патента «ASRP LLP» остался в `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/kapusta-rating-mechanism.md:19`, `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/MASTER_pipeline.md:50`, `sources/research-hub/studies/global-forecasting-system/analysis/cross-track-synthesis.md:78`, хотя `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32` называет заявителями трёх физлиц.
  - Разбивка 158 снов (86 + 34 + 16) даёт 136 — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:36`.
  - Фантомная цитата `study_repo: null` повторялась в пяти файлах и отозвана — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/name-resolution.md:36`.

## Связи с экосистемой ASRP

- [[gms]] — субстрат/маркетплейс, GFS — прогнозный слой поверх; один whitepaper — `sources/research-hub/studies/global-forecasting-system/analysis/cross-track-synthesis.md:78`.
- [[pub-gms-gfs-whitepaper]] — Paper 1, DOI `10.33140/JIBF.03.01.03` — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:15`.
- [[pub-forecasting-banchenko-technology]] — Paper 2, DOI `10.33425/2690-8077.1119` — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:16`.
- [[three-dimensional-time]] — DOI `10.1142/S2424942425500045`, только теоретическая опора — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:17`.
- [[pub-banchenko-market]] — экономическая модель Трека 3, DOI `10.55186/2413046X_2023_8_8_414`; иной механизм, чем Kapusta — `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/kapusta-rating-mechanism.md:45`.
- [[pub-dream-synchronisation]] — DOI `10.33140/iimj.02.01.06` относится к сиблинг-исследованию снов, не к GFS — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:77`.
- [[gfs-patent]] — заявка KZ 2025/1096.1, заявители — три физлица — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:31-33`.
- [[asrp-too-pnir-kazakhstan]] — в заявке только адрес для переписки — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32`.
- [[kapusta-money]] — описан как рейтинг-субстрат (нарратив) — `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/kapusta-rating-mechanism.md:11`; в коде — баллы — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53`.
- [[quantum-resistant-ledger]] — заявленный слой расчётов; реализации нет — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:50`.
- [[asrp-exchange]] — заявленная площадка публикации прогнозов; домены NXDOMAIN — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:52`.
- [[arcanum12th-bot]] — легаси-бот шлёт текст сна на `/analyze`; путь мёртв — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:36`.
- [[arcanum12th-education]] — заявленный источник биоданных (нарратив) — `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/MASTER_pipeline.md:13`.
- [[asrp-tech]] — сайт показывает статические прогнозы и публикует GraphQL-мутации — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:29`, `:83`.
- [[theta-hackathon-berlin]] — билд породил v0.1.0 — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:49`.
- [[astanahub-digital-bridge-2025]] — отбор не пройден — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:32`.
- [[mykhailo-kapustin]] — автор Kapustin Markers Algorithm, презентовал на сцене — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/team-roles.md:14`.
- [[kyryl-zmiienko]], [[aleksandr-gromyko]], [[andrii-kryliuk]] — industry-mapping, Telegram-бот, веб-интерфейс — `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:19-21`.
- [[denis-banchenko]] — директор программы; личный клеймант copyright — `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:50`.
- [[pub-lucid-dreaming-induction]] — связь только тематическая, не вход пайплайна — `sources/research-hub/studies/global-forecasting-system/analysis/ecosystem-relations.md:49-51`.
- [[asrp-art]] — в его репозитории лежит документ-спека «Kapusta Token»/QRL без кода — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:98`.

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`46b165a`. Префикс `S/` = `sources/research-hub/studies/global-forecasting-system/`. Входные данные: `materials/harvest/deep/global-forecasting-system.json` (не канон).

The Global Forecasting System Study is a private, multi-track research hub that documents an ASRP system which, by its own description, turns dream narratives into event forecasts checked against news. It records the published papers, a pending patent application and the product history, and separates what is claimed from what code and live servers showed on 2026-08-11: a real forecasting engine, but no reachable analysis route and no implementation of the wider economic design. No accuracy of forecasts is established, and the papers' mechanism hypotheses are unreplicated.

### Доказано (есть в репозитории)

- Dated live check 2026-08-11: the GFS product domain's own OpenAPI listed 24 paths / 33 operations and no route that can run an analysis. (`S/ecosystem-reconciliation/analysis/call-graph.md:74`)
- The retired public path returns 410 Gone since 2026-08-06 (a security fix); the replacement module was specified but never built. (`S/ecosystem-reconciliation/analysis/call-graph.md:76`)
- The engine input is free text only; no biosensor/EEG/GSR/genetic ingestion path exists in the code (grep of the repo). (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:42`)
- gfs-mcp implements exactly 71 tools, matching the site's '71 instruments' claim - the only headline number that checked out exactly. (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:48`)
- No code anywhere in the organisation implements the whitepaper's GMS design (Mental Object, QRL, rights layer); searched with stated scope. (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:92`)
- 'Kapusta' in code is one integer balance column from a 2021 migration, not linked to forecast accuracy. (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:53`)
- Real order-signing betting code exists in the GFS model (Polymarket subsystem), off by default at two levels. (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:119`)
- Patent application KZ 2025/1096.1 names three individuals as applicants; the LLP is only the correspondence address. (`S/methodology-papers/catalog/identifiers.md:32`)
- Both paper DOIs were verified against the journal pages on 2026-07-10. (`S/methodology-papers/catalog/identifiers.md:15`)
- The 2024 methodology paper's own regression tables show no significant predictor (document-level fact about the paper, not a finding about forecasting). (`S/ecosystem-reconciliation/design/SOURCE-NOTE-banchenko-technology-2024.md:122`)
- The Devpost page cited as proof of a Theta EuroCon win carries a different hackathon tag and shows no award. (`S/ecosystem-reconciliation/analysis/QA_REVIEW.md:68`)
- Pass-count disorder is measured: five numbering schemes exist and no single honest number is available. (`S/ecosystem-reconciliation/README.md:209`)

### Заявлено, но не доказано

- A 'versioned, working product with a live API' (Track 2 master); contradicted for the product plane by the 2026-08-11 live check. (`S/product-and-build/analysis/MASTER_product.md:13`)
- Dreams plus biosensor data feed the forecasts (README); no biosensor path exists in code. (`S/archive/README_2026-11-19_pre-showcase.md:62`)
- Positioning as a competitor to BlackRock's Aladdin: a positioning statement, no comparison evidence in the repo. (`S/archive/README_2026-11-19_pre-showcase.md:62`)
- Accuracy-to-credit feedback loop (the patent mechanism): described, not implemented anywhere. (`S/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:54`)
- Paper 2 claims dream-to-event intervals cluster near Fibonacci numbers; published, not independently replicated. (`S/methodology-papers/analysis/paper-jjr-forecasting.md:35`)
- Paper 2 states that dream/market correlation 'has been demonstrated'; the study's own source note says the printed tables do not support it. (`S/ecosystem-reconciliation/design/SOURCE-NOTE-banchenko-technology-2024.md:134`)
- Whitepaper mechanism (quantum intelligence during sleep): asserted in the paper, implemented or tested nowhere in gfs-model. (`S/ecosystem-reconciliation/BRIEFING.md:74`)
- API latency figures (Full Analysis 15-25 s etc.) come from the product page, not from a measurement in this repo. (`S/product-and-build/analysis/MASTER_product.md:42`)
- Org profile claims a Theta EuroCon win; its own linked evidence shows no award. (`S/ecosystem-reconciliation/README.md:224`)
- v2.0.0 (causal reasoning, fact-checking, FrameNet) is a plan. (`S/product-and-build/analysis/version-history.md:41`)
- Holder of the patent as 'ASRP LLP' survives in Track 1-3 pages although the filing names individuals. (`S/dream-biosensor-pipeline/catalog/ecosystem-links.md:55`)

### Статус сейчас

- Repository status is ACTIVE (README header table). (`S/archive/README_2026-11-19_pre-showcase.md:13`)
- Patent application KZ 2025/1096.1 is pending, not granted (Kazpatent cabinet 2026-07-14: examination on the merits). (`S/methodology-papers/catalog/identifiers.md:33`)
- Owner decisions about the existing systems are queued, not made (8 forks). (`S/ecosystem-reconciliation/NEXT.md:22`)
- Design step (reproduction of the concept) started 2026-08-12; it records decisions to build, not results. (`S/ecosystem-reconciliation/NEXT.md:23`)
- Primary-source dumps for the product track (habr, medium, product page) are still stubs. (`S/product-and-build/raw/habr-947040.md:3`)
- The graph viewer (preview.html + libs) is not present yet; the JSON exists. (`S/graph/README.md:3`)
- Two videos were added on 17 Nov 2026 from the owner's copy; production date and author are TO VERIFY. (`S/product-and-build/media/README.md:3`)
- Last dated production check in the repo is 2026-08-11; later state of the API is not recorded here. (`S/ecosystem-reconciliation/analysis/call-graph.md:16`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[valeria-ovseannicova]] — упоминает: one of three patent applicants (`S/methodology-papers/catalog/identifiers.md:32`: «Ovseannicova V.A., Banchenko D.Y., Kapustin M.M.»)
- [[hyperbolic-blood-plasma]] — упоминает: sibling hyperbolic-field study, linked in ecosystem table (`S/archive/README_2026-11-19_pre-showcase.md:298`: «Hyperbolic Field Blood Plasma Study / Исследование плазмы крови»)
- [[hyperbolic-agricultural]] — упоминает: sibling hyperbolic-field study, linked in ecosystem table (`S/archive/README_2026-11-19_pre-showcase.md:299`: «Hyperbolic Field Agricultural Study / Сельскохозяйственное исследование»)
- [[axionetic-art]] — упоминает: ASRP.art repo linked; holds the Kapusta Token spec per Track 4 (`S/archive/README_2026-11-19_pre-showcase.md:300`: «Искусство и сознание | [View / Просмотр](https://github.com/AdvancedScientificResearchProjects/Axionetic_Sensing_Reactions_Platform_in_Art)»)
- [[asrp-drift]] — упоминает: portfolio table row: ASRP.drift patent (`S/archive/README_2026-11-19_pre-showcase.md:315`: «| **ASRP.drift / ПНИР.дрифт** | KZ 413554 | [View / Просмотр]»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** R²=0.111 appears 'only as a site claim' (dossier, 'Расхождения с памятью'); memory's publication-lineage says '15 dreamers, 158 dreams, R²=0.111'. → **В репозитории:** The 2024 paper itself reports R² = 0.111 at N = 10 (Figure 7), all p-values non-significant; '15' appears nowhere in the repo. (`S/ecosystem-reconciliation/design/SOURCE-NOTE-banchenko-technology-2024.md:95`) → **Поправка:** Record R²=0.111 / N=10 as a figure reported by the 2024 paper, with its non-significant tables; drop '15 dreamers' unless sourced.
- **Было:** Diagrams, graph JSON and pitch video are 'declared but absent' (dossier was written from a sparse clone). → **В репозитории:** The full clone holds 8 .mmd diagrams, the graph JSON (44 elements) and both videos via Git LFS (added 2026-11-17). (`S/product-and-build/media/README.md:3`) → **Поправка:** Update the dossier's 'Данные и артефакты' section against the full clone.
- **Было:** memory publication-lineage names only copyright TXu002114560. → **В репозитории:** Track 4 verified a second registration VAu 001-625-508, same date and claimant, same title. (`S/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:80`) → **Поправка:** Add VAu 001-625-508 to maps/publication-lineage.md (materials/identifiers.md already has it).
- **Было:** Re-filing date of KZ 412106 is 2025-11-07 in memory's rnd.md (cabinet date). → **В репозитории:** Re-filed 2025-11-08 per the patent repo and identifiers registry. (`S/methodology-papers/catalog/identifiers.md:33`) → **Поправка:** State both dates with their source (patent repo 2025-11-08, cabinet 2025-11-07) in one row.
- **Было:** Memory's maps/overview.md lists GFS as 'Active' without qualification. → **В репозитории:** Repo status is 'Active' but Track 4 found the product plane unreachable since 2026-08-06; the owner confirmed the API down on 2026-11-19 (memory log, not in this repo). (`S/analysis/gfs-gms-ecosystem-map.md:26`) → **Поправка:** Qualify 'Active' in memory's overview: engine real, product endpoint down.
- **Было:** (Reverse gap) The study says canon 'has not absorbed' the 2026-08-06 cutover. → **В репозитории:** Track 4 text: canon has not absorbed either the cutover or the consumer breakage (state of 2026-08-11); memory's rnd.md and claims-ledger C9-C14 have since absorbed it. (`S/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:68`) → **Поправка:** Add a dated note in the repo's MASTER_reconciliation that this row is stale; do not edit raw/.
- **Было:** Dossier C11: memory writes '+N per dream publication' for the Kapusta balance. → **В репозитории:** Repo: '+1 per dream posted', minus N for AI interpretation/images. (`S/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53`) → **Поправка:** Align the claims-ledger wording with '+1 per dream posted'.
- **Было:** Dossier lists patent holder 'ASRP LLP' only as a leftover in a few repo files. → **В репозитории:** The Russian half of the root README still says 'Держатель — ASRP ТОО ПНИР' while its English half and identifiers.md say applicants are three individuals. (`S/archive/README_2026-11-19_pre-showcase.md:319`) → **Поправка:** Correct the RU sentence in the repo (showcase pages already state the individual applicants); keep the old README in archive/.


## Расхождения с памятью

Сверка с `materials/claims-ledger.md` C9–C14 — **согласие по всем шести строкам**, с уточнениями:

- C9 (API без прогнозных маршрутов) — согласие: «24 paths / 33 operations … no analyze, forecast or predict route» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/call-graph.md:73-74`). Дополнение, которого в строке C9 нет: второй вход `asrp.tech/public-graphql` — «probably dead», но «Still undetermined without server access» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/README.md:203-207`).
- C10 (биосенсоров в коде нет) — согласие: `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:78-81`.
- C11 (Kapusta = целочисленный баланс) — согласие: `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53`. Мелкое различие: память пишет «+N за публикацию сна», репозиторий — «`+1` per dream posted».
- C12 (победа на Theta не подтверждена) — согласие: `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:81-82`.
- C13 (заявители — три физлица; KZ 329742 отозвана) — согласие: `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32-33`. Репозиторий добавляет дату первой подачи 2024-11-27 и приоритет от отозванной заявки. Дата переподачи в репозитории — 2025-11-08; память (`maps/clusters/rnd.md:123`) приводит и кабинетную дату 2025-11-07.
- C14 (блокчейн-код есть, но это ставки GFS) — согласие: `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:107-119`.

Прочее:

- `maps/clusters/rnd.md:119` всё ещё говорит «держатель ASRP ТОО ПНИР», тогда как `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32` — «Applicants on the filing are three individuals» (в самой памяти это исправлено строкой `rnd.md:123`).
- `maps/clusters/rnd.md:86` и `:93` — «расчёт в Kapusta.money поверх QRL»; репозиторий показывает, что ничего из этого не реализовано (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:50-53`).
- `maps/publication-lineage.md:23` называет только TXu002114560; репозиторий добавляет VAu 001-625-508 (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:80`; в `materials/identifiers.md` VAu уже есть).
- `maps/publication-lineage.md:27` даёт для Paper 2 «15 сновидцев с 2017, 158 снов; R²=0.111»; в репозитории числа 15 нет, R²=0.111 встречается только как заявление сайта (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:24`).
- Обратное расхождение: репозиторий утверждает, что канон «has not absorbed either the cutover» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:68`) — это устарело: `maps/clusters/rnd.md:100-108` и ledger C9–C14 уже содержат эти поправки.
- `maps/overview.md:83` ставит GFS статус «Active»; по репозиторию продуктовая плоскость недоступна с 2026-08-06.

## Открытые вопросы

- Жив ли вызов `/analyze` через GraphQL asrp.tech (нужен доступ к серверу).
- Сколько прогнозов реально выдано и какова их точность — агрегата нет.
- Существует ли документ об уступке прав по заявке KZ 2025/1096.1 в пользу ТОО.
- Что именно содержит формула заявки: защищает ли она петлю «точность ↔ кредит» (репозиторий утверждает это со слов data-pack, текст заявки не цитируется).
- Точный состав выборки Paper 2 и причина расхождения 158 против 136.
- Существует ли путь биоданных вне git.
- Статус NCI SBIR / IONS и DOI `10.66082/asrp-2026-003` — «NOT INVESTIGATED» (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:112`).

## Что не прочитано

- `SPEC.md`, `STYLE_GUIDE.md`, `TRACK_TEMPLATE/`, `graph/README.md`, `intake/fable-brief.md` — служебные шаблоны.
- `ecosystem-reconciliation/raw/*.md` (13 файлов сырых протоколов) — прочитаны только через сводные файлы.
- `ecosystem-reconciliation/design/*` (REASONING, DECISIONS, walkthrough, big-picture) и `analysis/gfs-gms-program-brief.md` — проектные предложения, не факты; просмотрены только заголовки.
- `ecosystem-reconciliation/analysis/`: `integration-map.md`, `engineering-standards.md`, `capability-inventory.md`, `ai-agent-infrastructure.md`, `adjacent-ml-capability.md`, `research-portfolio.md`, `gms-theory-of-operation.md`, `QA_REVIEW.md`, `NEXT.md`, `BRIEFING.md` — только выборочный grep.
- `theory-of-operation.md` — прочитаны §6.1–6.3, остальное по заголовкам; `decision-queue.md` — D1 и D7.
- Русские половины двуязычных файлов (дубли английских) и бинарные/отсутствующие в клоне диаграммы, граф, видео.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Building an App Store Review Analysis Pipeline with Python NLP & Data Visualization](../../sources/knowledge/arcanum12th-documents/documents/building-an-app-store-review-analysis-pipeline-with-python-nlp-and-data-visualization/) — school, сообщает о результатах
<!-- materials:end -->
