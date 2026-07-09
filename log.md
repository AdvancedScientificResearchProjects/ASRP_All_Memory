---
title: "Work Log"
title_ru: "Журнал работ"
type: moc
lang: ru
status: verified
updated: 2026-07-09
---

# log.md — append-only журнал

Датированный журнал ingest/изменений курируемого слоя. Только append, новые записи сверху.
Не писать сюда транзиентное — только durable-вехи.

- **2026-07-09 — инициализация курируемого слоя (Фаза 1).** Создан «мозг» `asrp.memory`:
  `AGENTS.md` (схема + Ingest/Query/Lint), `CLAUDE.md`, `memory-policy.md`, `_taxonomy.md` (16 типов),
  `decisions/ADR-0001`, реестры `materials/` (identifiers, chronology, glossary, channels,
  partnerships-registry), карты `maps/home.md` + 6 кластеров. Источник истины — `context/*` +
  `ECOSYSTEM_GRAPH_SEED.md`. Субмодули (`sources/`) и entity-страницы (`maps/entities/`) — следующие фазы.
