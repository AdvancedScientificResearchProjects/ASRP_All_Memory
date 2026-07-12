---
title: "Ecosystem Relations Mapping — 5 Private Study Hubs (2026-07-11)"
title_ru: "Карта экосистемных связей — 5 приватных study-хабов (2026-07-11)"
type: moc
lang: ru
status: verified
related: ["[[rnd]]", "[[fbhfs-patent]]", "[[gfs]]", "[[gms]]", "[[inspira-x]]", "[[asrp-drift]]"]
updated: 2026-07-11
---

# Ecosystem Relations Mapping — 2026-07-11

Investigation-слой (Trust Order: work-log/investigations, НЕ канон). Снимок работы по задаче
«насытить публичные study-хабы кросс-экосистемным контекстом» (СМИ, лекции, соседние исследования),
**сохранив саму взаимосвязь** как investigable-артефакт — не просто ссылку.

**Метод (map→verify на хаб):** агент читает вычекнутые локально файлы хаба + кандидатов на связь
(без сети, без submodule-init), классифицирует связь по глубине (структурная / тематическая / промо),
даёт investigate-later вопрос. Второй адверсариальный агент перепроверяет каждую цитату против
первоисточника с задачей ОПРОВЕРГНУТЬ, не подтвердить — ловит переоценку, неверную атрибуцию,
фабрикацию ID. Итог — только то, что выжило верификацию.

**Целевое место назначения (по решению владельца):** `analysis/ecosystem-relations.md` в
hub-level каждого приватного study-репо — этот файл лишь **рабочий снимок процесса** в памяти;
финальный контент ещё предстоит перенести в сами хабы после отдельного решения владельца о заливке.

Статус хабов: все 6 study-репо (GFS, GMS, Inspira-X, Banchenko Dream Research, ASRP.drift,
Hyperbolic Field Platform) сейчас **PRIVATE** — насыщаем пока приватны. 5 из 6 выверены здесь;
**Hyperbolic Field Platform verify выполняется отдельно** (не входит в этот снимок).

---

## 1. Global Forecasting System (GFS)

3 трека: `methodology-papers/` · `product-and-build/` · `dream-biosensor-pipeline/`.

### Структурные
- **«How AI Helps to Study Lucid Dreaming»** (tproger.ru, 2023-06-16, `external-unverified`) —
  единственное внешнее описание реально работающей архитектуры (CTO Kapustin): Pinecone similar-dreams +
  Elasticsearch + OpenAI/ChatGPT-3.5 + microservices API. **Правка верификации:** Pinecone, НЕ FAISS;
  текст про similar-dreams/анализ снов, **без forecasting-контента** → прекурсор только подсистемы
  similar-dreams+LLM, не всего 5-pass pipeline. «За 2 года до product-page» — не подтверждено локально
  (product-page snapshot — пустой стаб). → `product-and-build/analysis/MASTER_product.md`.
- **GMS (sibling study)** — containment, verbatim в источнике: GMS = субстрат/маркетплейс, GFS =
  forecasting-слой поверх. Общий whitepaper/патентодержатель. Убери GMS — исчезает субстрат Трека 3.
- **Banchenko-Market paper** (DOI 10.55186/2413046X_2023_8_8_414) — первоисточник экономики Трека 3.
  **Правка:** цитируемый файл — вторичный обзор (Budanova), первоисточник = сам DOI-paper; НЕ путать с
  Kapusta.money (rating-субстрат = механизм GFS-патента) — смежные, не один механизм.

### Тематические
- **«Экономика сновидений»** (АиФ, 2024-06-10) — полная лей-артикуляция тезиса; 7-персон dream-sync,
  Body Food System, B2G/dual-use подтверждены verbatim. Промо, нефальсифицируемые claims
  («какао +90%» — анти-паттерн, который Pass-5 verification должен ловить).
- **Курсы Lucid Dreams/Extrasensory** — воронка данных-поставщиков. **Правка:** «все 3 курса в Body Food
  System» — ЛОЖНО, Breathing Practices карточка её не упоминает (2 из 3, не 3 из 3).
- **«Goods & Services on LD Market» + «What Motivates the Wealthy»** — redundant с Banchenko-Market/Экономикой снов.

### Понижено верификацией
- **«The Banchenko Algorithm»** (LD-induction) — было: структурная-input → **тематическая**. Дневник снов
  реален (item 6 протокола), но «= Pass-1 input» — неподтверждённая инференция.
- **🔴 Галлюцинация первого прохода:** «RG 370913525» — **сфабрикован**, 0 вхождений в `sources/`.
  Реальный id метода — DOI 10.15761/JBN.1000134.

### Отброшено (верно)
2× 1prime.ru/РИА финликбезы — Банченко упомянут как generic-эксперт, ноль слов про сны/forecast.

---

## 2. Global Mental System (GMS)

Плоский хаб (meta-cluster, не track-hub): `analysis/{MASTER_gms-ecosystem, asrp-exchange-product,
gms-whitepaper-elements}.md`.

### Структурные (5) — 0 связей убито в этом хабе
- **GFS (backbone)** — общий whitepaper, общий патентодержатель, verbatim. Без правок.
- **Arcanum12th (data-in)** — «bio-data → GMS analytic layer», задокументировано. **Правка:**
  детализация «генетика/EEG» не в GMS-файлах — источник `ecosystem-map/README.md:102`, переприписать цитату.
- **ASRP.exchange** — «product face of GMS», verbatim. Без правок.
- **ASRP.art** — Mental-Object data-in, verbatim data-flow. **Флаг:** несведённый номер патента —
  медиа-док «№327274» vs реестр «KZ 2025/0592.1 + PCT 412362», TO VERIFY у владельца.
- **Ecosystem-map GMS Meta-Cluster section** (`README.md:157-169`) — лучшее единое архитектурное описание.

### Понижено верификацией
- **Kapusta.money** — структурная роль сохранена, но: (1) цитата переприписана на `ecosystem-map/README.md`
  (MASTER_gms-ecosystem.md вообще НЕ упоминает Kapusta), (2) **«работает на QRL» вычеркнуто** —
  неподтверждённый claim, файлы лишь перечисляют рядом, не утверждая рабочую связь.
- **Rebis** — было структурная/тематическая → **только тематическая**. Реальный partner-credit, но
  отсутствует в собственной архитектуре GMS. **Правка:** NeuroSputnik/HyperCortex — отдельная компания
  того же фаундера (Bernadotte), не продукт Rebis.

### 🔴 Побочные canon-флаги (не про GMS-связи конкретно, эскалировать владельцу)
1. **Два разных «companion OSF DOI»** для одного whitepaper: `10.17605/OSF.IO/P9KHU` (study-файлы) vs
   `10.31219/osf.io/yq5wt` (канонический `materials/identifiers.md`). Реестр сам документирует, что первый
   ранее был ошибочно приписан как DOI статьи. Офлайн неразрешимо — нужна сверка с журналом/OSF.
2. Несведённые номера патента ASRP.art (см. выше).
3. Пропущен соавтор whitepaper'а Vlada Bilovodenko в «команде» (реально 7 авторов, не 6).

---

## 3. Inspira-X

2 трека: `product-and-hardware/` · `clinical-validation/`. **Самый чистый прогон из 6** — map сам
отсеял 3 нерелевантных кандидата ДО верификации (Breathing Practices course, пресса, медиа-документы —
все три отказа подтверждены как обоснованные, не ленивые).

### Связи (3, все тонкие)
- **ASRP.drift «module of»** — 4 независимых артефакта на стороне drift подтверждают дословно. Но обе
  стороны признают: код/API не опубликованы — связь архитектурная, без инженерной субстанции.
- **DAAT Crystal bundle** — заявлено с собственной стороны Inspira-X, общий DOI. Технический интерфейс
  (использует ли DAAT-протокол каналы Inspira-X) непроверяем — `hyperbolic-daat-crystal` пуст локально.
- **Kazpatent registry** — подтверждает номера патентов (KZ 2025/0914.1 №399693, KZ 2025/1097.1) без
  расхождений цифр.

### Единственный несущий артефакт
DOI клинической валидации **10.66082/asrp-2026-001** — к нему сходятся обе содержательные связи.
Абсент контента (abstract/sample-size/results) подтверждён как реальный, задокументированный дважды
с explicit «do NOT fabricate», не недосмотр.

### Sourcing-неточности (не фабрикации)
Цитата «нет независимого упоминания в прессе» — источник SPEC.md, не README.md (неверная атрибуция).

---

## 4. Banchenko Dream Research

Track-hub: `lucid-dreaming-induction/` · `dream-synchronization/` (primary) · `banchenko-market-economics/`
(status: partial). Хаб позиционирует себя как **методологический базовый слой** под GFS/GMS — подтверждено:
GFS не имеет своего `raw/`, явно ссылается сюда как на первоисточник.

### Связи (6, все выжили с уточнениями)
- **Пресса о dream-sync** (2024-01-18) — контентно точна (OSF `mgpxn`, ×2.5, −33% LD-count, критика
  peer-review), но издатель не подтверждён (`status: not-found`).
- **«Blockchain, NFTs...Banchenko Market»** → Track 3, тот же DOI/таксономия. Приукрашивания (рынок
  подушек, чаи) подтверждены как реально отсутствующие в MASTER — чистый промо-довесок.
- **«The Banchenko Algorithm»** → Track 1, пересечение протокола реально, но НЕ дословное (расходятся детали).
- **Курс Arcanum12th Lucid Dreams** — тематическая/промо, НЕ протокол. **Правка:** «Body Food System =
  GFS-концепт» — НЕ подтверждено НИГДЕ в источниках (grep всего `sources/` = 0 хитов вне курс-карточки).
- **GFS ecosystem-links.md** цитирует тот же DOI Banchenko-Market — легитимная реестровая cross-ссылка.
- **«You have — match!»** — одна verbatim-цитата Банченко подтверждает методологию Track 2.

### 🔴 Главная находка — реальная naming-коллизия «Banchenko-Market»
Термин называет ДВЕ РАЗНЫЕ вещи: (1) здесь — NFT-funding модель, DOI 10.55186/2413046X_2023_8_8_414;
(2) в GMS whitepaper — маркетплейс токенизированных состояний сознания (EEG/MEG/fMRI/fNIRS → QRL →
«Kapusta»), DOI 10.33140/JIBF.03.01.03. **Верификация повышенной строгости подтвердила:** grep DOI по
GMS = 0 хитов (никогда не пересекаются), но grep лейбла «Banchenko-Market» нашёл **4 файла в GMS**,
включая заголовок раздела. Не выдумка первого прохода — задокументировано в собственных файлах GMS.
Контекст: хаб уже признаёт аналогичную перегрузку термина «Banchenko-Technology» — паттерн повторного
использования брендинга, не аномалия. **Investigate-later:** нужна explicit disambiguation-заметка в обоих хабах.

---

## 5. ASRP.drift (PlayOne)

Flat study. Владеет напрямую только 2 документами: патент KZ 413554 + 184-стр. BCI-обзор
(RG 396126506, содержание НЕ прочитано — низко висящий плод, PDF уже лежит локально).

### Связи
- **Inspira-X «module of»** — единственная связь с двусторонним подтверждением (5+5 файлов с обеих
  сторон). **Правка:** «независимое подтверждение» переоценено — оба репо написаны одним Fable/worker-
  конвейером из общих data-pack'ов, это cross-consistency внутри одного процесса, не два независимых источника.
- **DAAT Crystal «AI interpretation layer»** — тонкая, но подлинная, ноль элаборации механизма.
- **GFS «fed by drift»** — односторонняя, промо-уровня; grep Kapusta.money/QRL по всему drift = 0 хитов.

### 🟠 Понижено верификацией — важная находка
**«Kapustin Markers Algorithm»** — было: трёхсторонняя амбигьюити авторства → на деле:
1. Авторство НЕ оспаривается (все три хаба согласны: автор Kapustin).
2. Реальная проблема — **асимметрия включения**: только drift заявляет трёхстороннее разделение слоя;
   dream-research и GFS подтверждают только двустороннюю связь между собой, drift не упоминают.
3. **Graph-consistency баг:** каждый хаб чеканит свой node-id для «одной и той же» сущности —
   `tool-kapustin-markers` (dream-research) vs `method-kapustin-markers` (drift) vs отсутствие узла у GFS вообще.

### Отклонённые кандидаты (подтверждено — не лень)
Rebis/бирёзка/NeuroSputnik — 0 хитов в корпусе drift (привязаны к ASRP.art/GMS, не drift).
«PlayOne» как gaming/betting-бренд — 0 хитов; drift последовательно описан как EEG-нейрофидбек, не игра.

### Побочная находка
`metadata.yaml` drift: `visibility: "public" # TO VERIFY` при том, что репо реально приватен (подтверждено
`gh repo list`). Тот же паттерн уже видели у Hyperbolic Platform — стоит сверить visibility во всех 6 хабах разом.

---

## Сквозные паттерны (по всем 5 хабам)

1. **Верификация ловит разное на разных хабах:** от прямых фабрикаций (RG-номер в GFS-цикле) до
   тонких переоценок depth (structural→thematic) до находок уровня канона (naming-коллизии, graph-id
   дубликаты). Ни на одном хабе адверсариальный проход не был формальностью.
2. **0 связей полностью убито ни на одном из 5 хабов** — все map-проходы были добросовестны по существу;
   проблемы — в атрибуции/переоценке глубины, не в выдумывании самих связей.
3. **2 canon-level флага требуют явного решения владельца вне рамок этой карты:**
   OSF DOI-неоднозначность (GMS) и ASRP.art patent-number несостыковка (GMS/ASRP.art).
4. **1 open naming-коллизия требует disambiguation-заметки:** Banchenko-Market (Banchenko Dream ↔ GMS).
5. **1 graph-архитектурная проблема:** дубли node-id для Kapustin Markers Algorithm across 3 репо (drift/GFS/dream-research).
6. **Visibility-метаданные врут минимум в 2 хабах** (Hyperbolic Platform, ASRP.drift) — заявлен «public»,
   реально «private». Рекомендуется отдельная сверка всех 6 разом.

## Следующие шаги (не выполнено, на решение владельца)
- Hyperbolic Field Platform — verify выполняется отдельно, не входит в этот снимок.
- Перенос выверенного контента в `analysis/ecosystem-relations.md` каждого приватного study-репо —
  отдельное решение владельца о заливке.
- Разрешение 2 canon-флагов (OSF DOI, ASRP.art patent number) — нужна сверка с внешним источником.
- Единая сверка visibility-поля во всех 6 хабах.
