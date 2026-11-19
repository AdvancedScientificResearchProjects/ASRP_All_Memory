---
title: "Repositories Registry"
title_ru: "Реестр репозиториев организации"
type: moc
lang: en
source: "materials/repositories.json"
status: draft
updated: 2026-11-19
---

# materials/repositories.md — репозитории организации ↔ сущности памяти

> Сгенерировано `scripts/gen-repositories.py` из `materials/repositories.json` + `.gitmodules`. НЕ редактировать руками.

**Что здесь:** все 262 репозиториев GitHub-организации `AdvancedScientificResearchProjects` (снимок 2026-11-19), каждый привязан к сущности памяти и к пути, по которому он подключён в `sources/` (если подключён).
**Ключ:** имя репозитория. **Первичный источник:** GitHub API (`gh repo list`, см. `repositories.json`).
**Как читать:** «в памяти» = путь субмодуля (контент доступен после `git submodule update --init --checkout`); пусто = репозиторий НЕ подключён, память знает о нём только то, что написано здесь. Код-репозитории в память не входят по политике (`memory-policy.md`), но перечислены, чтобы агент знал, где искать реализацию.
**Итого:** 262 репозиториев · подключено в память: 45 · привязано к сущности: 134 · форков: 27 · не классифицировано: 19. `status: draft` — привязка по правилам, владельцем не утверждена.

## Память и хабы (26)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `arcanum12th-documents` | pri |  | — | источник памяти (субмодуль) | `sources/knowledge/arcanum12th-documents` |  |
| `arcanum12th-memory` | pri | JavaScript | — | отдельная продуктовая память (не часть asrp.memory) |  | Cross-cutting knowledge base for the Arcanum 12th ecosystem (QA suites/reports first, handoffs/migrations late |
| `arcanum12th-website-content` | pri |  | — | источник памяти (субмодуль) | `sources/website-content/arcanum12th` | Извлечённый контент сайта arcanum12th (второй мозг ASRP) |
| `arcanum12th.education-backup` | pri |  | — | источник памяти (субмодуль) | `sources/legal/data-dumps/education-backup` |  |
| `asrp.av-archive` | pri |  | — | источник памяти (субмодуль) | `sources/knowledge/av-archive` | Аудио/видео-первоисточники ASRP: подкасты, интервью, YouTube-мастера (второй мозг) |
| `asrp.books` | pri |  | — | источник памяти (субмодуль) | `sources/knowledge/books` | Изданные книги (Litres/Knigogid) — второй мозг ASRP |
| `asrp.brand` | pri | CSS | — | источник памяти (субмодуль) | `sources/knowledge/brand` | Брендбук, логотипы, визуальные материалы ASRP — второй мозг |
| `asrp.commerce-hub` | pri |  | — | источник памяти (субмодуль) | `sources/commerce-hub` | ASRP commerce cluster — bulk source documents for commerce-cluster projects (Body Food System et al.) |
| `asrp.contracts` | pri | TeX | — | источник памяти (субмодуль) | `sources/legal/contracts/asrp` |  |
| `asrp.corporate-records` | pri |  | — | источник памяти (субмодуль) | `sources/legal/corporate` |  |
| `asrp.courses-hub` | pri | Python | — | источник памяти (субмодуль) | `sources/courses-hub` | Хаб курсов ASRP/12thArcanum — агрегатор course-репо как submodules (второй мозг) |
| `asrp.grants` | pri |  | — | источник памяти (субмодуль) | `sources/legal/grants` |  |
| `asrp.media-documents` | pub |  | — | источник памяти (субмодуль) | `sources/knowledge/media-documents` |  |
| `asrp.media-website-content` | pri |  | — | источник памяти (субмодуль) | `sources/website-content/media` | Извлечённый контент сайта asrp.media (второй мозг ASRP) |
| `asrp.memory` | pri | Python | — | этот репозиторий |  |  |
| `asrp.partnerships-hub` | pri |  | — | источник памяти (субмодуль) | `sources/partnerships-hub` | Хаб B2B-партнёрств ASRP (wirebee, osnova) — агрегатор как submodules (второй мозг) |
| `asrp.patents-hub` | pri |  | — | источник памяти (субмодуль) | `sources/legal/patents-hub` | Hub for ASRP patent-portfolio repositories (submodules) |
| `asrp.press` | pri | JavaScript | — | источник памяти (субмодуль) | `sources/press` |  |
| `asrp.research-hub` | pri |  | — | источник памяти (субмодуль) | `sources/research-hub` |  |
| `asrp.science-documents` | pri |  | — | источник памяти (субмодуль) | `sources/research-hub/journal/documents` |  |
| `asrp.science-website-content` | pri |  | — | источник памяти (субмодуль) | `sources/website-content/science` | Извлечённый контент сайта asrp.science (второй мозг ASRP) |
| `asrp.tech-website-content` | pri |  | — | источник памяти (субмодуль) | `sources/website-content/tech` | Извлечённый контент сайта asrp.tech (второй мозг ASRP) |
| `ASRP_ecosystem_marketing` | pub | JavaScript | — | источник памяти (субмодуль) | `sources/ecosystem-map` | ASRP ecosystem hub: what the research group has built, what backs it (papers, patent applications, open studie |
| `documents` | pri | Python | — | источник памяти (субмодуль) |  |  |
| `presentations` | pri | JavaScript | — | источник памяти (субмодуль) | `sources/knowledge/presentations` |  |
| `wirebee-memory` | pri |  | — | отдельная продуктовая память (не часть asrp.memory) | `sources/partnerships-hub/partnerships/wirebee/memory` |  |

## Образование — Arcanum12th (41)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `12thArcanumBot` | pri | TypeScript | [[arcanum12th-bot]] | Telegram-бот / webapp |  | Telegram Bot for School "12thArcanum" of Independent Scientific Research Group "ASRP" |
| `ai-agents-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/ai-agents` |  |
| `arcanum12th-admin-web` | pri | Vue | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-api` | pri | JavaScript | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-api-nest` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  | arcanum12th-api pilot: NestJS + Prisma + Kysely port of the author-api (categories/authors/documents/content), |
| `arcanum12th-author-gateway` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  | GraphQL-to-REST BFF gateway: translates author-web's GraphQL calls to arcanum12th-api-nest's REST API |
| `arcanum12th-author-mcp` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-author-web` | pri | Vue | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-automation` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-cli` | pri | Python | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-core` | pri | Shell | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-curator-web` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-infrastructure` | pri | Shell | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th-marketing` | pri |  | [[arcanum12th-education]] | платформа школы |  | Marketing and growth content for the Arcanum 12th ecosystem |
| `arcanum12th-mobile` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  | arcanum12th mobile app — React Native (Expo) client for the Arcanum 12th education platform |
| `arcanum12th-pentest-harness` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  | Automated security-testing harness for arcanum12th-api-nest's author-api/public-api REST surfaces |
| `arcanum12th-telegram-bot` | pri | JavaScript | [[arcanum12th-bot]] | Telegram-бот / webapp |  |  |
| `arcanum12th-telegram-bot-grammy` | pri | TypeScript | [[arcanum12th-bot]] | Telegram-бот / webapp |  |  |
| `arcanum12th-telegram-webapp` | pri | TypeScript | [[arcanum12th-bot]] | Telegram-бот / webapp |  |  |
| `arcanum12th-website` | pri | Vue | [[arcanum12th-education]] | платформа школы |  |  |
| `arcanum12th.education` | pri | TypeScript | [[arcanum12th-education]] | платформа школы |  |  |
| `artifacts-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/artifacts` |  |
| `asrp-author-kit` | pri ·arch | Vue | [[arcanum12th-education]] | платформа школы |  |  |
| `asrp-courses` | pri | Python | [[arcanum12th-education]] | платформа школы |  |  |
| `asrp.author-profile-website` | pri | Vue | [[arcanum12th-education]] | платформа школы |  |  |
| `asrp.school-staff-website` | pri | JavaScript | [[arcanum12th-education]] | платформа школы |  |  |
| `ASRP_Arcanum12th_Extrasensory_Course` | pri | HTML | [[arcanum12th-education]] | курс |  |  |
| `ASRP_UAP_Reverse_Engineering_Course` | pri | Python | [[uap-course-agent-team]] | курс (флагман) |  |  |
| `body-building-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/body-building` |  |
| `breathing-practices-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/breathing-practices` |  |
| `communication-protocols-telemetry-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/communication-protocols` |  |
| `course-kit` | pri | Python | [[arcanum12th-education]] | платформа школы |  |  |
| `embedded-systems-programming-course` | pri | Shell | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/embedded-systems` |  |
| `finsler-geometry-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/finsler-geometry` |  |
| `lucid-dreams-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/lucid-dreams` |  |
| `microelectronics-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/microelectronics` |  |
| `prp-happiness-formula-course` | pri | Python | [[arcanum12th-education]] | курс |  | 🧬 ASRP 'PRP — Happiness Formula' / Property of ASRP · created by founder/CEO Denis Banchenko / Bilingual EN/RU |
| `robotics-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/robotics` |  |
| `rtos-embedded-os-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/rtos-embedded-os` |  |
| `security-ssh-debugging-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/security-ssh-debugging` |  |
| `tarot-course` | pri |  | [[arcanum12th-education]] | курс | `sources/courses-hub/courses/tarot` |  |

## Технологии сознания (14)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrp.art-api-nest` | pri | TypeScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-author-mcp` | pri | TypeScript | [[asrp-art]] | ASRP.art |  | Art author MCP server (remote HTTP + stdio), artwork draft tools |
| `asrp.art-author-web` | pri | TypeScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-core` | pri | Shell | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-expert-web` | pri | TypeScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-infrastructure` | pri | Shell | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-staff-web` | pri | TypeScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-web` | pri | TypeScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.art-website` | pri | JavaScript | [[asrp-art]] | ASRP.art |  |  |
| `asrp.gms-core` | pri |  | [[gms]] | GMS |  |  |
| `ASRP.synchromodel` | pri |  | [[asrp-drift]] | ASRP.drift |  |  |
| `ASRP_Axionetic_Sensing_Reactions_Platform_in_Art` | pri | Python | [[asrp-art]] | ASRP.art |  | Axionetic Sensing Reactions Platform in Art - Consciousness State Objectification & Inter-Civilization Art/Tec |
| `ASRP_Drift_Study` | pri | JavaScript | [[asrp-drift]] | ASRP.drift | `sources/research-hub/studies/asrp-drift` | ASRP.drift — neurointegration for team synchronisation (deep resonant sync patent, BCI review, Inspira-X modul |
| `Global_Mental_System_Study` | pri | Mermaid | [[gms]] | GMS | `sources/research-hub/studies/gms` | Global Mental System — research study (GMS/GFS shared whitepaper, ASRP.exchange, Mental Objects tokenization) |

## R&D — GFS (11)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrp.gfs-core` | pri | Shell | [[gfs]] | GFS |  |  |
| `asrp.gfs-staff-website` | pri |  | [[gfs]] | GFS |  |  |
| `ASRP_KAPUSTA_Hybrid_Quantum_Resistant_Cryptocurrency` | pri | Python | [[kapusta-money]] | Kapusta |  | KAPUSTA — a hybrid centralized/decentralized cryptocurrency and NFT ecosystem by ASRP, designed for quantum-re |
| `Banchenko_Dream_Research_Study` | pri | JavaScript | [[pub-dream-synchronisation]] | исследование сновидений | `sources/research-hub/studies/banchenko-dream-research` | Banchenko dream-research methodology — lucid dreaming induction, dream synchronization, dream-funding market,  |
| `gfs-api` | pri | TypeScript | [[gfs]] | GFS |  |  |
| `gfs-infrastructure` | pri | Shell | [[gfs]] | GFS |  |  |
| `gfs-mcp` | pri | TypeScript | [[gfs]] | GFS |  |  |
| `gfs-model` | pri | Python | [[gfs]] | GFS |  |  |
| `gfs-telegram-bot` | pri |  | [[gfs]] | GFS |  |  |
| `gfs-website` | pri | Vue | [[gfs]] | GFS |  |  |
| `Global_Forecasting_System_Study` | pri | HTML | [[gfs]] | GFS | `sources/research-hub/studies/global-forecasting-system` | Global Forecasting System — research study (methodology, product, dream-biosensor pipeline) |

## R&D — гиперболическое поле (11)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `ASRP_Channel19_Chocolate_Neurocognitive_Research` | pri | Python | [[fbhfs-patent]] | платформа H-поля |  | Multimodal research on the hypothesized effects of Channel 19 treated chocolate on lucid dreaming, cognitive a |
| `ASRP_D_G_Ahmetov_Toroidal_Vortex_Rings` | pri |  | [[fbhfs-patent]] | платформа H-поля |  |  |
| `ASRP_Hiperbolic_Emitter_Generator` | pri |  | [[fbhfs-patent]] | платформа H-поля |  | .3mf format |
| `ASRP_Hyperbolic_Field_Agricultural_Study` | pub | Python | [[hyperbolic-agricultural]] | исследование |  | Experimental research study investigating the effects of hyperbolic fields on seed germination, plant growth d |
| `ASRP_Hyperbolic_Field_BloodPlasma_Study` | pub | Jupyter Notebook | [[hyperbolic-blood-plasma]] | исследование |  | 🔬 ASRP Blood Plasma Coagulation Study / Experimental datasets, imaging & analysis / Bilingual EN/RU / Part of  |
| `ASRP_Hyperbolic_Field_DAAT_Crystal_Study` | pri | Python | [[hyperbolic-daat-crystal]] | исследование |  | Research study investigating human interaction with DAAT crystals produced using hyperbolic field technologies |
| `ASRP_Hyperbolic_Field_Emitter_Programs` | pri |  | [[fbhfs-patent]] | платформа H-поля |  | 🌀 Audio field programs for hyperbolic field emitters (patent KZ 2025/1095.1), organised on the Tree of Sephiro |
| `ASRP_Hyperbolic_Field_Platform_Study` | pri | Python | [[fbhfs-patent]] | платформа H-поля |  | Hyperbolic Field Platform (FBHFS) — shared theory + cross-study synthesis over the Hyperbolic_Field_* study fa |
| `ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study` | pub | Python | [[hyperbolic-saccharomyces]] | исследование |  | This project investigates the effects of hyperbolic field modulation on Saccharomyces cerevisiae as a model bi |
| `ASRP_The_Hypercomplexs_Numbers_and_Hyperbolic_Fields` | pri | HTML | [[fbhfs-patent]] | платформа H-поля |  |  |
| `crystal-oscillator` | pri |  | [[fbhfs-patent]] | платформа H-поля |  |  |

## R&D — устройства (5)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA` | pub |  | [[qtdsa]] | QTDSA (концепт-ТЗ) | `sources/research-hub/studies/qtdsa` | ASRP Quantum-Grade Time Deviation Sensor Array (QTDSA) — a multi-channel high-precision system for detecting u |
| `capsule-public-v1.3.0` | pri | HTML | — | SDK нейроинтерфейсов партнёров (код, вне памяти) |  |  |
| `Inspira-X_Study` | pri | Mermaid | [[inspira-x]] | Inspira-X | `sources/research-hub/studies/inspira-x` | Inspira-X — research study (respiratory biofeedback, patent, DAAT Crystal bundle) |
| `Neiry_BCI` | pri | Python | — | SDK нейроинтерфейсов партнёров (код, вне памяти) |  |  |
| `Neuro_Play_SDK` | pri | Jupyter Notebook | — | SDK нейроинтерфейсов партнёров (код, вне памяти) |  | Stabilized internal mirror of NeuroPlaySDK Native Web layer, used for neurointerface integration, XR systems,  |

## R&D — UAP (1)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `ASRP_UAP_Reverse_Engineering_Study` | pub | HTML | [[uap-reverse-engineering]] | исследование |  | Multidisciplinary research framework focused on the analysis and theoretical reconstruction of Unidentified Ae |

## R&D — биомед (1)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `ASRP_Oncology_Treatment_Practical_Research` | pri | Python | [[temporal-desynchronization]] | онкологические наблюдения (🔒 pending IP, memory-policy) |  | Structured, de-identified documentation and analysis of practical oncology cases, treatment responses, safety  |

## Патенты (7)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrpukatlant` | pri |  | — | Atlant (сущности нет) |  |  |
| `atlant_inception` | pri | CSS | — | Atlant (сущности нет) |  |  |
| `atlant_inception_3D_models` | pri |  | — | Atlant (сущности нет) |  |  |
| `Atlant_Patents` | pri |  | [[kazpatent]] | патентные инструменты/портфель | `sources/legal/patents-hub/patents/atlant` |  |
| `atlantida` | pri | Java | — | Atlant (сущности нет) |  |  |
| `kazpatent` | pri | Python | [[kazpatent]] | патентные инструменты/портфель |  |  |
| `patents-reverse-engineering` | pri |  | [[kazpatent]] | патентные инструменты/портфель |  |  |

## Медиа (28)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `ai-journalist` | pri | Vue | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp-tech-client` | pri | TypeScript | [[asrp-tech]] | asrp.tech |  | Shared ASRP Tech identity client pieces (private npm package) |
| `asrp.donate-website-` | pri | Vue | [[asrp-tech]] | asrp.tech |  |  |
| `ASRP.media` | pri |  | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-api` | pri | JavaScript | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-api-nest` | pri | TypeScript | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-author-mcp` | pri | TypeScript | [[asrp-media]] | ASRP.media / контент-фабрика |  | Media author MCP server (remote HTTP + stdio), document draft tools |
| `asrp.media-author-web` | pri | Vue | [[asrp-media]] | ASRP.media / контент-фабрика |  | asrp.media author panel (Nuxt) — REST client for asrp.media-api-nest |
| `asrp.media-backup` | pri |  | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-core` | pri | Shell | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-infrastructure` | pri | Shell | [[asrp-media]] | ASRP.media / контент-фабрика |  | Deployment definition for the asrp.media stack (compose, nginx, split postgres roles, deploy workflows). |
| `asrp.media-mobile` | pri | TypeScript | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-staff-website` | pri | TypeScript | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.media-website` | pri | Vue | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `asrp.tech-api` | pri | JavaScript | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-api-nest` | pri | TypeScript | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-backup` | pri |  | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-core` | pri | Shell | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-infrastructure` | pri | Shell | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-staff-website` | pri | TypeScript | [[asrp-tech]] | asrp.tech |  |  |
| `asrp.tech-website` | pri | Vue | [[asrp-tech]] | asrp.tech |  | ASRP.tech — Official Site of the independent research holding “Advanced Scientific Research Projects”, part of |
| `ASRP_marketing_engine` | pri | Python | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `content-orchestrator-agentic` | pri | Python | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `content-orchestrator-cursor` | pri | Python | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `media-service` | pri | JavaScript | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `presfeed-scrapper` | pri | Python | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `pressfeed-scrapper` | pri |  | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |
| `video-uploader-engine` | pri | Python | [[asrp-media]] | ASRP.media / контент-фабрика |  |  |

## Наука — журнал (14)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrp.science-api` | pri |  | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-api-graphql` | pri ·arch | JavaScript | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-api-nest` | pri | TypeScript | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-author-mcp` | pri | TypeScript | [[asrp-science]] | ASRP.science |  | Science author MCP server (remote HTTP + stdio), paper/document draft tools |
| `asrp.science-author-web` | pri | Vue | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-core` | pri | Shell | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-infrastructure` | pri | Shell | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-llm` | pri | Python | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-staff-website` | pri | TypeScript | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-studio` | pri | TypeScript | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-telegram-bot` | pri | JavaScript | [[asrp-science]] | ASRP.science |  |  |
| `asrp.science-website` | pri | Vue | [[asrp-science]] | ASRP.science |  | ASRP.science — Official Head Website of the peer-reviewed scientific journal of the independent research holdi |
| `crossref-service` | pri | JavaScript | [[asrp-science]] | ASRP.science |  |  |
| `docling` | pri | Python | [[asrp-science]] | ASRP.science |  |  |

## Коммерция (5)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrp.exchange-core` | pri |  | [[asrp-exchange]] | ASRP.exchange / Market |  | Umbrella monorepo for ASRP.exchange — the venue layer of the GMS/GFS ecosystem. Concept stage: no code yet. |
| `asrp.market-api` | pri | JavaScript | [[asrp-exchange]] | ASRP.exchange / Market |  |  |
| `asrp.market-website` | pri | Vue | [[asrp-exchange]] | ASRP.exchange / Market |  |  |
| `asrp.shop-backup-` | pri |  | [[asrp-shop]] | ASRPshop |  |  |
| `ASRP_Crowdfunding_Research` | pri | HTML | [[crowdfunding-inspira-x]] | краудфандинг |  | Crowdfunding research organised by platform (Kickstarter first): rules, page anatomy, builder fields, official |

## Коммерция и право (10)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `asrp-portfolio-public` | pri |  | — | юр./инвест./портфолио |  |  |
| `asrp.application-submissions` | pri |  | — | юр./инвест./портфолио |  |  |
| `asrp.docs-templates` | pri | TeX | — | юр./инвест./портфолио |  |  |
| `asrp.investor-package` | pri |  | — | юр./инвест./портфолио |  |  |
| `asrp.portfolio` | pri | Python | — | юр./инвест./портфолио |  | ASRP engineering portfolio — anonymized, client-shareable case studies |
| `ASRP_Funding_Correspondence_Processor` | pri | Python | — | юр./инвест./портфолио |  |  |
| `ASRP_Investment_Due_Diligence_and_Deal_Analysis` | pri |  | — | юр./инвест./портфолио |  | Structured due diligence, correspondence, legal and financial analysis of investment funds, investors, interme |
| `ASRP_Legal_Entities_and_Contracts_Registry` | pri | Python | — | юр./инвест./портфолио |  |  |
| `ASRP_Portfolio_Template` | pri | Python | — | юр./инвест./портфолио |  | Canonical scripts/templates toolchain for ASRP engineering-portfolio repos |
| `sub-contracts` | pri |  | — | юр./инвест./портфолио |  |  |

## Партнёрства (6)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `osnova` | pri | TypeScript | — | партнёр (см. partnerships-registry) |  |  |
| `osnova-contract-docs` | pri | HTML | — | партнёр (см. partnerships-registry) | `sources/partnerships-hub/partnerships/osnova/contract-docs` |  |
| `wirebee-contract-docs` | pri | Python | — | партнёр (см. partnerships-registry) | `sources/partnerships-hub/partnerships/wirebee/contract-docs` |  |
| `wirebee-core` | pri |  | — | партнёр (см. partnerships-registry) |  |  |
| `wirebee-phone-platform` | pri | TypeScript | — | партнёр (см. partnerships-registry) |  |  |
| `woolf` | pri | TypeScript | — | партнёр (см. partnerships-registry) |  |  |

## Платформа и инструменты (33)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `AdvancedScientificResearchProjects` | pri |  | — | инфраструктура / агенты / шаблоны |  |  |
| `agent-landing-builder` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `agent-project-manager` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp-core` | pri | Shell | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp-harness` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp-harness-board` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp-kit` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  | Shared Nuxt Layer mechanical kit for ASRP staff panels (ADR-0004 Invariant 8 exception, @asrp/panel-kit) |
| `asrp-mcp-kit` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  | Shared MCP key contract for ASRP products: key format/hash, scopes, errors, limits, audit line |
| `asrp-ui-library` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp.business-agent-spec` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  | Vendor-agnostic plug-in specification for business-process AI agents, distilled from ASRP/OSNOVA production ex |
| `asrp.monitoring` | pri | JavaScript | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp.partner-telegram-bot` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `asrp.voice-ai-spec` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `ASRP_Agents_Hierarchy` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `ASRP_AION_Command_Center` | pri | C | — | инфраструктура / агенты / шаблоны |  |  |
| `ASRP_Open_AI_Models_Vault` | pri | Python | — | инфраструктура / агенты / шаблоны |  | A reproducible, versioned preservation archive and visual knowledge base for publicly available AI models, wei |
| `ASRP_Single_Study_Template` | pri |  | — | инфраструктура / агенты / шаблоны |  |  |
| `ASRP_Track_Hub_Template` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `ASRP_Universal_Operating_System` | pri | Mermaid | — | инфраструктура / агенты / шаблоны |  | ASRP Universal Operating System (UOS) — An AI-native, real-time, substrate-agnostic operating system unifying  |
| `ASRP_WebAR_MiniScene` | pub |  | — | инфраструктура / агенты / шаблоны |  | ASRP WebAR MiniScene — a lightweight WebAR prototype designed for browser-based AR. Includes basic AR interact |
| `dev-envs` | pri |  | — | инфраструктура / агенты / шаблоны |  |  |
| `developer-bridge` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `docgen` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `editor` | pri | Vue | — | инфраструктура / агенты / шаблоны |  |  |
| `email-service` | pri | JavaScript | — | инфраструктура / агенты / шаблоны |  |  |
| `github-sdk` | pri |  | — | инфраструктура / агенты / шаблоны |  |  |
| `graphql-schema-watcher` | pri | JavaScript | — | инфраструктура / агенты / шаблоны |  |  |
| `lang-agent-core` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `lumus-ai` | pri | Python | — | инфраструктура / агенты / шаблоны |  |  |
| `packages` | pri | JavaScript | — | инфраструктура / агенты / шаблоны |  |  |
| `services` | pri | JavaScript | — | инфраструктура / агенты / шаблоны |  |  |
| `telegram-tma-boilerplate` | pri | TypeScript | — | инфраструктура / агенты / шаблоны |  |  |
| `tender-agent` | pri | Shell | — | инфраструктура / агенты / шаблоны |  |  |

## Рабочие пространства основателя (3)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `DENIS_BANCHENKO_WORKSPACE` | pri | Shell | [[denis-banchenko]] | личное рабочее пространство |  | Centralized repository for articles, courses, and applied content supporting the ASRP ecosystem of research, t |
| `PERSONAL_LORD_GUARDIAN` | pri | Python | [[denis-banchenko]] | личное рабочее пространство |  | Personal security toolkit for protecting system integrity, network connections, and operational privacy on per |
| `TARO` | pri | Java | [[denis-banchenko]] | личное рабочее пространство |  | Reference book on tarot cards |

## Не классифицировано (назначение не установлено) (19)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `camerton` | pri | Clojure | — | — |  | Monitoring of borders and cameras |
| `cds_adapter` | pri | Java | — | — |  |  |
| `client-application` | pri | CSS | — | — |  |  |
| `eco` | pri | C# | — | — |  |  |
| `ecology` | pri | C# | — | — |  | Экологическая информационная система Ленинградской области |
| `EISLO_ANDROID_APP` | pri | Java | — | — |  | The application for the android environmental information system |
| `geo-data` | pri |  | — | — |  |  |
| `geotron` | pri | Clojure | — | — |  |  |
| `geotron_cameras` | pri | Go | — | — |  |  |
| `get_from_cameras_and_write_loop` | pri |  | — | — |  | Берет с камер данные (без фото) и пишет в базу ЦДХ, оотуда уже забирает геотрон через модуль cds адаптер |
| `gos_tech_nadzor` | pri | JavaScript | — | — |  |  |
| `moldova` | pri | C | — | — |  |  |
| `monitor_for_simicon` | pri |  | — | — |  | System monitoring of Simicon plant equipment, such as Cordon, Chris |
| `photo_video_fixation` | pri | JavaScript | — | — |  |  |
| `photo_video_fixation_new` | pri | JavaScript | — | — |  |  |
| `portal` | pri |  | — | — |  | Synchronization and time correction system for photoradar systems Arena, Grachet |
| `restaurants` | pri | JavaScript | — | — |  | A new draft ASRP focused on the restaurant business |
| `Smart_city_of_St_Petersburg` | pri |  | — | — |  | Portal of The Smart city of St. Petersburg |
| `the_engine_of_sites_on_the_clojur` | pri | Clojure | — | — |  | Our site, the site should be not just a good ideal, because it's our face |

## Внешние форки (не память ASRP) (27)

| репозиторий | вид. | язык | сущность | роль | в памяти | описание (GitHub) |
|---|---|---|---|---|---|---|
| `aves` | pub | Python | — | форк чужого open-source |  | AVES: Animal Vocalization Encoder based on Self-Supervision |
| `avex` | pub | Python | — | форк чужого open-source |  | Animal Vocalization Encoder Library |
| `beans-zero` | pub | Python | — | форк чужого open-source |  | BEANS-Zero benchmark |
| `BEBE` | pub | Python | — | форк чужого open-source |  | The Biologger Ethogram Benchmark |
| `biodcase_2025_task1_public` | pub | Python | — | форк чужого open-source |  | Evaluation and Baseline System for BioDCASE 2025 Task 1: Multi-Channel Alignment |
| `biodenoising` | pub | Python | — | форк чужого open-source |  | denoising methods used in animal vocalization denoising |
| `biodenoising-datasets` | pub | Python | — | форк чужого open-source |  | lightweight Python library to download and process audio datasets used in denoising of animal vocalizations |
| `birdnet-go` | pub | Go | — | форк чужого open-source |  | Realtime BirdNET soundscape analyzer |
| `drasdic_api` | pub | Python | — | форк чужого open-source |  | DRASDIC: Domain Randomization for Animal Sound Detection in Context |
| `Elephant-choruses-context-convergence` | pub | Python | — | форк чужого open-source |  |  |
| `faive_gym_oss` | pub | Python | — | форк чужого open-source |  | Public repository of the RL environment for robotic hands and a simulated model of the Faive Hand (and also so |
| `fewshot` | pub | Python | — | форк чужого open-source |  |  |
| `IsaacLab_team1` | pub | Python | — | форк чужого open-source |  | Unified framework for robot learning built on NVIDIA Isaac Sim |
| `ispa` | pub | Python | — | форк чужого open-source |  |  |
| `JOR_PYMC_V3_1` | pub | Python | — | форк чужого open-source |  | Bayesian implementation of the JOR framework (v3.1), introducing probabilistic modeling of anomalous flight ch |
| `leaflet_color_markers` | pub | JavaScript | — | форк чужого open-source |  | color variations of the standard leaflet marker |
| `NatureLM-audio` | pub | Python | — | форк чужого open-source |  |  |
| `naturelm-audio-demo` | pub | HTML | — | форк чужого open-source |  |  |
| `OmniVoice-Studio` | pub | Python | — | форк чужого open-source |  | The open-source ElevenLabs alternative for local voice cloning, design, create, dubbing and dictation Desktop  |
| `orca_core` | pub | Python | — | форк чужого open-source |  | Core Python Controller of the ORCA Hand |
| `orcahand_description` | pub | Python | — | форк чужого open-source |  | Contains the description files for the Orcahand model (MJCF, URDF) |
| `PLFM_RADAR` | pub | C | — | форк чужого open-source |  | Open-source, low-cost 10.5 GHz PLFM phased array RADAR system |
| `rwr_system` | pub | Python | — | форк чужого open-source |  | Code for Teleoperation, Data Collection and Inference with a dexterous robotic hand, for the RWR2024 class |
| `Sensorized-Soft-Skin` | pub | HTML | — | форк чужого open-source |  | Sensorized Soft Skin for Dexterous Robotic Hands |
| `srl_il` | pub | Python | — | форк чужого open-source |  | A code framework for imitation learning, from ETHz Soft Robotics Labs |
| `voxaboxen` | pub | Python | — | форк чужого open-source |  |  |
| `vqace_mpc` | pub | C++ | — | форк чужого open-source |  | Real-time behaviour synthesis with MuJoCo, using Predictive Control |
