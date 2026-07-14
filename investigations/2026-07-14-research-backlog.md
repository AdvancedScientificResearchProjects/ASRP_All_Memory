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
