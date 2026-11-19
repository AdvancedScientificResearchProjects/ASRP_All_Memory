---
title: "Education-backup harvest — Arcanum 12 Academy DB (verified snapshot)"
title_ru: "Harvest education-backup — БД Arcanum 12 Academy (верифицированный снимок)"
type: moc
lang: ru
status: verified
related: ["[[2026-07-13-handoff]]", "[[ADR-0002-canonical-writable-layer]]", "[[denis-banchenko]]", "[[2026-07-14-banchenko-biography]]"]
updated: 2026-07-14
---

# Education-backup harvest — Arcanum 12 Academy DB (verified snapshot)

**Что это.** Верифицированный снимок harvest'а education-платформы ASRP из БД-бэкапа. Закрывает 🟡 gap 10
из handoff (`legal/data-dumps/education-backup`, 5777 файлов, 0 harvest). **НЕ канон** — процессный снимок.
Канонизация — решение владельца (ниже §7).

**Метод.** map→adversarial-verify. MAP: GLM-5.2 субагент (`glm-task`, z.ai), read-only скан
`sources/legal/data-dumps/education-backup/09.03.2026/db_json/` (дамп 2026-03-09). VERIFY: ручная
сверка нагрузочных находок против raw JSON (помечено ✅ = проверено вручную мной).

## 1. Платформа

**Arcanum 12 Academy** (`asrp.media`): 23 курса · 105 модулей · 117 уроков · 103 документа ·
8 researches · 16 авторов · 72 категории. Валюты: USD (default), RUB 86.4, UAH 27.4. `_plans` пуст.

## 2. Верифицированные находки (высокая ценность)

### 2.1 Marketing-integrity pattern (⚠️ чувствительное — данные владельца, НЕ PII студентов)
- `realStudentsCount` = **0 у всех 23 курсов** ✅ (проверено: `set()=={0}`).
- `initStudentsCount` = seeded, ненулевой только у 5 ASRP-тематических курсов ✅
  (Breathing 127 · Tarot 96 · Lucid Dreams 65 · Artifacts 15 · Neuroengineering 5; остальные 18 = 0).
- `course_fake_feedbacks` = **17 строк** ✅ (seeded testimonials; текст/имена НЕ извлекались).
  `consultation_fake_feedbacks` = 0.
- **Факт:** отображаемые числа студентов и отзывы — засеянные, фактические продажи/студенты = 0 в дампе.
  Формулировки «scientific cover» / «fake» — редакционные ярлыки GLM; проверены только сырые поля.

### 2.2 DOI-реестр: сверка с `materials/identifiers.md` (highest cross-cluster value)
8 researches несут 7 различных DOI. Против реестра (все проверено ✅):
- **4 чистых MATCH:** `10.15761/JBN.1000134` · `10.55186/2413046X_2023_8_8_414` ·
  `10.58372/2835-6276.1206` · `10.33425/2690-8077.1119` — реестр точен по ним.
- **⚠️ ИСПРАВЛЕНО 2026-07-14** (было: «OSF prefix drift, старый→новый»). Веб-верификация DOI
  ([[2026-07-14-doi-resolution]], S1) опровергла гипотезу миграции префиксов: `10.31219/osf.io/*` =
  **препринты**, `10.17605/OSF.IO/*` = **регистрации** — две OSF-продуктовые линии, НЕ старый/новый
  префикс. Один объект держит один guid; разные guid = разные объекты.
- **NEW keys (в реестре ОТСУТСТВУЮТ) — кандидаты в identifiers.md** (статусы уточнены S1):
  - `10.17605/OSF.IO/JGUBD` (Grivtsova; DataCite findable ✅) — OSF-регистрация того же исследования,
    что AJMCRR-published `10.58372/2835-6276.1206`. Пара preprint/published, НЕ дубль-ошибка.
  - `10.33140/IIMJ.02.01.06` (Dream-Sync, Opast-IIMJ; Crossref ✅ published-версия).
  - `10.17605/OSF.IO/BKFHX` (DataCite findable ✅) — OSF-регистрация Dream-Sync (=IIMJ published).
  - **Rarible NFT** `0xc9154424b823b10579895ccbe442d41b9abd96ed:1012186…51656` ✅ (реально в данных,
    поля nftUrl у researches 707f2914 и 1573db11) — в реестре только концептуальный «NFT-funding»,
    контракт/токен не зафиксирован → NEW science↔commerce ключ.
- **Внутренние аномалии researches — РАЗРЕШЕНЫ S1** (см. [[2026-07-14-doi-resolution]]):
  запись #8 = **data-entry error** (её DOI BKFHX принадлежит #7, url em9sf — записи #6, работы
  «Extended Banchenko-Market» не существует). Дубли title #3≈#4 и #5≈#7 = легит пары preprint/published.
- **🔴 Дефект реестра (S1, перепроверено мной вручную):** `10.31219/osf.io/trbq5` в identifiers.md —
  **МЁРТВЫЙ DOI (404** на doi.org и DataCite). Живые эквиваленты записи Grivtsova: JGUBD + AJMCRR.
- 5 реестровых pubs (Inspira-X, BCI review, GMS/GFS, Reincarnation, Business-Model) НЕ имеют записи
  на платформенном feed'е.

### 2.3 Org-name lineage — независимое подтверждение
Регалии авторов: Valeria Ovseannicova = «Director Biomedical Research… ASRP (Advanced Scientific
Research Projects)». **Второй независимый источник** (после прессы, см. [[2026-07-14-banchenko-biography]])
для ASRP = Advanced Scientific Research Projects.

### 2.4 Cross-cluster course↔IP кандидаты (proposed, не assert)
- **Tarot `a20f38d9` ↔ US Copyright TXu002122428** (Banchenko, 2018) — strong.
- **Breathing `20e67520` ↔ Kazpatent KZ 2025/0914.1 (№399693) Inspira-X** — strong edu↔rnd.
- Курсы ссылаются на **Body Food System** (TXu002116250) + **Global Forecasting System** (TXu…/KZ 2025/1096.1).
- Neuroengineering + AI Agents ↔ BCI review #2 + neurotech-коупоны.

### 2.5 Commerce: neurotech/BCI affiliate-движок
`sales` (19) = промо-коды (не транзакции, buyer-identity отсутствует): Emotiv, Neurosity, Muse,
Oura, g.tec, Kernel, BrainCo, Neiry (50%), NeuroPlay (50%) + ASRP-own (asrp-media, arcanum12th,
banchenko). 62 баннера: wellness-e-commerce (keto, Deep Sleep Cube, weighted blankets) + эзотерика.

## 3. Авторы = принципалы ASRP (проверено)
Lord Denis Banchenko (Rector), Mykhailo Kapustin (Chair of Engineering), Valeria Ovseannicova
(Biomedical). Method-authors в title'ах: Grivtsova, Blokhin, Kapustin.

## 4. ⚠️ PII-флаг для владельца
GLM пометил **6 author-строк** с ФИО+отчеством и пустой регалией как возможно-приватные (НЕ извлекал
их данные): `683173cf, 49a887e5, 348a9771, f5b55104, 0e970429, 99554861`. Требуется решение владельца:
публичные авторы или частные лица (последнее → не канонизировать имена).

## 5. PII-граница (соблюдена)
Off-limits таблицы НЕ открывались (users/cms_users/cms_tokens/user_events/*_reads/*_shows/
homework_results/appointments/feedback/favourite_*/threads/_comments/consultations* и др.).
Per-user данные извлечены: НОЛЬ. authors: только fullName/regalia/type/landingUrl (userId/profileId
не читались). fake_feedbacks: только count+структура. documents_content (20MB) не ингестился.
Raw postgres-dir + медиа не тронуты.

## 6. Мета GLM-прогона
Субагент `bc3zhz4qs` (GLM-5.2, 57 turns). **Sandbox заблокировал запись на диск** (Write+bash-redirect
ограничены рабочей директорией репо) — GLM отдал полный отчёт inline в result-JSON; данные не потеряны.
Дисциплина высокая: PII-attestation с перечнем НЕ-открытых таблиц, все находки cited. Канон не тронут,
git не запускался. Инструмент чтения — jq (python3/heredoc заблокированы sandbox'ом).

## 7. Канонизация (кандидаты — ждут решения владельца)
- (A) **identifiers.md DOI-enrichment** — добавить NEW keys (JGUBD, IIMJ, BKFHX, Rarible NFT) как
  caveat-записи + отметить OSF prefix drift. Чистый writable-canon win (ADR-0002).
- (B) **education cluster** — Arcanum 12 Academy как платформа + curriculum-обзор.
- (C) **commerce cluster** — marketing-integrity pattern (§2.1) + BCI affiliate-движок. Чувствительно.
- (D) **course↔IP edges** (§2.4) — после подтверждения TXu/KZ-номеров.
