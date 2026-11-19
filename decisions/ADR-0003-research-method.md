---
title: "ADR-0003 — Research method: map→adversarial-verify + model-routing"
title_ru: "ADR-0003 — Метод ресёрча: map→adversarial-verify + маршрутизация моделей"
type: moc
lang: ru
status: verified
related: ["[[ADR-0002-canonical-writable-layer]]", "[[2026-07-14-research-backlog]]", "[[2026-07-14-session-reflection-orchestrator]]", "[[2026-07-14-m1-cheap-ingest-design]]"]
updated: 2026-11-19
---

# ADR-0003 — Метод ресёрча: map→adversarial-verify + маршрутизация моделей

**Статус:** принято 2026-07-14. Кодифицирует метод, который жил устно и переизобретался каждую сессию
(backlog §6-M6). Прецедент — сессия 2026-07-14 (research-раунд + первая канонизация + Track B инфраструктура);
метод доказал ценность на каждом уровне (dead DOI, over-claim, patent-divergence, DataCite false-dead,
GLM swapped-descriptions — всё поймано).

## Контекст
База умеет ПРОИЗВОДИТЬ знание дёшево (флот агентов харвестит за минуты), но ценность возникает только если
находка (а) верифицирована и (б) доходит до канона (ADR-0002 / M1). Без дисциплины харвест генерит
правдоподобное-но-неверное. За сессию 07-14 накоплен воспроизводимый паттерн — фиксируем его как канон,
чтобы не переобъяснять.

## Решение — метод в 3 инвариантах

### Инвариант 1: map → adversarial-verify (verifier ≠ harvester)
Движок делает MAP (harvest, cite-everything: file:line + цитата <15 слов). **Второй агент/я делаю VERIFY** —
опровергаю. Нагрузочные claim'ы (всё, что меняет канон) я **воспроизвожу лично** (curl/WebFetch/grep/повтор
SPA). Само-верификации нет никогда. Правило приёмки: без file:line-цитаты находка отбрасывается.
_Доказательства ценности 07-14:_ dead DOI `trbq5` (воспроизвёл 404 лично) · Cortical over-claim · сайт↔кабинет
patent-divergence (два агента, два источника) · **DataCite false-dead** (инструмент врал на OSF-preprint —
перепроверил doi.org) · **GLM перепутал описания патентов** + выдумал провенанс (worked-example).

### Инвариант 2: маршрутизация моделей (движок под задачу)
| Движок | Роль | Как |
|---|---|---|
| **GLM-5 / GLM-4.7** (z.ai, `glm-task`) | offline bulk-harvest, синтез, судейские панели | ≤3 параллельно; 5h usage-cap (при 429 → Sonnet); **возвращают отчёт INLINE** (sandbox блокирует запись файла — парсить `.result`) |
| **Sonnet** (мой субагент) | всё, что требует web (Crossref/DataCite/copyright.gov/ORCID/реестры) | вне GLM-лимита; independent |
| **Haiku** | механическое (инвентари, count/diff, извлечение ID) | высокая параллель; ⚠️ НЕ кросс-чекает канон сам |
| **Opus (я)** | verify нагрузочного, синтез, канон-записи, судейство панелей | main loop |
Правило: **GLM для offline, Sonnet для web, я — для verify нагрузочного и всех канон-записей.** Харвестер
никогда не верифицирует свою находку. Судейская панель (2+ независимых драфта → adversarial-синтез) —
для load-bearing дизайна (пример: M1, `2026-07-14-m1-cheap-ingest-design`).

### Инвариант 3: PII/секреты — абсолютная граница
Харвест извлекает СТРУКТУРУ/тарифы/ID, НЕ персональные данные (ИИН/контакты/подписи/банк подписантов;
студенческие PII). При встрече — «PII encountered, not extracted» + file:line, не извлекать. Перед публикацией
в хаб — мой личный PII-скан (12-значные/email/phone) + чтение контекста каждого хита (ложные: ScienceDirect-ID,
PDF-timestamp). Названия компаний-контрагентов = OK (бизнес-факт). См. `memory-policy.md` (+ M3 `sensitivity:internal`).

## Пайплайн (steady state)
1. Пул → harvest (GLM offline / Sonnet web), отчёт с ID BLOCK (`TYPE|VALUE|SOURCE|STATUS|IN_CANON?`).
2. Adversarial-verify (verifier ≠ harvester; нагрузочное — лично).
3. investigation-снимок + строка в `investigations/README.md` (ingest-статус) — циркуляционный инвариант.
4. Канон-кандидаты → **skill `ingest`** (⚠️ удалён из репо в #2, commit 78fc452; процесс остаётся — M1: finding-record → дом → canon-ready patch → аппрув владельца).
5. Свежесть: `verify-freshness.py` (M2) репортит dead/stale → update-patch через тот же ingest.

## Уроки, встроенные в правила (07-14)
- GLM sandbox блокирует запись → «верни отчёт INLINE» в каждый GLM-промпт.
- GLM over-count (65 vs 45) → numeric spot-check перед каноном.
- Cheaper-движки не кросс-чекают канон → `IN_CANON?`-колонка обязательна (backlog §10.4).
- verify-state — машина состояний, не булев флаг (seeded/verified/corroborated/stale/dead/unverifiable-offline);
  verify-feasibility matrix (backlog §10.2) задаёт, что вообще машинно-проверяемо (doi.org/Crossref/ORCID/ROR/
  copyright.gov auto; Sunbiz/Kazpatent/BIN interactive-only).
- Инструментам тоже не доверять слепо: DataCite-API давал false-dead → авторитетен doi.org-резолвер.

## Последствия
Метод перестаёт переизобретаться (M6 закрыт). Вместе с M1 (write-path) / M2 (freshness) / M3 (sensitivity) /
M4 (claims-ledger) образует замкнутый цикл кровообращения ADR-0002 Phase 2. Роутинг предполагает GLM
**интермиттентным** (не постоянная линия). Полные готовые промпты и волновой план — `2026-07-14-research-backlog`.
