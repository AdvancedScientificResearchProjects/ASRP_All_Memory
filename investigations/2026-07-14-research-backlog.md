---
title: "Research backlog + model-routing + ready-to-run prompts"
title_ru: "Research-бэклог + маршрутизация моделей + готовые промпты"
type: moc
lang: ru
status: draft
related: ["[[2026-07-13-handoff]]", "[[2026-07-14-education-backup-harvest]]", "[[2026-07-14-doi-resolution]]", "[[2026-07-14-cortical-labs-verification]]", "[[2026-07-14-presentations-docdump-harvest]]", "[[ADR-0002-canonical-writable-layer]]"]
updated: 2026-07-14
---

# Research backlog + model-routing + ready-to-run prompts

**Цель.** Собрать всю оставшуюся инфу по хабу через параллельный research (GLM + Sonnet/Haiku/Opus),
верифицировать, и лишь финальным шагом распихать по хабам/канону. Этот файл = мастер-план: (1) инвентарь
пулов, (2) маршрутизация моделей, (3) приоритезированный бэклог, (4) **готовые-к-запуску промпты** для
GLM-задач (копировать в scratch-файл и запускать после сброса лимитов).

**Метод (неизменный):** map→adversarial-verify. Движок делает MAP (harvest, cite-everything), я делаю
VERIFY (ручная сверка file:line/web), затем канонизация — решение владельца. Investigations = НЕ канон.

---

## 1. Инвентарь пулов (что есть, статус harvest)

| Пул | Файлов | Статус | Приоритет |
|---|---|---|---|
| `legal/contracts/asrp` | 97 | ⛔ untapped — РЕАЛЬНЫЕ B2B-сделки (.tex читаемы) | 🔴 высший |
| `website-content/{tech,arcanum12th,media,science}` | 96 | ⛔ untapped — публичный сайт = **live source** | 🔴 высший |
| `legal/corporate` | 14 | ⛔ untapped — copyrights TXu/VAu + entities + ROR + license (canon-grade IDs) | 🔴 высший |
| `partnerships-hub` | 5 | ⛔ untapped — WireBee + Osnova (реальные партнёрства) | 🟠 высокий |
| `courses-hub` | 17 | ⛔ untapped — курс-реестр (≠ education-backup DB) | 🟠 высокий |
| `legal/patents-hub` | 4 | ◐ частично — atlant + kazpatent | 🟠 высокий |
| `knowledge/arcanum12th-documents` | 1340 | ◐ handoff «65/65», но 1340 файлов — недо-harvest | 🟡 средний |
| `knowledge/media-documents` | 166 | ◐ handoff «29/29», 166 файлов | 🟡 средний |
| `ecosystem-map` (kumu.json) | 30 | ◐ assessed, не мигрирован (4 upstream-бага) | 🟡 средний |
| research-hub / press / education-backup / data-dumps/documents / presentations | — | ✅ harvested (handoff + сессия 2026-07-14) | — |
| `knowledge/{av-archive,books,brand}`, `legal/grants`, `website-content/science` | 1 each | ◐ стабы (1 файл) | 🟢 низкий |

---

## 2. Маршрутизация моделей (какую модель под что)

Инвентарь: **1× GLM-5** (glm-5.2) · **2× GLM-4.7** · Sonnet/Haiku/Opus (мои субагенты, model-override).

| Движок | Сильная сторона | Роль в проекте | Как запустить |
|---|---|---|---|
| **GLM-5** (1) | Сложный offline harvest + нюанс-извлечение + синтез | Тяжёлые/нюансные пулы: contracts, kumu-diff, cross-surface синтез | `glm-task`, дефолт-маппинг `SONNET→glm-5.2` |
| **GLM-4.7** (2) | Bulk mechanical scan, параллель | Механические harvest'ы: website-домены, courses-hub, doc re-harvest | `glm-task` c override `ANTHROPIC_DEFAULT_SONNET_MODEL=glm-4.7` |
| **Sonnet** (мой) | Web + рассуждение + adversarial-verify | Всё, что нужен web: Kazpatent, copyright.gov, Sunbiz/Companies House, Crossref, внешние entity | `Agent subagent_type=general-purpose` |
| **Haiku** (мой) | Быстрое дешёвое механическое извлечение, высокая параллель | Инвентари, извлечение ID, count/diff, title_ru-бэкфилл | `Agent … model=haiku` |
| **Opus** (я) | Финальный синтез, самый трудный verify, канон-решения | Верификация нагрузочного, канонизация, kumu-prereq fix | main loop |

**Правило параллели GLM:** одновременно ≤ 3 GLM-процесса (1×GLM-5 + 2×GLM-4.7). Web-задачи (Sonnet)
идут независимо от лимита GLM — их можно гонять всегда.
**PII/секреты (неизменно):** contracts/corporate несут PII контрагентов + финусловия. Harvest извлекает
СТРУКТУРУ/тарифы/scope, НЕ персональные данные подписантов. Секреты/токены — НИКОГДА. Студенческие PII — НИКОГДА.

---

## 3. Приоритезированный бэклог (по волнам)

### 🔴 WAVE 1 — untapped high-value (GLM harvest, offline) — запускать первой пачкой (3 GLM параллельно)
- **T1 · legal/contracts/asrp** → **GLM-5** (нюанс+PII). Реальные сделки: тарифы, profit-projection, tech-scope, схемы, структура annex'ов. Commerce ground-truth. [промпт §4.T1]
- **T2 · website-content** → **GLM-4.7 #1**. Публичный сайт (about/team/patents/researches/projects/transparency/chronology/patrons + arcanum catalog), 4 домена, EN/RU+metadata. Live-source reconciliation. [§4.T2]
- **T3 · courses-hub + partnerships-hub** → **GLM-4.7 #2**. Курс-реестр + WireBee/Osnova. [§4.T3]

### 🔴 WAVE 2 — web verification (Sonnet, независимо от GLM-лимита) — можно уже сейчас
- **T4 · Copyright verification** → Sonnet. Проверить TXu002114560/002116250/002122428 + VAu001586295 через copyright.gov API (не SPA). Закрыть «НЕ ПРОВЕРЕНО». [§4.T4]
- **T5 · FBHFS KZ 2025/1095.1 exam-status** → Sonnet. Kazpatent-портал + №327274/380648/399693. Разрешить 🔴 handoff gap 2. [§4.T5]
- **T6 · Legal-entity verification** → Sonnet. asrp-llc-florida (Sunbiz), ТОО ПНИР (BIN ***REMOVED***), asrp-uk (Companies House, помечен DISSOLVED), ROR. [§4.T6]

### 🟠 WAVE 3 — re-harvest / deepen (GLM-4.7 / Haiku)
- **T7 · arcanum12th-documents deep** → GLM-4.7. 1340 файлов vs handoff 65 — недо-harvest content-корпуса. [§4.T7]
- **T8 · media-documents re-check** → Haiku. 166 vs 29 — что пропущено. [§4.T8]
- **T9 · kumu deep-diff** → GLM-5 или Sonnet. kumu.json vs seed vs entity-страницы vs canon — точный diff (prereq kumu-migration, 4 upstream-бага). [§4.T9]

### 🟠 WAVE 4 — cross-cutting synthesis (Sonnet/Opus, после Wave 1-3)
- **T10 · Commerce-reality синтез.** Свести 3 поверхности: реальные contracts (T1) vs pitch-деки («hypotheses») vs education-платформа (seeded). Одна связная commerce-линия.
- **T11 · Master ID-reconciliation.** Все DOI/патенты/copyrights/BIN/NFT из всех пулов → единый identifiers-кандидат-лист (feeds identifiers.md), с dedup + verify-статусом.
- **T12 · Person-entity биографии.** Kapustin, Ovseannikova, Blokhin, Grivtsova (как Banchenko) из press+decks+corporate.

### 🟡 Standing gaps (канон/инженерия, НЕ research — мои/владельца)
- Канон-правки от сессии 2026-07-14: 🔴 dead DOI `trbq5` fix · new IDs · commerce.md Cortical downgrade · patent lineage №327274→380648 · BIN. [решения владельца]
- kumu-prerequisites: 4 бага в `build_blueprint.py` (Opus/я, после T9).
- 2 hub-drafts к созданию (hyperbolic-daat-crystal, axionetic-art) · 2 dropped materials restore.
- title_ru backfill (34 entities) — Haiku/kumu-migration.
- PII-ruling: ~7 possibly-private authors (education-backup + docdump) — решение владельца.

---

## 4. Готовые-к-запуску промпты (GLM: копировать в scratch → `glm-task`)

> Общий префикс для ВСЕХ GLM-задач (sandbox-урок): _«Не пытайся писать файл — sandbox блокирует запись.
> Верни ПОЛНЫЙ отчёт как финальное stdout-сообщение. Цитируй каждый факт: file:line + короткая цитата
> (<15 слов). Без цитаты = отбрасывается. Не редактируй файлы, не запускай git.»_

### §4.T1 — legal/contracts/asrp (GLM-5)
```
[префикс выше]
Пул: /Users/.../asrp.memory/sources/legal/contracts/asrp/ — РЕАЛЬНЫЕ B2B-контракты ASRP.
.tex-файлы читаемы (LaTeX-исходники рядом с .pdf). Сделки: deals/{papas-greens, organic-protect,
eco-walnuts, budanova-hair} + deals/_profit-projection + schemes.
ЦЕЛЬ (commerce ground-truth): по КАЖДОЙ сделке извлечь из .tex: (1) тип услуги/scope (annex tech-spec),
(2) тарифы/суммы/валюту (99-appendix tariff, profit-projection), (3) структуру документов (offer→
acceptance→contract→annexes NDA/DPA), (4) даты, (5) отрасль контрагента (agri/cosmetics и т.п.).
СВОДКА: суммарная выручка/pipeline по всем сделкам; модель монетизации (что ASRP реально продаёт).
⚠️ PII-ГРАНИЦА: НЕ извлекай ФИО подписантов, подписи, персональные адреса/телефоны/паспорта/банк-реквизиты
контрагентов. Названия компаний-контрагентов = OK (бизнес-факт). Суммы/тарифы = OK. Если встречен персональный
идентификатор — «PII encountered, not extracted» + файл.
ВЫВОД: таблица сделок (сделка|scope|сумма|валюта|дата|отрасль|цитата) + сводка монетизации + cross-cluster
(связь с partnerships-hub WireBee/Osnova, с commerce.md). 10-строчное summary сверху.
```

### §4.T2 — website-content (GLM-4.7 #1)
```
[префикс выше]
Пул: /Users/.../asrp.memory/sources/website-content/ — 4 домена: tech/, arcanum12th/, media/, science/.
Это ПУБЛИЧНЫЙ САЙТ ASRP (live source, высший tier Trust Order). Страницы: pages/{about,team,patents,
researches,projects,transparency,patrons,chronology,landing}/content.{en,ru}.md + metadata.yaml; arcanum
catalog/*/card.{en,ru}.md.
ЦЕЛЬ (reconciliation): извлечь что ASRP ЗАЯВЛЯЕТ ПУБЛИЧНО по каждой странице — team (кто в команде + роли),
patents (какие патенты/номера публично названы), researches (какие исследования/DOI), projects (проекты),
transparency (заявления о прозрачности), chronology (таймлайн с датами), patrons (спонсоры/патроны).
Всё verbatim + cite. Отдельно: КОНФЛИКТЫ/РАСХОЖДЕНИЯ между EN и RU версиями одной страницы.
ВЫВОД: по каждой странице — ключевые публичные claim'ы (cite) + EN/RU-расхождения + список названных
внешних ID (патенты/DOI/BIN/люди/компании) для сверки с каноном. 10-строчное summary.
```

### §4.T3 — courses-hub + partnerships-hub (GLM-4.7 #2)
```
[префикс выше]
Пулы: /Users/.../sources/courses-hub/ (courses/*) и /Users/.../sources/partnerships-hub/
(partnerships/{wirebee,osnova}/contract-docs + wirebee/memory).
ЦЕЛЬ-А (courses-hub): реестр курсов ASRP — по каждому: название, описание, статус, связь с
education-backup DB (23 курса) и website catalog. Что это за слой, чем отличается.
ЦЕЛЬ-Б (partnerships-hub): WireBee + Osnova — тип партнёрства, scope, статус, документы. Это РЕАЛЬНЫЕ
партнёрства (контраст с unbacked Cortical Labs). wirebee/memory — прочитать заметки.
⚠️ PII: названия компаний OK; ФИО/контакты подписантов — не извлекать.
ВЫВОД: курс-реестр таблицей + partnerships таблицей + cross-links (courses↔education-backup↔website;
partnerships↔commerce.md↔contracts). 10-строчное summary.
```

### §4.T7 — arcanum12th-documents deep (GLM-4.7)
```
[префикс выше]
Пул: /Users/.../sources/knowledge/arcanum12th-documents/ (1340 файлов; прошлый harvest покрыл ~65).
ЦЕЛЬ: инвентаризовать РЕАЛЬНЫЙ объём — сколько документов, темы, форматы; выделить контент, несущий
scientific/patent/DOI claims или названных реальных людей/институты. Сначала Glob/структура, потом
sample по темам (НЕ читать всё). Что нового vs уже заharvest'ленного (media-documents/education-backup).
⚠️ PII студентов — НИКОГДА.
ВЫВОД: карта корпуса (темы+объёмы+представительные тайтлы) + claim-bearing доки + новые внешние ID.
```

### §4.T9 — kumu deep-diff (GLM-5 или Sonnet)
```
[префикс выше]
Файлы: /Users/.../sources/ecosystem-map/graph/asrp_kumu.json (РЕАЛЬНЫЙ upstream-граф) + build_blueprint.py;
/Users/.../asrp.memory/ECOSYSTEM_GRAPH_SEED.md (расплющенная копия); /Users/.../maps/entities/*.md (генерятся).
ЦЕЛЬ: точный DIFF трёх слоёв. (1) Что есть в kumu, но НЕТ в seed/entities (descriptionRu, labelRu, status,
url, registry, jurisdiction — по отчётам их 147/144/52/29). (2) Подтвердить/опровергнуть 4 upstream-бага из
handoff: saccharomyces group-2, OSF-DOI, fabricated-RG, patent-count «8» — найти их в build_blueprint.py
(cite line). (3) Список полей, которые kumu-migration добавит бесплатно.
ВЫВОД: diff-таблица + локализация 4 багов (file:line) + оценка выигрыша миграции. НИЧЕГО не мигрировать.
```

### Sonnet-задачи (T4/T5/T6/T8) — запускаю я, промпты держу отдельно при запуске (web-enabled, вне GLM-лимита).
Краткие scope'ы — см. §3 Wave 2/3. Полные промпты сформирую при запуске (нужен свежий web-контекст).

---

## 5. Порядок запуска (рекомендация)
1. **Сейчас (GLM в лимите):** запустить Sonnet Wave 2 (T4 copyright, T5 Kazpatent, T6 entities) — они вне GLM-лимита.
2. **После сброса GLM (21:14):** пачка 1 = T1(GLM-5) ‖ T2(GLM-4.7) ‖ T3(GLM-4.7).
3. **Пачка 2:** T7(GLM-4.7) ‖ T9(GLM-5) ‖ T8(Haiku, мой).
4. **После harvest'ов:** Wave 4 синтез (T10/T11/T12), затем канонизация с владельцем.
```
Каждый отчёт → я adversarial-verify (file:line/web) → investigation-snapshot → канон-кандидаты владельцу.
```

---

## 6. TRACK B — системные улучшения памяти (не контент, а «оседлать» инфраструктуру)

За сессию 2026-07-14 вскрылись 6 структурных дефектов самой памяти (evidence — в этой сессии, не общие советы).
Это то, без чего research-волны оседают мёртвым грузом.

- **M1 · Дешёвый ingest (THE bottleneck).** Проблема: 6 investigation-снапшотов с верифицированными фактами →
  0 фактов в каноне. Стоимость ingest структурно высока → цикл кровообращения разорван. Задача: одна
  операция «применить находку X → нужный реестр `materials/` + строка в `log.md`». = ADR-0002 Phase 2.
  Движок: Opus/я + skill. **Блокер ценности всего остального.**
  ✅ **ПОСТРОЕН 2026-07-14** (по аппруву владельца; дизайн — GLM judge-panel `2026-07-14-m1-cheap-ingest-design`):
  skill `.claude/skills/ingest/SKILL.md` (finding-record → routing → IN_CANON? → canon-ready patch → ритуал) +
  `lint.py` (f) advisory «один дом» (0 ⚠️ review на текущем каноне) + указатель в AGENTS.md. lint-f режим =
  advisory (по решению владельца). Опционально позже: applier-скрипт (`scripts/apply-patch.py`) + hard-gate
  (нужен owned-id маркер). Пилот-drain найденных находок — следующая сессия через этот skill.
- **M2 · Свежесть верификации.** Проблема: copyrights помечены «НЕ ПРОВЕРЕНО (2026-07-09)» и не тронуты;
  DOI `trbq5` тихо умер; claims протухают. Задача: поле `last_verified` + еженедельный cron-верификатор
  (Crossref/Sunbiz/Kazpatent/copyright.gov) на `bump-submodules.yml` + авто-issue «просрочено N / мёртвых M».
  Движок: Sonnet-верификатор + cron. = ADR-0002 Phase 2.
  ✅ **M2-SEED ПОСТРОЕН 2026-07-14:** `scripts/verify-freshness.py` — read-only (НЕ мутирует канон,
  уважает «M1 раньше M2»), stdlib+curl (CI-ready, exit-1 на НОВЫЙ dead). Прогон 2026-07-14: 21 ID live
  (copyrights via PDF-endpoint / ORCID / ROR / DOI), `trbq5` → KNOWN-DEAD allowlist. 🆕 **Находка о самом
  верификаторе:** DataCite JSON-API даёт **false-dead на OSF-preprint-DOI** (`10.31219/*`) — 3 живых DOI
  (yq5wt/mgpxn/3k7tn) он звал мёртвыми; авторитетен **doi.org-резолвер** (302=жив/404=мёртв), на него и
  переведены все DOI-проверки. ⏳ ОСТАЛОСЬ (opt-in владельца): cron-обвязка (`freshness.yml` или extend
  `bump-submodules.yml`) + `last_verified`-запись (нужен write-path M1). CI-обвязку САМ не добавляю —
  standing-config, решение владельца.
- **M3 · Политика sensitive-verified.** Проблема: `memory-policy.md` покрывает PII/секреты, но не
  собственные чувствительные бизнес-факты ASRP (seeded-метрики, unbacked revenue, реальные контракты).
  Задача: раздел «sensitive-verified» — фиксировать нейтрально (сырые поля+цитата), тег, факт≠интерпретация.
  Движок: я + владелец.
- **M4 · Claims-ledger.** Проблема: ASRP звучит по-разному на поверхностях (деки/платформа/сайт/контракты);
  расхождения (сайт «2025» vs commerce «Q2 2026») не отслеживаются. Задача: `materials/claims-ledger.md` —
  claim → поверхности → verify-статус → противоречия. Структурирует Wave-4 (T10/T11). Движок: Sonnet+я.
- **M5 · Навигация без дрейфа.** Проблема: index/llms не регенерятся (6 investigations вне каталога);
  ручной coverage врёт («arcanum 65/65» vs 1340 файлов). Задача: (а) регенерить index/llms;
  (б) машинный harvest-coverage manifest (пул→файлов→дата harvest→%). Движок: Haiku/скрипты.
- **M6 · Зафиксировать research-workflow.** Проблема: паттерн map→adversarial-verify + model-routing живёт
  устно, переизобретается каждую сессию. Задача: ADR-0003 / skill «research-harvest» (метод, роутинг,
  PII-граница, GLM-inline-возврат, критерии приёмки verify). Движок: я.

**Приоритет Track B:** M1 (кровообращение) → M5 (навигация, дёшево) → M6 (закрепить процесс) → M2 (свежесть)
→ M4 (ledger) → M3 (политика). M1 — блокер; остальное усиление.

---

## 7. Master-plan «оседлать память» (стратегическое фазирование)

_Синтез: 2× Fable-планировщика (independently сошлись на «ingest-first») + мой разбор. Все cited файлы/
workflow'ы проверены на существование (не галлюцинация)._

### Концептуальная опора: память смешивает 3 типа истины — их надо разделить
1. **Факт** (внешний ID: DOI/патент/copyright/BIN/сумма) — проверяем против живого реестра → дом `materials/`, ключ по ID, `last_verified`.
2. **Нарратив** (связывающая история) — производное от фактов → `maps/clusters`.
3. **Claim ASRP** (самопубликуемое на деках/сайте/платформе) — это ДАННЫЕ о том, что заявлено, ≠ истина → `materials/claims-ledger.md` (surface-tracking + verify).
«Оседлать» = чисто развести эти слои + построить цикл кровообращения между ними.

### Узкое место (обе Fable + ADR-0002 verbatim): стоимость ingest
Система умеет ПРОИЗВОДИТЬ знание (map→adversarial-verify доказан), но путь записи в `materials/` так
дорог, что рациональное поведение — не писать (ADR-0002: «ноль событий ingest… рациональный ответ на
цену записи»). Freshness/ledger/policy — все ПИШУТ в реестры → строить их до дешёвого write-path =
добавлять производителей в очередь с мёртвым потребителем. **Чинить ingest первым.**
Мост через bottleneck: агенты готовят **canon-ready patch** (точный, ID-keyed, cited, verify-stamped diff);
владелец аппрувит пачкой. Ingest = «approve на готовом диффе», не «владелец пишет прозу».

### Фазы (critical path: Ф1 → Ф2 → Ф4 → Ф5; Ф3 параллельно после Ф1)

- **Ф1 · Открыть write-path** (закрывает M1/M6/M3). (1) ingest-skill «add fact X → нужный реестр + строка
  log.md + provenance file:line», инвариант ADR-0002 enforced в `lint.py`; схему строки расширить сразу
  `last_verified:null` + `sensitivity:` (чтобы Ф2/Ф4 не требовали второй миграции). (2) вынести метод+роутинг
  в `docs/11-research-method.md` (конвенция docs/01-10 уже есть) + ссылка из CLAUDE/AGENTS. (3) правка
  `memory-policy.md`: 3-я категория «sensitive-verified» (`sensitivity: internal`). (4) **pilot drain**:
  залить 6 снапшотов сессии 2026-07-14 в канон. _Done:_ ≥1 ingest на снапшот в git; ingest = 1 команда;
  свежая сессия исполняет метод из docs; policy отвечает «куда идёт seeded-метрика». Движок: Opus+владелец, Haiku (извлечь ingestible-факты).
- **Ф2 · Машинная свежесть + честная навигация** (M2/M5). `last_verified` ставит ТОЛЬКО verifier-скрипт
  (Crossref/copyright.gov/Sunbiz/kazpatent) в CI; `freshness.yml` (или extend `bump-submodules.yml`)
  еженедельно → issue «просрочено/мёртвое» (dead-DOI ловится тут); computed coverage-manifest в `gen-index.py`
  (1340 vs 65 становится видно); baseline-lint. Движок: Haiku/GLM-4.7 (скрипты), Sonnet (judgment), cron.
- **Ф3 · Миграция derived-слоя** (ADR-0002 Phase 1, параллельно). Починить 4 kumu-бага; `gen-entities.py`
  читает `asrp_kumu.json` напрямую (убивает regex-баги, бесплатно title_ru/status); CI drift-check; seed→архив.
  Zero новых circulating-фактов → это structural-debt payoff, режется первым при нехватке ёмкости. Движок: GLM-5/Haiku + Opus.
- **Ф4 · Claims-ledger** (M4, потребляет Ф1-policy). `materials/claims-ledger.md`: claim→surfaces→agreement
  (consistent/divergent/unbacked)→sensitivity→`last_verified`→provenance. Наполнение флотом (см. §8);
  divergent-claims → в Ф2 freshness-issue как «contradictions». Сюда сливаются untapped-пулы В КАНОН, а не в investigations.
- **Ф5 · Замкнуть цикл** (steady state, на еженедельном cron): bump→coverage→harvest-queue(issue) → GLM harvest
  → Sonnet verify → Opus+владелец ingest → verifier stamps freshness → regen index/llms/entities. _Done:_ 2 цикла
  подряд, где каждый verified-снапшот дал ingest, 0 freshness-флагов старше цикла, метод не переобъяснялся.

---

## 8. Agent-division (work-packages, волны, collision-rules)

_Из Fable-P2. Интерфейс-стандарт делает пакеты компонуемыми без переч тения сырых пулов._

**Interface standard — Harvest Report (каждый пакет отдаёт):** HEADER (pkg-id, engine, pools, files-scanned/total)
· FINDINGS TABLE (claim | file:line + <15-слов цитата | confidence | verify-route) · **ID BLOCK** (каждый
DOI/patent/TXu/VAu/BIN/ROR/NFT: `TYPE|VALUE|SOURCE-FILE|STATUS`, машиночитаемо) · GAP BLOCK (skipped + PII-not-extracted)
· HANDOFF (10 строк). **ID BLOCK — жёсткий контракт:** T11 потребляет только его, не сырые пулы.

| Pkg | Задачи | Движок | Зависит | Отдаёт → |
|---|---|---|---|---|
| WP-A | T1 contracts | GLM-5 | — | H, I, Opus |
| WP-B | T2 website | GLM-4.7#1 | — | H, I, D(verify) |
| WP-C | T3 courses+partnerships | GLM-4.7#2 | — | H, I |
| WP-D | T4+T5+T6 web-verify | Sonnet ×3 | — (pass1); ID BLOCKs (pass2) | I, Opus, M2-seed |
| WP-E | T7 arcanum deep (1340) | GLM-4.7 (free slot) | слот после B/C | I, M5 |
| WP-F | T8 media recheck | Haiku | — | Opus, M5 |
| WP-G | T9 kumu diff + 4 бага | GLM-5 (после A) / Sonnet | GLM-5 свободен | Opus, I |
| WP-H | T10 commerce-синтез | Sonnet→Opus | A,B,C (только HANDOFF) | Opus→commerce.md |
| WP-I | T11 ID-reconciliation | Haiku merge→Sonnet→Opus | A,B,D (мин); E,G | Opus→identifiers.md; M4-seed |
| WP-J | T12 4 биографии | GLM-4.7→Sonnet→Opus | свободный слот | Opus→entity |
| WP-M1 | M1 cheap-ingest | Opus design + владелец | — (ДЕЛАТЬ ПЕРВЫМ) | все канон-записи |
| WP-M2..M6 | M2-M6 | см. §6/§7 | Ф-порядок | канон |

### Волны (throughput; GLM ≤3 параллельно; Sonnet вне GLM-лимита)
- **Wave 0 (сейчас):** WP-M1 (ingest, Opus+владелец) ‖ WP-D pass1 (Sonnet web) ‖ WP-F (Haiku). _GLM в лимите — простаивает._
- **Wave 1 (после 21:14, GLM saturation):** GLM-5=WP-A · GLM-4.7#1=WP-B · GLM-4.7#2=WP-C ‖ Sonnet=WP-D cont + WP-H prep ‖ Haiku=WP-M2 schema.
- **Wave 2 (слоты рециклятся):** GLM-5=WP-G · GLM-4.7=WP-E · GLM-4.7=WP-J-draft ‖ Sonnet=WP-D pass2 + WP-H draft ‖ Haiku=WP-I merge ‖ Opus+владелец=WP-M3 policy + ingest Wave0/1 через M1.
- **Wave 3 (синтез):** Sonnet→Opus: H/I/J finish ‖ Haiku→Sonnet: WP-M4 ledger ‖ Opus: kumu-баги fix (из G) + adversarial-verify T10/T11.
- **Wave 4 (serialized, Opus+владелец):** канон-записи в порядке identifiers(I)→commerce(H)→entities(J/G) → M2 cron → M5 regen index/llms+manifest → M6 ADR.

### Collision-rules (жёсткие)
1. **Канон = single-writer** (Opus+владелец): `materials/* maps/* decisions/* index.md llms.txt log.md` — только Wave 4, только в порядке выше. GLM sandbox это уже enforce'ит; Sonnet/Haiku отдают отчёты, не правки.
2. **Один пакет на пул** (граница = директория). WP-E владеет `arcanum12th-documents`; WP-B — `website-content/arcanum12th` (это разные пулы — прописать в промпте).
3. **T10 vs T11 не адъюдицируют один ID параллельно:** T11 владеет identifiers; T10 цитирует его кандидат-лист, сам ID не валидирует.
4. **WP-A канонизация gated на WP-M3** (sensitive-policy): harvest можно, запись — нет, пока нет политики.
5. **WP-G (read-only diff) ≠ kumu-bug-fix (write):** не гнать re-diff, пока фиксы in-flight.
6. **M5 (regen) и M2-cron — строго последними:** иначе гонка со всеми канон-записями / stale-issues против in-flight.
7. **GLM-slot-ledger:** оркестратор явно считает 3-слот-бюджет; E/J/G стартуют только по confirmed slot-free (finished report), не спекулятивно.
8. **Verifier ≠ harvester на каждый факт:** GLM-harvest → Sonnet/Opus verify; Sonnet-harvest → Opus verify. Само-верификации нет.

### Что делить между агентами прямо сейчас (actionable)
- **Не ждёт GLM:** WP-M1 (я+ты, ingest-механизм) · WP-D (Sonnet: copyright/Kazpatent/entity) · WP-F (Haiku: media recheck).
- **Ждёт сброс GLM 21:14:** WP-A/B/C пачкой (промпты §4 готовы).
- **Твоё решение-блокеры:** M3 sensitivity-policy (gate контрактов) · формат canon-ready-patch для M1 · порядок Wave-4 канонизации.

---

## 9. Session state + resume point (для продолжения после сброса GLM)

**Статус на 2026-07-14 (пауза — ждём сброса GLM-лимита, reset 21:14).**

### Сделано за сессию (всё запушено в main)
- 7 investigation-снапшотов (verified): banchenko-biography · education-backup-harvest · doi-resolution ·
  cortical-labs-verification · presentations-docdump-harvest · **этот backlog** (research + Track B + master-plan + agent-division).
- Coverage-прирост: education-backup (5776) · press-Banchenko · presentations · data-dumps/documents — harvested.
- Установлен model-routing + interface-стандарт (ID BLOCK) + method (map→adversarial-verify).
- GLM отработал 3 задачи, затем 429 (usage-cap); 6 задач сделаны Sonnet-fallback'ом.

### Канон НЕ тронут — очередь canon-кандидатов ждёт владельца
- 🔴 `identifiers.md`: мёртвый DOI `10.31219/osf.io/trbq5` (verified 404) → JGUBD + AJMCRR.
- `identifiers.md`: новые ключи GWA9E/8q42f/vxkum · BIN ***REMOVED*** · patent lineage №327274→380648 · trademark KZ №94456 · пометить researches #8 как data-entry error.
- `commerce.md #8`: Cortical Labs → downgrade (self-asserted, 0 third-party; reconcile дата 2025 vs Q2 2026).
- PII-ruling: ~7 possibly-private authors (education-backup + docdump).
- **[Wave-0 T4 copyright, verified мной]** `corporate/copyrights/*` + `identifiers.md`: (1) все 4 copyrights LIVE-verified 2026-07-14 (`api.publicrecords.copyright.gov/.../pdf?copyright_number=`) → снять флаг «НЕ ПРОВЕРЕНО», проставить `last_verified`. (2) 🆕 GFS официальный title = «Global **Foresight** System» (канон/деки пишут «Forecasting») — naming-fix. (3) 🆕 VAu001586295 «Bearer of Souls» → claimant ASRP LLC с адресом **Молдова, Кишинёв** (work-for-hire) — новая юр-география (в каноне FL/KZ/UK, Молдовы нет). (4) TXu002122428 официальный title содержит опечатку «couse» — хранить verbatim + пометка. (5) 3 TXu на Banchenko лично (Baikonur) — SPOF подтверждён.
- **[Wave-0 T6 entities, verified мной]** UK `11022831` DISSOLVED 2019-03-26 (direct Companies House, resolves reinstatement-вопрос) · ROR `03v7hjb52` подтверждён (KZ, 2024) · FL `L17000209665` ACTIVE reinstatement 2025-06-10 (cache-only, Sunbiz 403) · KZ BIN status — unverifiable offline.
- **[Wave-0 T8, false-alarm]** media-documents покрыт адекватно (29 docs; 166 файлов = metadata/topics/пустые image-dirs, НЕ 137 пропущенных). Coverage-alarm был ложным.

### 3 owner-decision, разблокирующие конвейер (нужны ДО Wave-1 канонизации)
1. **M3 sensitivity-policy** — как фиксировать sensitive-verified факты ASRP (gate на контракты WP-A).
2. **canon-ready-patch формат** для M1 (что именно аппрувишь пачкой).
3. **Wave-4 порядок канонизации** (предложен: identifiers→commerce→entities→nav).

### Resume: что запускать когда GLM заработает
**Wave 1 пачка (3 GLM параллельно), промпты в §4:**
```
# GLM-5 (contracts, WP-A): дефолт-маппинг
ANTHROPIC_BASE_URL="https://api.z.ai/api/anthropic" ANTHROPIC_AUTH_TOKEN="$(cat ~/.config/glm-task/token)" \
ANTHROPIC_DEFAULT_SONNET_MODEL="glm-5.2" ANTHROPIC_DEFAULT_OPUS_MODEL="glm-5.2" ANTHROPIC_DEFAULT_HAIKU_MODEL="glm-4.7" \
API_TIMEOUT_MS="3000000" claude -p --output-format json < <scratch/glm-task-contracts.txt>

# GLM-4.7 (website WP-B / courses WP-C): override SONNET→glm-4.7
ANTHROPIC_DEFAULT_SONNET_MODEL="glm-4.7"  (остальное как выше)
```
**Правила при запуске:** GLM возвращает отчёт INLINE в result-JSON (sandbox блокирует запись файла — парсить
`.result` и сохранять самому). Каждый отчёт → я adversarial-verify (file:line) → investigation-snapshot.
GLM ≤3 параллельно; E/J/G — только по confirmed slot-free.

**Можно НЕ ждать GLM (если захочешь параллельно):** WP-D (Sonnet: copyright/Kazpatent/entity verify) ·
WP-F (Haiku: media recheck) · WP-M1 (ingest-механизм, я+ты).

---

## 10. Эмерджентная структура памяти (рефлексия по evidence Wave-0)

Wave-0 не только дал факты — он выявил, КАК память должна быть устроена. Ниже — уточнения дизайна
(становятся под-задачами M2/M5 и правкой интерфейса §8), с доказательством из прогона.

### 10.1 Verify-state — это машина состояний, не булев флаг (уточняет M2)
Evidence: copyright = `verified(date,method)`; UK-dissolved = `verified`; FL = `corroborated-cache`;
KZ BIN status = `unverifiable-offline`; DOI trbq5 = `dead`. Один булев «verified» это не выражает.
**Задача (schema):** ввести per-fact поля `verify_state ∈ {seeded, verified, corroborated, stale, dead, unverifiable-offline}`
+ `verify_method ∈ {auto-api, cache, interactive-only, manual}` + `last_verified`. M2-верификатор двигает состояние.

### 10.2 Verifier-feasibility matrix (ядро M2 — что вообще машинно-проверяемо)
Evidence Wave-0, по источникам:
| Реестр | Endpoint | Машинно? |
|---|---|---|
| DOI (Crossref) | api.crossref.org/works/<doi> | ✅ auto |
| DOI/OSF (DataCite) | api.datacite.org/dois/<doi> | ✅ auto |
| US Copyright | **api.publicrecords.copyright.gov/search_service_external/copyrights/pdf?copyright_number=** (PDF, FlateDecode) | ✅ auto (новое открытие!) |
| ROR | api.ror.org/organizations?query= | ✅ auto |
| UK Companies House | find-and-update.company-information.service.gov.uk/company/<n> | ✅ auto (direct 200) |
| FL Sunbiz | search.sunbiz.org | ⚠️ 403 к ботам → interactive-only/cache |
| KZ BIN / Kazpatent | kgd/gosreestr/kyc.kz | ⚠️ SPA/410/404/CAPTCHA → interactive-only |
**Задача:** M2-cron покрывает ✅-строки автоматически; ⚠️-строки → issue «нужна ручная/интерактивная сверка»
(НЕ помечать как verified). Это делает freshness реалистичным, а не тотальным.

### 10.3 Coverage-метрика = content-files, не raw-files (уточняет M5)
Evidence: media «166 vs 29» — ложная тревога (raw включает metadata.yaml + пустые image-dirs + topics).
**Задача:** M5 coverage-manifest считает КОНТЕНТ-файлы (напр. `content.*.md`/документы), а не `git ls-files`.
Иначе манифест генерит фантомные gap'ы. То же и с arcanum «1340» — надо посчитать content, потом судить о недо-harvest.

### 10.4 ID BLOCK нуждается в колонке `already-in-canon?` (уточняет §8 interface + T11/WP-I)
Evidence: Haiku (T8) пометил trademark №94456 «новым», а он уже в `media.md:71` — механический harvester
не кросс-чекает канон. **Задача:** ID BLOCK формат `TYPE|VALUE|SOURCE|STATUS|IN_CANON?` — дешёвый
post-step (Haiku/grep) заполняет `IN_CANON?` до того, как T11 сводит. Убирает ложные «новые ID».

### 10.5 Мета-урок: adversarial-verify ловит и веб-агентов
Копирайт-агент нашёл рабочий API — я перепроверил своим curl+zlib и подтвердил (Foresight/Moldova).
Entity-агент честно разделил direct-fetch / cache / unverifiable — не выдал cache за first-party.
Haiku ошибся в «новизне» ID — поймано канон-чеком. Дисциплина «verifier ≠ harvester» (collision-rule 8)
доказала ценность на всех трёх типах агента. Держать её жёстко и на GLM-волне.

### 10.7 T5 Kazpatent — два пути, сходятся на authenticated cabinet
- **Web-путь (T5-агент, live SPA-драйв gosreestr.kazpatent.kz):** ВСЕ 7 canon-cited 2025-номеров
  (FBHFS 2025/1095.1, GFS 2025/1096.1, Inspira-X 2025/0914.1/№399693, ASRP.art 2025/0592.1/№380648,
  №327274, KZ 413554) → **«Нет данных» в публичном реестре изобретений**. Реестр queryable (историч.
  substring-матчи находятся) → не broken-form. **PLAUSIBLE, не confirmed** (я SPA-скрейп сам не
  воспроизводил). Benign-объяснение: KZ-заявки публикуются ~через 18 мес → 2025-заявки могут быть ещё
  не проиндексированы. Не проверены sub-реестры (Utility Models/Ind.Designs/PCT).
- **Cabinet-путь (репо `github.com/AdvancedScientificResearchProjects/kazpatent`):** Python-CLI, логин
  в `newcab.kazpatent.kz` через ЭЦП/NCALayer (.p12), синк в SQLite; уже трекает `2025/1095.1 —
  ФРАКТАЛЬНАЯ БИОМЕДИЦИНСКАЯ СИСТЕМА` (=FBHFS) со `stages:{name:status}`. **Это disambiguates lag vs
  non-existence** (кабинет показывает свои заявки независимо от публикации). Владелец запускает `sync`
  (ЭЦП — его действие), я читаю `data/tracker/applications.json` **только non-PII** (номер/title/stages/
  даты/платёж-статус; НЕ ИИН/контакты). Клон настроен в scratchpad (venv, deps).
- **Bug найден в репо (clean-install):** `src/kazpatent/cli/` без `__init__.py` + легаси `cli.py`
  шэдоует пакет → entry-point `kazpatent.cli.main:main` падает. Fix: убрать/переименовать `cli.py` +
  добавить `cli/__init__.py`, `cli/commands/__init__.py`. Кандидат на PR (интеграция репо — отложена).

### 10.6 Новые под-задачи в бэклог (из Wave-0)
- **M2a:** реализовать copyright-verifier на найденном PDF-endpoint (FlateDecode-парс) — самый неочевидный источник, теперь решён.
- **M5a:** coverage-manifest на content-file count; пересчитать arcanum «1340» → сколько реально документов.
- **§8a:** добавить `IN_CANON?` в ID BLOCK-интерфейс; T11 потребляет с этой колонкой.
- **Schema:** verify-state-машина + verify_method (10.1) — согласовать при дизайне M1 (одна миграция, не две).
- **Канон:** Молдова-адрес ASRP LLC (VAu) — решить, заводить ли `legal-entity`/address-аннотацию (4-я юрисдикция).

---

## 11. Дополнительные research-темы (scout-агент, 2026-07-14) — T13-T24

Sonnet-scout прошёлся по репо, сверил с текущим бэклогом + каноном (отбросил дубли — напр. grant-seed
NCI/DARPA/Tesla/AstanaHub уже в каноне как entity). 12 новых непересекающихся тем:

- **T13 · atlant patents harvest** (GLM-4.7). Пул `legal/patents-hub/patents/atlant` (~28MB, org-owned) —
  в §1 помечен 🟠, но T-номер не назначен; субмодуль не вычекучен. Init → harvest claims/номера/assignee,
  связь с 9 KZ/PCT в identifiers.md. PII: нет (org IP). 🔴 High.
- **T14 · MONEY_FLOW.md реконсиляция** (Sonnet). `ecosystem-map/graph/MONEY_FLOW.md` несёт patent→product→
  revenue таблицу (9 pat-ID) — **0 хитов в commerce.md/materials**. Diff против канона. (T9 покрывает только
  kumu.json, не этот md.) 🔴 High.
- **T15 · whitepaper civilizational-vision** (Opus+владелец, **blocked on M3**). `ecosystem-map/whitepaper/
  README.md` — намеренно-непубличный «inter-species art-as-currency» нарратив, помечен источником как
  вне коммерч-доков. Сначала M3 sensitivity-policy, потом решать, входит ли в память (`sensitivity: internal`).
- **T16 · RG-authorship geography** (Sonnet). whitepaper author-table даёт локации (Ovseannicova—Кишинёв/
  Молдова; Kapustin/Bilovodenko—Берлин; Grivtsova—Томск; Banchenko—Байконур). Нет в entity-страницах.
  **Независимо подтверждает Молдова-юрисдикцию** (2-й источник после VAu-copyright). 🟠.
- **T17 · DOI verify `10.1142/S2424942425500045`** (Sonnet). «Three-Dimensional Time» (World Scientific),
  цитируется rnd.md:142/science.md:34 с «DOI не сверен (TO VERIFY)». Закрывает канон-TODO. 🔴 (дёшево).
- **T18 · DOI find+verify hyperbolic-dispersion-cancer** (Sonnet). rnd.md:145/165 «DOI не на учёте (TODO)».
  Бандл с T17. 🔴 (дёшево).
- **T19 · «Institute of Noethics» naming-check** (Sonnet, мелкое). media `you-have-match:91` линкует noetic.org
  = «Institute of Noetic Sciences» (IONS). «Noethics» — вероятно искажение в контенте ASRP. Data-integrity. 🟡.
- **T20 · media interview-subjects → person·external** (Haiku→Sonnet→Opus). media.md:75-77 уже флагает 8 имён
  (LaBerge, Schredl, Erlacher, Raduga, Dorokhov, Bernadotte/NeuroSputnik, Blokhin/Sleep Cube, Saveliev/DNA)
  как кандидатов — entity-страниц нет. ≠ T12 (4 ASRP-internal). **Разъединить двух Blokhin** (Sleep-Cube ≠
  Dream-Network co-author). 🔴.
- **T21 · BlockJam 2025 event + Chang Cao/Siamon Piazolo** (Haiku→Sonnet). Есть source-файлы в media; event-
  entity нет. Outreach-case link. 🔴.
- **T22 · Gorelik + Karkotis entity** (Haiku→Sonnet). Ещё 2 interview-subject (кибернетика/сна; антропология
  снов, Ngäbe). 0 канон-присутствия. Бандл с T20/T21. 🟠.
- **T23 · axionetic-art SCIENTIFIC_REFERENCES_DATABASE harvest** (GLM-4.7→Haiku→Sonnet). Структурная
  библиография в axionetic-art пуле — источник внешних lit-ID (feeds T11). 🟡.
- **T24 · MONEY_FLOW «realised vs founder-disclosed» claim-audit** (Sonnet). Узкий срез T10: аудит тегов
  «✅ realised» на founder-say-so vs third-party (та же дисциплина, что понизила Cortical). Напр. «DAAT
  crystals → Forbes-list wearers (founder-disclosed)», «≈$165k patrons». 🟠.

## 12. Session-2 статус (T5 РЕШЁН через authenticated cabinet)

- ✅ **T5 РЕШЁН.** org-tool `AdvancedScientificResearchProjects/kazpatent` + ЭЦП/NCALayer (логин владельца) →
  вытянут кабинет `newcab.kazpatent.kz`: **5 заявок, 17 стадий, 5 докум.** (снимок:
  `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md`, non-PII).
  - **FBHFS 2025/1095.1 = Экспертиза по существу** (in progress) → разрешает конфликт rnd.md:151 +
    снимает «не подтверждено в Kazpatent» rnd.md:34. GFS 1096.1, Biophotonic 1097.1 — тоже substantive.
  - **Публичный реестр «не найдено» = publication lag** (все поданы ноя 2025), НЕ отсутствие. T5-web ✅.
  - 🆕 2 заявки НЕ в каноне: `2026/000010` (ноогенетич. измерение реакций на искусство ≈ ASRP.art),
    `2026/0347.1` (нейроинтеграц. изоморфный резонанс). ⚠️ канонные Inspira-X 0914.1/Axionetic 0592.1/drift
    НЕ в этом кабинете — сверить.
- ✅ **kazpatent-tool починен + запушен** (branch `fix/clean-install-and-sync`, PR готов): packaging (cli
  пакет), stale-API sync.py, FK-ordering + stages, table-load race. Верифицировано end-to-end.
- ⏳ **patents-hub commit — ждёт решения владельца** (submodule write): файл cabinet-status готов в рабочем дереве.
- 📌 Канон-кандидаты (+к §9): resolve rnd.md FBHFS-статус; завести 2 новые заявки (entity+identifiers);
  сверить пропавшие Inspira-X/Axionetic/drift; GFS «Прогнозирования»(patent) vs «Foresight»(copyright).

---

## 13. Структуризация разросшихся данных (2026-07-14)

Проблема (владелец): maps/анализы/investigations сильно разрослись (investigations 18 файлов, entities 147).
Организующий принцип — **3 типа истины разведены по слоям** (см. §7):

| Слой | Тип истины | Где | Статус структуры |
|---|---|---|---|
| `materials/*` | **факт** (внешний ID) | 5 реестров | ✅ структурирован (ключ по ID) |
| `maps/clusters/*` | **нарратив** | 6 кластеров | ✅ структурирован |
| `maps/entities/*` | граф (derived) | 147 (generated) | ◐ 34 без title_ru, 26 orphans → Ф3 kumu-migration |
| `materials/claims-ledger.md` | **claim ASRP** (≠истина) | НЕТ (M4) | ⛔ создать — surface-tracking + verify |
| `investigations/*` | процесс (не канон) | 18 + README-индекс | ✅ индекс+ingest-статус создан 07-14 |

**Сделано сейчас:** `investigations/README.md` — индекс с колонкой **Ingest** (✅/🟡/⏳/📋/🗄️) → circulation-gap
виден, открытая ingest-очередь консолидирована в одном месте.

**Предлагаемые шаги структуризации (по приоритету):**
- **S1 (сделано):** investigations-индекс + ingest-статус. Далее — держать его свежим при каждом снимке.
- **S2:** создать `materials/claims-ledger.md` (M4) — единый дом для «что ASRP заявляет» (сайт↔кабинет
  patent-divergence, seeded-метрики, Cortical) → снимает смешение claim/факт по кластерам.
- **S3:** при investigations >~30 → `investigations/archive/` для 🗄️-superseded (liveness-audit, fable-review,
  handoff, старые harvest-прогоны) — ПОСЛЕ подтверждения, что ценность снята в канон/ADR. Не вслепую.
- **S4:** M5a coverage-manifest (content-file count) в `index.md` — какие пулы harvested и на сколько.
- **S5:** entity-слой (147) — чистка 34×title_ru + 26 orphans через Ф3 kumu-migration (после фикса upstream).
- **S6:** «canon-candidate queue» больше НЕ дублировать по файлам — единый источник = investigations/README
  «Открытая ingest-очередь» + log.md записи. Backlog §9/§12 → указывают на README.

**Инвариант:** новый снимок → строка в investigations/README (с ingest-статусом); ingest в канон →
обновить статус ✅ + log.md. Это встроенный circulation-tracker (частичный M1 без полного skill).
