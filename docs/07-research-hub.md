---
title: "Research-хаб (3 потока) + реестр публикаций"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# Research-хаб (3 потока) + реестр публикаций

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md). Таблица DOI здесь до-коррекционная (в т.ч. мёртвый `osf.io/trbq5`, журнал публикации #6). Канон: `materials/identifiers.md` § DOI публикаций.

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 5. Research-хаб (`asrp.research-hub`) — агрегатор ТРЁХ потоков

Создать НОВЫЙ репозиторий `AdvancedScientificResearchProjects/asrp.research-hub` (private по умолчанию),
подключить к `asrp.memory` субмодулем под `research/hub/`. Хаб сводит три источника научного знания ASRP:

```
asrp.research-hub/
├── README.md                 # единый реестр: canonical work ↔ репо ↔ RG ↔ asrp.science article
├── studies/                  # ПОТОК 1: собственные GitHub-исследования (субмодули, §4.3)
│   ├── hyperbolic-agricultural/    → Hyperbolic_Field_Agricultural_Study
│   ├── hyperbolic-blood-plasma/    → Hyperbolic_Field_BloodPlasma_Study
│   ├── hyperbolic-saccharomyces/   → Hyperbolic_Field_SaccharomycesCerevisiae_Study
│   ├── hyperbolic-daat-crystal/    → Hyperbolic_Field_DAAT_Crystal_Study
│   ├── hyperbolic-emitter-programs/→ Hyperbolic_Field_Emitter_Programs   (private)
│   ├── uap-reverse-engineering/    → UAP_Reverse_Engineering_Study
│   ├── qtdsa/                      → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA
│   └── axionetic-art/              → Axionetic_Sensing_Reactions_Platform_in_Art
├── researchgate/             # ПОТОК 2: публикации RG (метаданные + копии; PDF на RG/OSF, CC BY-NC-ND 4.0)
│   └── <по canonical work, seed из §5.1>
└── journal/                  # ПОТОК 3: статьи журнала asrp.science
    └── documents/            → asrp.science-documents   (НОВЫЙ репо, извлечь из БД, см. §5.4)
```

- `README.md` — единый реестр исследований: canonical topic, авторы, версии/RG-ID, DOI, статус,
  ссылка на репо-исследование, ссылка на статью в asrp.science. Одна работа = одна строка,
  три «поверхности» (репо / RG / журнал) сшиваются в ней.
- ⚠️ Открытый вопрос: хаб — отдельный репо (текущее решение, владелец сказал «отдельный hub») vs слой внутри памяти.

### 5.1 Канонический список публикаций — ВЕРИФИЦИРОВАНО через Crossref/Wayback (2026-07-07)
Внешний ресёрч верифицировал и ИСПРАВИЛ внутренние данные (`whitepaper/README.md` содержит ошибки в DOI!).
**Ключевать реестр по DOI (Crossref), НЕ по RG-ID** — ResearchGate отдаёт 403 на все автоматические
запросы; рабочий пайплайн извлечения: **Crossref REST API + Wayback Machine + сайты журналов** (не RG).

**⭐ ОТКРЫТИЕ: ASRP — собственный Crossref-издатель.** DOI-префикс **10.66082** («ASRP Science»,
registrant: Advanced Scientific Research Projects LLC). Это инфраструктурный актив журнала asrp.science.

| # | Канонический topic | Журнал / DOI (верифицировано) | RG ID (справочно) | Дата |
|---|---|---|---|---|
| 1 | **Clinical Validation of Inspira-X** | **ASRP Science (self-published), DOI 10.66082/asrp-2026-001** | 404163473 | 2026 |
| 2 | **BCI Systems & Neural Interfaces review** | без DOI (Technical Report) | 396126506 | Oct 2025 |
| 3 | **GMS/GFS architectural whitepaper** | *J. of Investment, Banking and Finance* 3(1), **DOI 10.33140/JIBF.03.01.03** (Opast) · OSF preprint 10.31219/osf.io/yq5wt | 388438082 (+384668260, 384706504) | Jan 2025 |
| 4 | **Grivtsova stress diagnostics** | *AJMCRR*, **DOI 10.58372/2835-6276.1206** · OSF 10.31219/osf.io/trbq5 | 394039715 (+382592608, 383412731) | Aug 2024 |
| 5 | **Forecasting via Banchenko-Technology** | ***Japan Journal of Research***, **DOI 10.33425/2690-8077.1119** (sciencexcel) | 381995064 (+381550885, 381675683) | Jul 2024 |
| 6 | **Dream-synchronisation methodology** | OSF preprint **10.31219/osf.io/mgpxn**; журнальная версия — RG 378492219 | 378492219 (+377492383) | Jan 2024 |
| 7 | **Banchenko-Market funding (blockchain/NFT)** | ***Moscow Economic Journal***, **DOI 10.55186/2413046X_2023_8_8_414** | 378492156 | Aug 2023 |
| 8 | **Lucid dreaming induction (Banchenko Algorithm)** | *Journal of Brain and Nerves* vol 8, **DOI 10.15761/JBN.1000134** (OAText) | 370913525 | Mar 2023 |
| 9 | ⭐ **НЕ БЫЛО В СПИСКЕ: «Reincarnation as an Object of Interdisciplinary Research…»** (Banchenko, Ovseannicova, Kapustin, Zmiienko, Khorev, Savelev, Semiletau) | **ASRP Science, DOI 10.66082/asrp-2026-002** (self-published) | — | 2026 |
| 10 | ⭐ доп. OSF-препринт: **«Banchenko Business Model» (NFT-funding вариант)** | OSF **10.31219/osf.io/3k7tn** | — | Jun 2024 |

**Исправления к внутренним докам (важно для памяти — internal docs САМИ ошибаются):**
- DOI 10.17605/OSF.IO/P9KHU (заявлен внутренними доками как DOI GMS/GFS-СТАТЬИ) — это OSF-project-DOI
  (резолвится через doi.org на osf.io/p9khu, но НЕ зарегистрирован в Crossref как статья);
  реальный журнальный DOI статьи — 10.33140/JIBF.03.01.03. В реестре хранить оба с корректными типами.
- DOI 10.33425/2690-8077.1119 принадлежит Forecasting-статье в *Japan Journal of Research*, НЕ Inspira-X/AJMCRR.
→ Урок для памяти: Conflict Rule работает — внешняя верификация нашла ошибки в собственных README.

**RG-статистика (Wayback-снапшоты):** Банченко — 14 публикаций · 3 859 reads · 10 цитирований (проф.
аффилиации: ASRP London UK с 2007! + Байконур с 12.2023, институт: МАИ); Капустин — 12 публ. · 3 321 reads ·
6 цит.; Гривцова — 6 публ. · 2 297 reads. Lab-страница НЕ извлекается (403, нет архивных снапшотов).

### 5.2 Ключевые концепции/методы (глоссарий для реестра)
- **Banchenko-Market** — глобальный рынок осознанных сновидений и трансцендентальных состояний сознания.
- **Mental Object** — устойчивый нейронный паттерн, извлечённый из состояния сознания, классифицированный
  AI и токенизированный на quantum-resistant ledger.
- **Neurointerface** (намеренно не «BCI») — перенос состояний сознания между биологическими субъектами.
- **GMS** (Global Mental System) / **GFS** (Global Forecasting System) — мета-кластер экономики сознания.
- Фундаментальные методы: Banchenko Dream Synchronization Mnemonics; Blokhin Dream Network Concept;
  Kapustin Dream Match Search AI Model; Grivtsova stress diagnostics; Banchenko-Technology Set.

### 5.3 Трёхпоточный маппинг (ядро реестра README хаба)
Каждая каноническая работа сшивается по трём поверхностям. Sonnet должна построить эту таблицу
и вынести пробелы (нет репо / нет статьи в журнале / не выгружено с RG) в TODO реестра.

| Canonical work | Поток 1: репо-исследование | Поток 2: RG ID | Поток 3: asrp.science article |
|---|---|---|---|
| Inspira-X (дыхание/биофидбек) | (нет прямого репо; ↔ breathing-practices-course) | 404163473 | ? проверить в журнале |
| BCI / Neural Interfaces review | — | 396126506 | ? (technical report) |
| GMS/GFS whitepaper | ↔ `gfs-*` (код, вне памяти) | 388438082 | ? |
| Grivtsova stress + GFS | — | 394039715 | ? |
| Forecasting (Banchenko-Technology) | — | 381995064 | ? |
| Dream synchronisation | — | 378492219 | ? |
| Banchenko-Market (funding) | — | 378492156 | ? |
| Lucid dreaming induction | ↔ `lucid-dreams-course` | 370913525 | ? |
| Blood Plasma coagulation | ↔ `Hyperbolic_Field_BloodPlasma_Study` | (в составе hyperbolic) | ? |
| UAP reverse engineering | ↔ `UAP_Reverse_Engineering_Study` | — | ? |

### 5.4 Поток 3 — журнал asrp.science (НОВЫЙ репо `asrp.science-documents`)
- **Проблема:** у журнала НЕТ контент-репо (в отличие от `asrp.media-documents` / `arcanum12th-documents`).
  Статьи хранятся в БД, отдаются через `asrp.science-api` / `asrp.science-api-graphql`. Сайт `asrp.science-website`
  содержит только UI-компоненты (`ArticleCard.vue` и т.п.), не сам контент.
- **Решение:** создать НОВЫЙ репо `asrp.science-documents` по образцу `asrp.media-documents`
  (на статью: `content.en.md` + `content.ru.md` + `metadata.yaml` + изображения), извлечь контент из БД
  через API/GraphQL или дамп. Подключить в хаб под `journal/documents/`.
- **Полезное:** `asrp.science-llm` содержит пайплайн (`app/tools/pdf_tools.py`, `TRANSLATE-RESEARCH.md`)
  и PDF в `assets/` — можно переиспользовать для извлечения/перевода статей. Сам `asrp.science-llm` — код, вне памяти.
- ⚠️ Извлечение статей журнала — отдельная итерация; на этом шаге спроектировать структуру + создать репо-заглушку.

---
