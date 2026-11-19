---
title: "Arcanum12th_BOT"
title_ru: "Arcanum12th_BOT — дневник снов"
type: project
lang: en
source: "ECOSYSTEM_GRAPH_SEED.md"
cluster: education
related: ["[[gfs]]", "[[arcanum12th-education]]", "[[gms]]", "[[kapusta-money]]", "[[banchenko-technology-patent]]", "[[pub-dream-synchronisation]]", "[[pub-lucid-dreaming-induction]]", "[[asrp-too-pnir-kazakhstan]]"]
status: verified
updated: 2026-07-11
---

# Arcanum12th_BOT

**Что:** Dreams journal (текст снов) → GFS. ⚠️ «biosensor data» — только заявление графа/реестров: в коде 4 репозиториев бота биосенсорного кода нет; в старом Telegraf-боте сон-текст отправляется в платный необязательный GFS `/analyze` (`github.com/AdvancedScientificResearchProjects/arcanum12th-telegram-bot/src/lib/pgBoss/handlers/gfs.js:130-144` @208a4f2 (``), в текущем grammY-боте `forecast: false` — прогноз скрыт (`github.com/AdvancedScientificResearchProjects/arcanum12th-telegram-bot-grammy/src/handlers/dreams.ts:16` @b1e55eb (``); API GFS сейчас не работает (решение владельца 2026-11-19). Разбор кода: `materials/harvest/deep/README.md`

**Тип:** `project` (см. `_taxonomy.md`)

**Канон и источник:** MOC кластера в `maps/clusters/` (контекст, статус) · заявления о продукте сверяй с `materials/claims-ledger.md` · первичка: `sources/research-hub/studies/` (исследования), `sources/website-content/tech/pages/` (сайт)

## Связи

**Исходящие:**
- --[claimed: feeds dream text (not biosensor data) to; optional paid /analyze in legacy bot]--> [[gfs]]
- --[claimed: feeds dreams (+ biosensor, no code evidence) → analytical layer]--> [[gms]]

**Входящие:**
- [[arcanum12th-education]] --[courses + bot are dual data sources]-->
- [[kapusta-money]] --[motivates biological sensors]-->
- [[banchenko-technology-patent]] --[covers]-->
- [[pub-dream-synchronisation]] --[founding method (mnemonic dream sync)]-->
- [[pub-lucid-dreaming-induction]] --[early lucid-dream methodology]-->
- [[asrp-too-pnir-kazakhstan]] --[IP licensed via]-->

## Код ботов (чтение 2026-11-19)

Источник: code read 4 репозиториев `github.com/AdvancedScientificResearchProjects/…` (не субмодули; вход — не канон).
- Цепочка: прототип 2023 `12thArcanumBot` (TS, langchain; «find matches between dreams») → `arcanum12th-telegram-bot` (Telegraf + Sequelize + pg-boss, 2025–26) → `arcanum12th-telegram-bot-grammy` (grammY + Fastify, Redis-сессии; последний коммит 2026-11-07; Nest/Prisma — под тегом `nest-legacy`) + Mini App `arcanum12th-telegram-webapp` (Vue). `gfs-telegram-bot` — пустой.
- Функции: дневник снов (голос → Whisper STT), ИИ-толкование, напоминания о сне, каталог курсов/центр, Stripe-оплата через Tech API, рефералы, 14 локалей, каталог статей asrp.media.
- Данные в GFS: только текст сна, через платный пользовательский вызов GFS `/analyze` в старом Telegraf-боте (`docs/api/GFS.md`; кеш Redis 24 ч); в grammy `dreamActions = { interpretation: true, forecast: false }` (`src/handlers/dreams.ts:16`) — прогноз скрыт. Биосенсорного/носимого кода нет ни в одном репозитории; модели Капустина в коде нет. GFS API сейчас не работает (владелец, 2026-11-19).
- Деплой и пользователи: Mini App доступен по `arcanum12th.education/app` (по REPORT code-read); развёрнут ли бот в проде и сколько у него пользователей — **не подтверждено** (в коде только workflow сборки Docker Hub). Живой бот — `arcanum12th-telegram-bot-grammy`; Telegraf-бот (2025) — предшественник.
- Связь исследования снов с ботом: в статье Track 2 дневники велись через Telegram, Arcanum12th — модель анализа; бот как сборщик данных — заявление репо/реестров, ребро «бот → GFS» остаётся заявленным (`maps/studies/banchenko-dream-research.md`).

<!-- harvest:start -->
## Что говорят источники

📄 **Досье по первоисточнику:** [Досье исследования — BANCHENKO DREAM RESEARCH STUDY / ИССЛЕДОВАНИЕ СНОВИДЕНИЙ БАНЧЕНКО](../studies/banchenko-dream-research.md) — читай его первым: дизайн, выборка, результаты и оговорки с путями.

Связи, заявленные в документах (показано 16 из 16; все — `materials/relations-ledger.md`). «Документ говорит» ≠ подтверждённый факт.

- [[arcanum12th-bot]] → *is described as supplying dream diary and biosensors to* → [[gfs]] — `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/MASTER_pipeline.md:14`
- [[arcanum12th-bot]] → *is described as feeding dreams and biosensor data to* → [[gms]] — `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:75`
- [[banchenko-algorithm]] → *is registered as early methodology of* → [[arcanum12th-bot]] — `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:90`
- [[arcanum12th-bot]] → *has founding method* → [[pub-dream-synchronisation]] — `sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:23`
- [[asrp-too-pnir-kazakhstan]] → *licenses* → [[arcanum12th-bot]] — `sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:48`
- [[pub-gms-gfs-whitepaper]] → *reports operational dream-collecting Telegram bot* → [[arcanum12th-bot]] — `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13`
- [[arcanum12th-bot]] → *supplies dream and biosensor data to* → [[gfs]] — `sources/ecosystem-map/README.md:123`
- [[gfs]] → *cannot function without data stream of* → [[arcanum12th-bot]] — `sources/ecosystem-map/README.md:369`
- [[banchenko-technology-patent]] → *underpins product* → [[arcanum12th-bot]] — `sources/ecosystem-map/graph/MONEY_FLOW.md:61`
- [[arcanum12th-bot]] → *gives access to courses of* → [[arcanum12th-education]] — `sources/website-content/arcanum12th/pages/landing/content.en.md:82`
- [[arcanum12th-education]] → *footer links* → [[arcanum12th-bot]] — `sources/website-content/arcanum12th/pages/about/content.en.md:83`
- [[arcanum12th-bot]] → *developed from study of* → [[pub-lucid-dreaming-induction]] — `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/content.en.md:1`
- [[arcanum12th-bot]] → *compares dreams across users* → dream symbol statistics — `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/content.en.md:10`
- [[mykhailo-kapustin]] → *developed* → [[arcanum12th-bot]] — `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69`
- [[arcanum12th-bot]] → *based on research of* → [[denis-banchenko]] — `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69`
- [[arcanum12th-bot]] → *functions as* → dream journal with dream-similarity statistics — `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69`
<!-- harvest:end -->

<!-- evidence:start -->
## Упоминания в источниках

Топ документов по числу упоминаний (всего документов: 7; полная карта — `materials/evidence-map.md`). Упоминание ≠ подтверждённый факт.

- `sources/ecosystem-map/README.md` (карта экосистемы, whitepaper) ×12
- `sources/website-content/arcanum12th/pages/landing/` (сайт arcanum12th) ×4
- `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/` (статьи ASRP.media) ×4
- `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/` (статьи ASRP.media) ×4
- `sources/ecosystem-map/graph/MONEY_FLOW.md` (карта экосистемы, whitepaper) ×2
- `sources/website-content/arcanum12th/pages/about/` (сайт arcanum12th) ×2
<!-- evidence:end -->

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Dream Dictionary of the 21st Century: Artificial Intelligence and Dream Interpretation. H…](../../sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/) — media, продвигает
- [Gadgets for Lucid Dreaming: New Horizons of Consciousness](../../sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/) — media, описывает
<!-- materials:end -->

---
_Сгенерировано `scripts/gen-entities.py` из `ECOSYSTEM_GRAPH_SEED.md`. Не редактировать вручную секцию «Связи» — перегенерировать._
