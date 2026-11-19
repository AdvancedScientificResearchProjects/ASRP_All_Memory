---
title: "M1 cheap-ingest — design (GLM judge-panel synthesis, owner-approval pending)"
title_ru: "M1 дешёвый ingest — дизайн (синтез судейской GLM-панели, ждёт аппрува владельца)"
type: moc
lang: ru
status: draft
related: ["[[ADR-0002-canonical-writable-layer]]", "[[claims-ledger]]", "[[identifiers]]", "[[2026-07-14-research-backlog]]", "[[2026-07-14-handoff]]"]
updated: 2026-07-14
---

# M1 cheap-ingest — дизайн (proposal, ждёт аппрува владельца)

> ℹ️ **Статус:** skill `ingest`, спроектированный здесь, был собран и затем удалён из репо (commit 78fc452, #2). Дизайн сохранён как справка.

**Метод дизайна:** судейская панель из 2 независимых GLM-проектов (GLM-5 «skill-first» ‖ GLM-4.7
«format+lint-first»), затем adversarial-синтез мной (Opus) с ground-truth-сверкой lint.py/ADR-0002/канона.
Это НЕ реализация — write-path это standing-механизм, **решение владельца**. Здесь — согласованный дизайн
+ поправки + открытые вопросы.

## Проблема (ADR-0002 Phase 2 / backlog §6-M1)
Производство знания дёшево, запись в канон — дорогая и ручная → «ноль событий ingest» было рациональным.
За сессию 2026-07-14 сделано ~7 ingest-ов ВРУЧНУЮ (правка реестра + lint + log-строка + rebase на каждую
находку). M1 = сделать запись дешёвой, сохранив дисциплину (провенанс file:line, verify-статус, ADR-0002
«один writable-дом на факт»).

## Что дала панель (сходимость)
Оба проектировщика независимо сошлись на:
1. **Вход = finding-record с закрытыми enum-полями**, keyed by external ID, обязательный `provenance file:line`
   (без цитаты → отбрасывается) + обязательный pre-check `IN_CANON?` (backlog §10.4).
2. **Детерминированный type→registry-маппинг** (какой из 6 реестров materials/ — дом).
3. **Выход = canon-ready patch**, который владелец аппрувит пачкой, а не пишет прозу (backlog §7).
4. **Enforcement «один дом» = новая lint-проверка (f)** после lint.py:114, переиспользующая ID-экстрактор
   из `scripts/verify-freshness.py`; **только по primary-key**, не по свободному тексту (иначе ложные
   срабатывания на легальных cross-ref).

## Синтезированный дизайн (рекомендация)

### 1. Finding-record (вход skill) — закрытая схема
Все словари уже существуют в каноне (M1 = одна миграция схемы, не две — backlog §10.1):

| Поле | Словарь / формат | Источник словаря |
|---|---|---|
| `id_type` | doi·rg·patent·kz_patent·pct·us_copyright·uuid·bin·registry_url·orcid·ror·**claim** | lint.py:30-31 + claims-ledger (claim=6-й дом) |
| `id_value` | нормализованный (`2026/000010`, `10.66082/…`) | как в реестре |
| `target_registry` | identifiers·chronology·glossary·channels·partnerships-registry·claims-ledger | ADR-0002:38 + claims-ledger |
| `entity_label` | RU+EN пара | AGENTS.md |
| `provenance` | file:line + цитата <15 слов (**обяз.**) | AGENTS.md / backlog §4 |
| `verify_state` | seeded·verified·corroborated·stale·dead·unverifiable-offline | claims-ledger:30 / backlog §10.1 |
| `verify_method` | auto-api·cache·interactive-only·manual | backlog §10.1 |
| `last_verified` | YYYY-MM-DD \| null | backlog §7 (схему расширить сразу) |
| `sensitivity` | public·internal | claims-ledger:31 / memory-policy M3 |
| `IN_CANON?` | no·yes·partial | backlog §10.4 |
| `action` | insert-row·replace-row·promote-caveat·**block-ambiguous**·skip-dup | производное |

### 2. Type→registry routing (двухшаговый)
- **Шаг 1 (класс истины):** `verified/corroborated` И согласован → **факт** → identifiers (или спец-реестр);
  `seeded/unbacked/divergent/dead` → **claim** → claims-ledger; нарратив → НЕ M1 (maps/clusters).
  Правило дословно: claims-ledger:21 «Проверяемый и согласованный факт → уходит в identifiers.md, не сюда».
- **Шаг 2 (subtype по id_type):** DOI/patent/copyright/BIN/ORCID/ROR → identifiers; событие → chronology;
  термин → glossary; канал → channels; партнёрство → partnerships-registry; self-claim → claims-ledger.

### 3. Enforcement ADR-0002 «один дом» — два уровня
- **Pre-write gate (в skill):** grep `id_value` по 6 writable-файлам ДО генерации патча; найден как
  **primary-key** в >1 → `block-ambiguous`. Cross-ref в caveat/тексте ≠ дубль (легально: `2026/000010`
  живёт и в identifiers.md:46 caveat, и в claims-ledger C1 — разные типы истины).
- **Post-write gate (lint f):** машинная проверка ловит, если дубль всё же просочился.

### 4. Формат canon-ready patch
ACTION SUMMARY-таблица (владелец сканит 4 колонки: `IN_CANON?`/`home`/`verify_state`/`risk`) + на каждую
находку literal-строка реестра с file:line-anchor + готовая log.md-строка. Diff-стиль = literal row +
anchor (не `git diff` — реестры это markdown-таблицы). Approve пачкой = «approve на готовом диффе».

## Мои adversarial-поправки к панели (ground-truth сверка)
1. 🔴 **GLM-4.7 worked-example был бы вреден.** Перепутал описания двух патентов местами, выдумал
   `source_line:42` + цитаты, и поставил `verify_method: auto-api`. Реально: Kazpatent-кабинет =
   **interactive-only** (ЭЦП/NCALayer, backlog §10.2). Provenance нельзя доверять harvester'у — verify мной.
2. 🟡 **Пункт очереди «2 новые заявки → ingest» = МИСКЛАССИФИКАЦИЯ.** Проверено на диске: `2026/000010`
   (identifiers.md:46) и `2026/0347.1` (identifiers.md:48) **уже в каноне** как divergent-номера патентов
   0592.1/413554 (+claims-ledger C1). Это НЕ ingest, а **owner-decision** «NEW patent vs renumber» (caveat h).
   GLM-5 поймал это своим IN_CANON?-grep — сильнейшая демонстрация ценности skill: он **блокирует дубль**.
3. ⚠️ **lint (f) реализуемость — честная оговорка.** «Primary-key only» корректно концептуально, но
   реестры имеют разношёрстные таблицы (в identifiers ID во 2-й колонке, не в 1-й; часть ID в прозе).
   Механически «дом-владелец vs упоминание» СЕЙЧАС не размечено. Значит для жёсткого lint (f) нужен либо
   (а) явный machine-readable `owned-ids`-маркер в патч-формате/реестре, либо (б) слабый advisory-режим
   «эти ID встречаются в N реестрах — глазами проверь один-дом». Рекомендую начать с (б) advisory, не gate.

## Worked example (ИСПРАВЛЕННЫЙ — реальные данные с диска)
Находки: `2026/000010`, `2026/0347.1` из `patents-hub/.../cabinet-status-2026-07-14.md`.
Реальные факты (проверено):
- `2026/000010` = «ПЛАТФОРМА НООГЕНЕТИЧЕСКОГО ИЗМЕРЕНИЯ РЕАКЦИЙ НА ИСКУССТВО», подан 08.11.2025,
  стадия Регистрация (cabinet-status:29). ≈ ASRP.art.
- `2026/0347.1` = «ПЛАТФОРМА НЕЙРОИНТЕГРАЦИОННОГО ИЗОМОРФНОГО РЕЗОНАНСА…», подан 12.11.2025,
  стадия Формальная экспертиза (cabinet-status:30). = ASRP.drift.
- verify_state=`corroborated` (authenticated cabinet), verify_method=`interactive-only` (ЭЦП), sensitivity=`public`.

**skill IN_CANON?-pre-check → `partial` для обоих** (уже в identifiers.md:46/48 как divergent + claims-ledger C1)
→ `action=block-ambiguous`. **НЕ вставляет строки.** Генерирует owner-question:
> Q: `2026/000010` — это (А) НОВАЯ отдельная заявка, или (Б) divergent-номер уже-канонного 0592.1?
> Если А → skill добавит primary-row в identifiers Kazpatent-таблицу. Если Б → NO-OP (факт уже в каноне).

Вывод примера: сильнейший исход skill — **не «вставил строки», а «заблокировал дублирование + вынес
противоречие канон↔research за 3 секунды»** = суть ADR-0002 «один дом на факт».

## Границы (где skill НЕ авто-применяет) — owner-judgment
IN_CANON?=partial/collision · размытая граница claim/факт · PII/секреты/студенты (АБСОЛЮТ) ·
sensitivity=internal без M3-политики · entity-страницы (derived) · promote claim→факт (нужен third-party) ·
verify_method=interactive-only · дивергенция сайт↔кабинet (liability). Принцип: skill автоматизирует
**механику** (найти дом, нормализовать, IN_CANON?, собрать diff, log-строку), НИКОГДА — классификацию
истины и решение коллизий. Соответствует «движок мапит, человек verify'ит, канонизация = решение владельца».

## M2↔M1 handoff (из GLM-4.7, согласовано)
`verify-freshness.py` (M2) — read-only, репортит dead/stale, НЕ пишет. Нашёл смерть → CI issue → человек/skill
пишет **update-patch** (тот же формат, `verify_state:dead` + новый `last_verified`) → через M1-ритуал.
Так M2 остаётся read-only, «M1 раньше M2» сохранён: ingest устанавливает дом, потом freshness трекается.

## Открытые решения владельца (разблокируют реализацию M1)
1. **Аппрув дизайна:** finding-record схема + type→registry routing + canon-ready-patch формат — ок?
2. **lint (f) режим:** advisory (мягкий, рекомендую) vs hard-gate (нужен owned-ids маркер) vs отложить.
3. **Где хранить патчи:** `patches/` директория (checked-in, транзиентные) vs inline в investigations?
4. **Пилот-drain:** применить дизайн к реальной очереди (но сперва решить мисклассификацию «2 заявки»).
5. **Не-M1:** owner-decision «2026/000010, 2026/0347.1 = NEW vs renumber» (caveat h) — отдельно от M1.
