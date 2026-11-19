---
title: "Kumu-Migration Assessment — seed vs kumu.json source-of-truth (2026-07-13)"
title_ru: "Оценка kumu-миграции — seed vs kumu.json как источник истины (2026-07-13)"
type: moc
lang: ru
status: verified
related: ["[[asrp-too-pnir-kazakhstan]]", "[[hyperbolic-saccharomyces]]", "[[pub-gms-gfs-whitepaper]]", "[[pub-lucid-dreaming-induction]]"]
updated: 2026-07-13
---

# Kumu-Migration Assessment — 2026-07-13

> ⏭️ **Continued in** [2026-07-15-kumu-migration-readiness](./2026-07-15-kumu-migration-readiness.md) → [2026-07-15-f3-prep](./2026-07-15-f3-prep.md).

Investigation-слой (Trust Order: work-log/investigations, НЕ канон). Оценка миграции
`gen-entities.py` с чтения `ECOSYSTEM_GRAPH_SEED.md` на прямое чтение `sources/ecosystem-map/
graph/asrp_kumu.json` (в рамках ADR-0002 Phase-1). Вердикт: **миграция технически подготовлена,
но НЕ должна выполняться до prerequisites** — иначе реверсирует 3 научные правки.

## Контекст

ADR-0002 + Fable-review (`investigations/2026-07-10-fable-review.md`) установили: seed = ручная
раслющенная копия kumu JSON; канон = kumu, `gen-entities.py` должен читать его напрямую + drift-check.
Миграция закрыла бы: 34 entity без `title_ru` (kumu даёт `labelRu` 144/147), дала бы `descriptionRu`
147/147, `status` 52/147, structured `registry`/`filed`/`jurisdiction` (вместо lossy regex на free-text).

## Что подтвердилось (positive)

- **Label-set идентичен 147/147** между seed и kumu (0 drift).
- **Edge-count идентичен 256/256**, endpoints resolve 0 dangling.
- **kumu богаче**: `labelRu` 144, `descriptionRu` 147/147, `status` 52, `url` 29, `subtype` 24,
  `reach` 24, `role` 21, `revenueSummary` 15, `location` 12 + edge-enrichment (`moneyEdge`,
  `amountUsd`, `via`, `ipFromKz`, `ipLicense`).
- **Нет seed-only полей** — seed строгий подмножество kumu.

## 🔴 Главная находка — kumu НЕ более корректен, он «богаче с теми же upstream-ошибками»

Три научные правки, сделанные вручную в entity-файлах за последние 2 сессии, **НЕ отражены в
upstream `build_blueprint.py` → kumu**:

| Правка | Где исправлено | Где осталось ошибкой |
|---|---|---|
| **saccharomyces** «group-2» → CH17 +83% | entity + seed ✅ | **kumu description/descriptionRu — нет** (как «Stat. group-2 superiority» / «Стат. превосходство 2-й группы») |
| **pub-gms-gfs** deprecated `10.17605/OSF.IO/P9KHU` → `10.33140/JIBF.03.01.03` | entity ✅ | **kumu status-field — нет** + **seed:81 — нет** |
| **pub-lucid-dreaming** RG `370913525` сфабрикован | entity (flag) ✅ | **seed:86 + kumu — нет** |

Плюс **patent-count «8»** сидит в kumu `description` ТОО ПНИР (как и в seed, identifiers.md,
MONEY_FLOW.md) — canon-fix 2026-07-13 (→ «7 KZ + 1 PCT») должен быть ported в `build_blueprint.py`.

→ **Миграция без upstream-fix реверсирует все 4 правки** в более богатой форме.

## Gen-entities.py — что менять (план)

| Что | Линия | Действие |
|---|---|---|
| `SEED` constant | `gen-entities.py:21` | → `KUMU = ROOT / "sources/ecosystem-map/graph/asrp_kumu.json"` |
| `parse_entities()` | L173-208 | JSON-итерация `data["elements"]`; удалить `TYPE_MAP` (L30-47) + positional `SLUGS` (L52-112) → hand-curated `id→slug` map |
| `extract_ids()` | L244-253 | structured из `registry`/`filed`/`granted`/`url` + regex на `description` для DOI |
| `render_frontmatter()` | L260-282 | добавить `title_ru` (из `labelRu`, 144/147); `status` из `elements[].status` (52) вместо hardcoded `verified` |
| `EDGE_RE` | L211 | → JSON `connections[]` с `from`/`to`/`type`/`direction` |

## Downstream

- `gen-index.py` — **без изменений** (читает frontmatter).
- `gen-llms.py:53-63` — `count_edges()` читает seed → переключить на kumu.
- `lint.py` — check (d) title_ru-gap ослабнет (3 residual: Koniku/Neurable/Paradromics).

## 🛑 Blockers (почему НЕ сейчас)

1. **3 ⚠ hand-edits будут потеряны** на наивной регенерации (whole-file `write_text` L346).
   **Mitigation:** ported в `materials/identifiers.md` caveat (e) — ✅ сделано 2026-07-13. Это
   защищает их от любой будущей регенерации независимо от source.
2. **Upstream `build_blueprint.py`** (owned by marketing ecosystem team, separate repo) должен
   получить 4 fix'а (saccharomyces, OSF-DOI, fabricated-RG, patent-count). Без этого kumu остаётся
   носителем ошибок.
3. **CI `submodules: false`** (ADR-0002 L69-70) — drift-check не может работать без checkout
   `sources/ecosystem-map`. Либо разблокировать selective-init, либо принять manual drift-check.

## Рекомендованная последовательность

1. ✅ **Теперь:** port 3 hand-edits в `materials/identifiers.md` caveat (e) — **сделано**.
2. ✅ **Теперь:** canon-fix patent-count «8→7 KZ + 1 PCT» в entity + identifiers.md — **сделано**.
3. ⏳ **Затем:** upstream-fix в `sources/ecosystem-map/graph/build_blueprint.py` (4 правки) + pin SHA.
4. ⏳ **Затем:** разблокировать CI submodule-access для ecosystem-map (workflow change).
5. ⏳ **Затем (миграция):** rewrite `gen-entities.py` per плана, update `gen-llms.py`, добавить
   `scripts/drift-check.py`, демотировать `ECOSYSTEM_GRAPH_SEED.md` в archive-snapshot, реген 147
   файлов одним изолированным коммитом.

## Вердикт

План миграции — sound. Время — **неправильное** до prerequisites 3-4. Сделать parser-swap первым
шагом — значит обменять known-good state на state, который молча реимпортирует 3 upstream
научные ошибки в более богатой форме. Prerequisites 1-2 уже выполнены в этой сессии.
</content>
</invoke>
