---
title: "ADR-0002 — Canonical Writable Layer & Derived Graph"
title_ru: "ADR-0002 — Канонический writable-слой и производный граф"
type: moc
lang: ru
status: verified
related: ["[[ADR-0001-second-memory-repository]]", "[[2026-07-10-liveness-audit]]", "[[2026-07-10-fable-review]]"]
updated: 2026-11-19
---

# ADR-0002 — Канонический writable-слой и производный граф

**Статус решения:** Phase 0 — **принято и исполнено** (2026-07-11). Phase 1 (миграция генерации на
kumu) — **предложено**, требует подтверждения владельца перед реализацией. **Прецедент:** аудит
живости `investigations/2026-07-10-liveness-audit.md` + независимая проверка Fable
`investigations/2026-07-10-fable-review.md`.

## Контекст

Аудит и его adversarial-проверка показали: у одного факта (напр. «номер патента GFS») до четырёх
потенциальных «домов» — `sources/ecosystem-map/graph/asrp_kumu.json` (живой upstream-граф,
кодогенерируемый `build_blueprint.py`, задеплоен), `ECOSYSTEM_GRAPH_SEED.md` (ручная расплющенная
копия kumu, совпадает ребро-в-ребро), entity-страницы `maps/entities/*` (генерируются из seed),
реестры `materials/*` (курируются вручную, ключуются по внешним ID). Два из этих слоёв заморожены by
construction, знание дублируется и уже разошлось (C1: GFS `KZ 2025/1096.1` был в реестре, но не в
entity). При такой топологии стоимость записи (ingest) структурно высока → за всё время жизни системы
ноль событий ingest. Это рациональный ответ на цену записи, а не лень.

Ключевой факт, пропущенный первым аудитом и найденный Fable: **seed — не первоисточник.** Первоисточник
— `asrp_kumu.json`, и он богаче seed (`descriptionRu` 147/147, `labelRu` 144, `status` 52, `url` 29,
`registry`/`jurisdiction`). Значит развилка «seed vs entity-страницы» ложная — обе производны.

## Решение

**Инвариант: у каждого факта ровно один writable-дом; всё остальное — производные read-only
представления.**

- **Writable-канон знания = реестры `materials/`** (identifiers, chronology, glossary, channels,
  partnerships-registry). Это единственный слой, уже доказавший живость (identifiers.md ловил ошибки
  README, несёт caveat-флаги, ключуется по внешним ID). Ручное знание пишется СЮДА.
- **Графовый слой (kumu → entity-страницы) — производная read-only навигация.** Entity-страницы не
  являются местом хранения фактов; их проза (если появится) — из реестров, а не наоборот.
- **Trust Order (без изменений):** живой источник (kumu JSON / реестр-сайт) > active docs > ADR >
  work-log/investigations > архив. `ECOSYSTEM_GRAPH_SEED.md` понижается до архивного снапшота kumu.

## Phasing

**Phase 0 — механический слой (исполнено 2026-07-11, этот коммит).**
Не требует смены источника генерации:
- `gen-entities.py`: снят cap `related[:12]` (T1/T2); дата регенерации не захардкожена (B2); regex
  `kz_patent` требует цифру после KZ — устранён мусорный `ids:{kz_patent:"KZ/"}` (B3a); убран
  dead-ref `asrp-books` (T5).
- `gen-index.py`/`gen-llms.py`: даты не захардкожены; счётчики сущностей/рёбер вычисляются, не
  прописаны прозой (B9); `investigations/**` подключён к каталогу и llms.txt (B7).
- `lint.py`: мутация (`fix_orphans`) только под явным `--fix`; по умолчанию read-only (T3); добавлена
  проверка (e) — ключи `ids` вне закрытого словаря `AGENTS.md` (B3b/D2).
- `submodule_walk.py`: статус субмодуля берётся из реального состояния диска, не из конфига (C3).
- Канон-доки: init-команда субмодулей с `--checkout` (C2); единая точка входа = `index.md` (C6);
  словарь ключей `ids` в схеме расширен под фактические ключи генератора (B3b); typo в chronology (C7).
- Контент-провенанс через seed (переживает regen): UK-юрлицо помечено DISSOLVED/UNVERIFIED вместо
  ложного «reinstatement, verified» (B4); GFS-патент получил номер `KZ 2025/1096.1` (C1).

**Phase 1 — миграция генерации на kumu (⏸️ OWNER-DECISION 2026-07-15: ОТЛОЖЕНА).**
_Диагностика + готовый план исполнения: `investigations/2026-07-15-kumu-migration-readiness.md` +
`investigations/2026-07-15-f3-prep.md` (4 upstream-бага localized, порядок Шаг0-3). Взять когда будет ёмкость на upstream-PR._
- `gen-entities.py` читает `sources/ecosystem-map/graph/asrp_kumu.json` напрямую (богаче seed:
  закрывает D4 «нет title_ru» и часть D3 «мёртвый status» бесплатно; убирает regex-парсинг и класс
  багов B3).
- CI-drift-check при bump `sources/ecosystem-map`: «kumu ↔ сгенерированные страницы расходятся».
- `ECOSYSTEM_GRAPH_SEED.md` помечается архивным снапшотом.
- Причина отложить: меняет источник всего конвейера + требует, чтобы CI имел доступ к субмодулю
  ecosystem-map (сейчас `submodules: false`). Решение владельца.

**Phase 2 — кровообращение (предложено).**
- Дешёвый ingest: одна команда/skill «добавь факт X об entity Y» → append в правильный реестр +
  строка в `log.md` одним действием.
- Машинная свежесть: `updated` из git-истории; `last_verified` ставит только верификатор-скрипт
  (Crossref / Companies House / Sunbiz) на существующем еженедельном cron `bump-submodules.yml`;
  тот же cron открывает issue «просрочено N фактов».
- Блокирующий lint с checked-in baseline (не «не больше N», а точный diff ожидаемых находок).

## Последствия

Инвариант «один writable-дом» схлопывает C1, D1–D4, B3, B8 и половину «Горизонта 2» аудита. Phase 0
устраняет активную ложь (B4), замороженные даты (B2), тихую потерю рёбер (T1/T2) и мутирующий lint
(T3) — без смены источника. Phase 1/2 требуют явного решения владельца, поэтому вынесены отдельно и не
входят в этот коммит.
