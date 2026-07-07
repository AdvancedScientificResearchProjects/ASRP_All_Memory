# Инвентаризация репозиториев + находки (IP, граф)

> Часть брифа ASRP Second Memory. Индекс: [context/README.md](README.md).

---

## 3. Слой материалов — структура субмодулей (`sources/`)

```
asrp.memory/
├── README.md                     # карта/индекс второй памяти + описание слоёв
├── .gitmodules                   # все субмодули
│
├── ecosystem-map/                → ASRP_ecosystem_marketing    # KEYSTONE: таксономия, портфель ИС,
│                                 #   список публикаций, граф экосистемы, монетизационный нарратив
│
├── knowledge/                    # редакционный контент платформ (public/private per repo)
│   ├── media-documents/          → asrp.media-documents
│   ├── arcanum12th-documents/    → arcanum12th-documents
│   ├── banchenko-workspace/      → DENIS_BANCHENKO_WORKSPACE   (Obsidian vault)
│   └── presentations/            → presentations               (.pptx деки + брендбук)
│
├── courses/                      # образовательные материалы (школа 12thArcanum + ASRP education)
│   ├── ai-agents/                → ai-agents-course
│   ├── artifacts/                → artifacts-course
│   ├── body-building/            → body-building-course
│   ├── breathing-practices/      → breathing-practices-course
│   ├── communication-protocols/  → communication-protocols-telemetry-course
│   ├── embedded-systems/         → embedded-systems-programming-course
│   ├── extrasensory/             → extrasensory-course
│   ├── finsler-geometry/         → finsler-geometry-course
│   ├── lucid-dreams/             → lucid-dreams-course
│   ├── microelectronics/         → microelectronics-course
│   ├── robotics/                 → robotics-course
│   ├── rtos-embedded-os/         → rtos-embedded-os-course
│   ├── security-ssh-debugging/   → security-ssh-debugging-course
│   ├── tarot/                    → tarot-course
│   ├── uap-reverse-engineering/  → uap-reverse-engineering-course
│   ├── tarot-reference/          → TARO                         (справочник по картам таро)
│   └── _catalog/                 → asrp-courses                 (агрегатор курсов; ПРОВЕРИТЬ: контент vs тулинг)
│
├── research/                     # ИССЛЕДОВАНИЯ — подключается отдельный хаб
│   └── hub/                      → asrp.research-hub            (НОВЫЙ репо, см. §5)
│
├── website-content/              # извлечённый контент сайтов (НОВЫЕ репо, см. §6)
│   ├── tech/                     → asrp.tech-website-content    (создать)
│   ├── science/                  → asrp.science-website-content (создать)
│   ├── media/                    → asrp.media-website-content   (создать)
│   └── arcanum12th/              → arcanum12th-website-content  (создать)
│
├── press/                        → asrp.press                  # НОВЫЙ репо: внешние СМИ + лог аутрича (§6a)
│                                 #   press-mentions/ (сторонние публикации о ASRP)
│                                 #   outreach-log/   (собственный аутрич: LinkedIn, кейсы контактов)
│
├── partnerships/                 # B2B-сотрудничество с компаниями (private submodules, §4a)
│   ├── wirebee/
│   │   ├── memory/               → wirebee-memory              # per-partner "вторая память" (ADR, investigations)
│   │   └── contract-docs/        → wirebee-contract-docs       # вклад ASRP, инженерия, контракты
│   └── osnova/
│       └── contract-docs/        → osnova-contract-docs        # contracts/governance/records/reference
│
└── restricted/                   # ЧУВСТВИТЕЛЬНОЕ — приватные субмодули, изолированный слой
    ├── contracts/                # собственные договоры ASRP (партнёрские — в partnerships/)
    │   ├── asrp/                 → asrp.contracts
    │   └── sub/                  → sub-contracts
    ├── patents/                  # см. §4b — основной IP-портфель живёт ВНЕ организации!
    │   ├── atlant/               → Atlant_Patents
    │   ├── reverse-engineering/  → patents-reverse-engineering
    │   └── kazpatent/            → 7 репо под ЛИЧНЫМ аккаунтом denisbanchenko (§4b)
    └── data-dumps/               # сырые дампы БД / бэкапы
        ├── documents/            → documents
        └── education-backup/     → arcanum12th.education-backup
```

---

## 4. Полная инвентаризация репозиториев (ground truth)

### 4.0 ВХОДИТ — ecosystem-map/ (KEYSTONE, проверено содержимое)
- **ASRP_ecosystem_marketing** (public) — НЕ маркетинговый инструмент, а сводная карта знания
  организации: таксономия 6 кластеров, портфель исследований и патентов, полный список публикаций
  (`whitepaper/README.md`), интерактивный граф экосистемы (`graph/asrp_kumu.json`, 147 сущностей),
  команда/руководство, юр. лица, монетизационный нарратив (EN/RU). Это естественный «корень»/оглавление
  второй памяти. Подключить субмодулем в `ecosystem-map/`.

### 4.1 ВХОДИТ в `asrp.memory` — knowledge/ (редакционный контент)
Проверено содержимое:
- **asrp.media-documents** — статьи медиа-платформы. На каждую статью: `content.en.md` + `content.ru.md`
  + `images/*/metadata.yaml` + `metadata.yaml`. Чистый билингвальный редакционный контент.
- **arcanum12th-documents** — фрагменты курсов/эзотерический контент (EN/RU) + сырые дампы в `data/raw/*.json`.
- **DENIS_BANCHENKO_WORKSPACE** — Obsidian-хранилище (`.obsidian/`, `content/documents/*_ru.md`, каталоги медиа).
  Фактически уже готовый «второй мозг».
- **presentations** — готовые `.pptx` деки (Master, Research Portfolio, Investor, по каждому исследованию)
  + `brand/asrp-presentation-brand-system.md` + агент-стратег.

### 4.2 ВХОДИТ — courses/ (курсы школы 12thArcanum + ASRP education)
`ai-agents-course`, `artifacts-course`, `body-building-course`, `breathing-practices-course`,
`communication-protocols-telemetry-course`, `embedded-systems-programming-course`, `extrasensory-course`,
`finsler-geometry-course`, `lucid-dreams-course`, `microelectronics-course`, `robotics-course`,
`rtos-embedded-os-course`, `security-ssh-debugging-course`, `tarot-course`, `uap-reverse-engineering-course`,
`TARO` (справочник таро).
- РЕШЕНО (проверено деревом): `asrp-courses` и `course-kit` — это ТУЛИНГ, НЕ контент. Исключить.
  - `course-kit` — CLI генерации/валидации курсов (`coursekit/cli.py`, schemas, `.tpl` шаблоны).
  - `asrp-courses` — «ASRP Courses Hub»: 270 MB это `processed_videos/`/`covers/` + видео-пайплайн
    (Whisper/ffmpeg). ВАЖНО: сам контент курсов там подключён 13 git-СУБМОДУЛЯМИ (`course-repos/`,
    список в `courses.tsv`). Т.е. `asrp-courses` — это уже мини-агрегатор курсов через субмодули
    (второй внутренний прецедент паттерна). Для памяти подключаем сами course-репо напрямую (см. выше),
    а не `asrp-courses` (чтобы не тянуть видео-артефакты и тулинг).

### 4.3 ВХОДИТ — research/ (через отдельный хаб, §5)
Решающий критерий — `isFork=false` (собственное исследование ASRP), проверено через `gh repo list`.

**Собственные исследования ASRP (public, fork:false) — точно входят:**
- `Hyperbolic_Field_Agricultural_Study` — поля → прорастание/рост растений (EN/RU)
- `Hyperbolic_Field_BloodPlasma_Study` — коагуляция плазмы крови; KZ 2025/1095.1 Patent; ASRP.drift
- `Hyperbolic_Field_SaccharomycesCerevisiae_Study` — модуляция поля на дрожжах, биохронал (~2.4 GB)
- `Hyperbolic_Field_DAAT_Crystal_Study` — взаимодействие человека с DAAT-кристаллами, когнит./физиол. тесты
- `UAP_Reverse_Engineering_Study` — реверс-инжиниринг UAP-технологий
- `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA` — массив сенсоров отклонения времени (hardware)
- `Axionetic_Sensing_Reactions_Platform_in_Art` — объективизация состояний сознания в искусстве

**Приватное исследование ASRP (fork:false, private) — входит:**
- `Hyperbolic_Field_Emitter_Programs` — аудио-программы/сигналы/протоколы для эмиттеров поля

**⭐ НОВОЕ из графа (2026-07-08) — исследования, которых НЕТ среди GitHub-репо (только в графе/на сайте):**
- `Hyperbolic Field Plants Study`, `Hyperbolic Field Fish Caviar Study` — заявлены как проекты, но
  отдельных репо в org не найдено. → В реестр research-хаба внести как «планируется/нет репо» (TODO-строки).
- **Theory-anchors (5)** — научный каркас, кандидаты в `maps/entities/` и глоссарий: Temporal-desynchronization
  hypothesis · Three-Dimensional Time framework · Channel-19/21 taxonomy · Hyperbolic Dispersion Materials
  for Cancer Detection · Quantum Resistant Ledger. Связаны рёбрами `underpins`/`formal backbone for`.
- **Research-lineage фигуры (external):** Vadim Chernobrov (уфология), Bob Lazar (element-115/S-4) —
  контекстные якоря UAP-линии, НЕ члены команды. В entity-страницах пометить как external context.
- **Outreach-таргеты (institution):** Boeing, Koniku, Neurable, Paradromics, Michael J. Fox Foundation,
  Saatchi, JINR Dubna, LANL/DoE, Cortical Labs, Stanford, NSWC IHD, VA. → слой `outreach-log/` (§6a).
- **Patrons ≈$165k совокупно** (граф уточняет сумму) — 6 именованных: Alexander Ovsyannikov (lead),
  Burilova, Shishkin, Mutsalkhanova-Yushchenko, Bilovodenko, Grivtsova. → `materials/patrons.md`.
- **Юрлицо-владелец IP:** ASRP ТОО ПНИР (KZ, BIN ***REMOVED***) держит ВЕСЬ патентный портфель
  (8 патентов); ASRP LLC Florida держит US Copyright. Рёбра `owns`/`files at` в seed.

**⚠️ Прототип, не исследование:** `ASRP_WebAR_MiniScene` (public, fork:false, но 0KB, пустой testbed
для визуализации DAAT-кристаллов). По умолчанию НЕ в research-хаб; можно в отдельный prototypes-слой.

**ИСКЛЮЧЕНО из research (оказались `isFork=true` — адаптированный чужой код, НЕ собственное исследование):**
`JOR_PYMC_V3_1` (байесовская JOR-модель аномального полёта, UAP-смежная, но форк), `PLFM_RADAR`,
`Sensorized-Soft-Skin`, `Elephant-choruses-context-convergence`. См. §4.6.
- ⚠️ `HiperbolicGenerator` (private, .3mf модели эмиттеров) — не форк; уточнить: research-asset (в хаб) vs производственный файл.

### 4a. ВХОДИТ — partnerships/ (B2B-сотрудничество, private submodules, проверено содержимое)
Отдельный класс: цельная память по каждой компании-партнёру (шире, чем договоры).
- **Wirebee** (телефония / voice-AI платформа):
  - `wirebee-memory` — **прецедент паттерна**: per-partner «вторая память» с ADR (в т.ч.
    `ADR-0001-second-memory-repository`), investigations (jambonz/netsapiens/ultravox/smart-queue),
    materials (glossary, platform-map, links), work-log. Использовать как шаблон структуры для asrp.memory.
  - `wirebee-contract-docs` — запись вклада ASRP: contribution logs, engineering stack analysis,
    телефония, контракты, артефакты (`archive/wirebee-data/`).
- **Osnova**: `osnova-contract-docs` — contracts/ · governance/ · records/ · reference/ · templates/ · OSNOVA_ARCHIVE/.
- ⚠️ Код партнёрств НЕ входит: `wirebee-core`, `wirebee-phone-platform` (операционный код).
- РЕШЕНО (проверено деревом): `moldova` = продукт Roboved (LEGO EV3 сенсоры, STM32-прошивки, roboved.ru) —
  КОД, исключить. `capsule-public-v1.3.0` = публичный C/C++ SDK нейроинтерфейса/EEG-гарнитуры «Capsule»
  (CNFB.h, CEmotions.h, Doxygen) — SDK стороннего/партнёрского устройства, КОД, исключить.
  `woolf` = свалка вендоренных внешних проектов (langchain-main, terraform-main…) — КОД, исключить.
- **Публичный реестр партнёрств (asrp.tech/collaborations, 7 позиций)** — партнёрский слой памяти должен
  покрыть ВСЕ: Neiry (EEG) · Medical Center «Strategy»/Grivtsova · Rebis · Woolf University · OSNOVA GmbH ·
  Tesla for Business · DARPA (BAA). Репо-доки есть только у OSNOVA и Wirebee (Wirebee, кстати, на публичной
  странице НЕ значится); для остальных — записи в реестре `partnerships/README.md` без субмодулей.

### 4b. НАХОДКА: IP-портфель под личным аккаунтом `denisbanchenko` (7 public репо, вне организации!)
Обнаружено через граф экосистемы. Полная документация патентных заявок — официальная переписка с
Казпатентом, стадии экспертизы, юрдокументы — лежит НЕ в org, а под личным аккаунтом:

| Репо (github.com/denisbanchenko/…) | Патент | Размер |
|---|---|---|
| `Kazpatent_Fractal_Biomedical_System_Patent` | KZ 2025/1095.1 — FBHFS (база DAAT Crystal + fashion + plasma study) | 2 MB |
| `Kazpatent_Inspira-X_Respiratory_Analysis_Patent` | KZ 2025/0914.1 (№ 399693) | 2.9 MB |
| `Kazpatent_Global_Forecasting_System_Patent` | KZ 2025/1096.1 — GFS (Kapusta rating substrate) | 18 MB |
| `Kazpatent_Biophotonic_Neurodiagnostic_System_Patent` | KZ 2025/1097.1 | 20 MB |
| `Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent` | KZ 2025/0592.1 + **PCT 412362** | 5.6 MB |
| `Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent` | KZ 413554 — ASRP.drift | 32 MB |
| `Kazpatent_Body_Food_System_Patent` | (KZ заявка; связан с US Copyright TXu002116250) | 735 KB |

- Подключить все 7 субмодулями в `sources/restricted/patents/kazpatent/` (или в отдельный `ip/`-слой —
  репо публичные, так что `restricted/` не обязателен; решить с владельцем).
- ⚠️ Губернанс-вопрос владельцу: перенести/зеркалировать эти репо в организацию? Личный аккаунт —
  единая точка отказа для ключевого IP-портфеля.
- **US Copyright — КОРРЕКЦИЯ (верифицировано через официальный API publicrecords.copyright.gov):
  регистраций ЧЕТЫРЕ, а не одна** (внутренние доки заявляют «1 US Copyright»):
  - TXu002114560 — «Global Foresight System» (Banchenko, 27.08.2018 — GFS запротоколирован ещё в 2018!)
  - TXu002116250 — «Body Food System» (08.09.2018)
  - TXu002122428 — «The short divination tarot course for beginners» (23.10.2018 — связан с книгами/TARO)
  - VAu001586295 — картина «Bearer of Souls» (2024; claimant ASRP LLC, контакт info@asrp.art; рег. 04.01.2026)
- **Kazpatent/PCT внешне НЕ верифицируются:** KZ-заявки до гранта не публикуются в открытых реестрах;
  PCT под «Banchenko» в Google Patents нет (нормально при 18-мес. лаге публикации с 2025). Единственный
  источник документации — 7 репо `denisbanchenko` выше → их сохранность критична вдвойне.
- **Юрлицо Florida (Sunbiz L17000209665, сверено с copyright-записью):** members: Banchenko
  (Playa del Carmen, Мексика), Kapustin (Берлин), Ovseannicova (Кишинёв); агент сменён 06.2025.

**Губернанс: знание рассеяно по 3+ аккаунтам (проверено):**
| Аккаунт | Что там | Статус |
|---|---|---|
| `AdvancedScientificResearchProjects` (org) | основной корпус (~165 репо) | канон |
| `denisbanchenko` (личный) | **7 патентных репо** (полный Kazpatent-портфель) | НЕ в org — единая точка отказа |
| `Kapustin2000` (личный) | 8 arcanum12th-репо (не форки, независимые копии, private) | вероятные дубли, НО: личный `arcanum12th-documents` = **213 MB (2024-12)** vs org 37 MB (2026-06) — личная копия в 6× больше и может содержать контент/медиа, которых нет в org-версии. Сверить перед списанием |
⚠️ Задача для памяти: зафиксировать канонический источник по каждому пересечению; личные патентные репо —
зеркалировать/переносить в org (решение владельца).

### 4c. Граф экосистемы как структурная модель памяти (`graph/asrp_kumu.json`)
Проанализирован: **147 типизированных сущностей / 256 типизированных связей, полностью билингвальный**
(label/labelRu, description/descriptionRu), с registry-URL. Таксономия сущностей:
`project`(26) · `channel`(24) · `institution`(21) · `person·external`(11) · `person·team`(10) · `patent`(9) ·
`publication`(8) · `outreach`(8) · `funding-source`(7) · `theory-anchor`(5) · `cluster`(5) · `event`(4) ·
`legal-entity`(3) · `tooling-class`(3) · `accreditation`(2) · `legal-disclosure`(1).
- **Юрлица (с номерами):** ASRP LLC Florida #L17000209665 (filed 2017-10-10, операционная/коммерческая);
  ASRP ТОО ПНИР Казахстан BIN ***REMOVED*** (Байконур, 27.01.2024, ДЕРЖИТ патентный портфель);
  ASRP UK entity (reinstatement в процессе).
- **Использовать этот JSON как seed машиночитаемого слоя памяти:** из него генерируются entity-страницы
  в `maps/` (MOC по кластерам/проектам/людям/патентам) и кросс-линки. Это готовая онтология —
  не изобретать таксономию заново, а переиспользовать типы сущностей графа в frontmatter `type:`.

### 4.4 ВХОДИТ — restricted/ (приватные субмодули, изолировано)
- Договоры (собственные ASRP): `asrp.contracts`, `sub-contracts`
  (партнёрские `*-contract-docs` перенесены в partnerships/ — они шире, чем юр. документы)
- Патенты: `Atlant_Patents`, `patents-reverse-engineering`
  - ⚠️ `kazpatent` (Python) — вероятно тулинг подачи в KZ-патент, не контент. По умолчанию исключить.
- Дампы БД / бэкапы: `documents` (дампы arcanum12th.education + asrp.media + промпты агентов),
  `arcanum12th.education-backup`
  - ⚠️ Прочие бэкапы (`asrp.tech-backup`, `asrp.media-backup`, `asrp.shop-backup-`, `capsule-public-v1.3.0`)
    — уточнить нужность; по умолчанию НЕ включать (это дампы кода/БД, не знание).

### 4.5 НЕ входит — операционный код (websites/apis/bots/tools/SDK)
Все `*-website`, `*-api`, `*-api-graphql`, `*-core`, `*-cli`, `*-bot`, `*-mcp`, `*-mobile`, `*-admin-web`,
`*-author-web`, `*-studio`, движки и инструменты. В частности:
`asrp.tech-api`, `asrp.science-api`, `asrp.science-api-graphql`, `asrp.media-api`, `asrp.market-api`,
`arcanum12th-api`, `crossref-service`, `email-service`, `media-service`, `video-uploader-engine`,
`graphql-schema-watcher`, `services`, `packages`, `editor`, `ai-journalist`, `telegram-tma-boilerplate`,
`asrp-ui-library`, `agent-landing-builder`, `content-orchestrator-cursor`, `content-orchestrator-agentic`,
`ASRP_marketing_engine` (движок, НЕ путать с `ASRP_ecosystem_marketing` — тот входит, см. §4.0),
`lang-agent-core`, `lumus-ai`, `docgen`, `docling`,
`developer-bridge`, `github-sdk`, `presfeed-scrapper`, `pressfeed-scrapper`, `geo-data`, `dev-envs`,
`gfs-model`, `gfs-mcp`, `gfs-api`, `gfs-website`, `gfs-telegram-bot`, `Neuro_Play_SDK`, `asrp.science-llm`,
`agent-project-manager`, `asrp.monitoring`, `woolf`, `moldova`, `OmniVoice-Studio`, `arcanum12th-automation`,
`arcanum12th-core`, `arcanum12th.education` (само приложение), `arcanum12th-telegram-bot`, `12thArcanumBot`,
все `wirebee-*` (кроме contract-docs), все `*-website` (Vue-приложения), `asrp.synchromodel`, `asrp.media`(пусто),
`asrp.partner-telegram-bot`, `asrp.science-telegram-bot`, `crystal-oscillator`, `patents-reverse-engineering`(если код).

### 4.6 НЕ входит — внешние форки (R&D зеркала open-source, `isFork=true`)
Биоакустика/робототехника/аудио: `avex`, `aves`, `NatureLM-audio`, `naturelm-audio-demo`, `birdnet-go`,
`orca_core`, `orcahand_description`, `IsaacLab_team1`, `rwr_system`, `faive_gym_oss`, `drasdic_api`,
`voxaboxen`, `beans-zero`, `BEBE`, `biodenoising`, `biodenoising-datasets`, `srl_il`, `ispa`, `vqace_mpc`,
`biodcase_2025_task1_public`, `fewshot`, `OmniVoice-Studio`, `leaflet_color_markers`.
UAP/hardware-смежные форки (адаптированы под R&D, но НЕ собственное исследование): `JOR_PYMC_V3_1`,
`PLFM_RADAR`, `Sensorized-Soft-Skin`, `Elephant-choruses-context-convergence`.
> Полный набор: все public-репо с `isFork=true` (проверено `gh repo list --visibility public --json isFork`).

### 4.7 НЕ входит — legacy 2017–2018 (архив «Атлант»/СПб)
`geotron`, `geotron_cameras`, `ecology`, `atlant_inception`, `atlant_inception_3D_models`, `atlantida`,
`camerton`, `portal`, `client-application`, `eco`, `cds_adapter`, `get_from_cameras_and_write_loop`,
`monitor_for_simicon`, `the_engine_of_sites_on_the_clojur`, `gos_tech_nadzor`, `restaurants`,
`Smart_city_of_St_Petersburg`, `asrpukatlant`, `photo_video_fixation`, `photo_video_fixation_new`,
`EISLO_ANDROID_APP`, `leaflet_color_markers`.
(⚠️ `Atlant_Patents` — исключение: патенты могут быть ценны, вынесены в restricted/patents/.)

---
