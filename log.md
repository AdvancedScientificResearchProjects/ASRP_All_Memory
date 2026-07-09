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

- **2026-07-09 — машинный слой сгенерирован (Фаза 3).** `scripts/gen-entities.py` спарсил
  `ECOSYSTEM_GRAPH_SEED.md` → 147 entity-страниц `maps/entities/<slug>.md` (256 типизированных
  связей, frontmatter по П2 `context/10-appendices.md`). `scripts/gen-index.py` собрал `index.md`
  (мастер-каталог по кластерам/типам + обход `.gitmodules` через `scripts/submodule_walk.py`,
  graceful degradation для приватных/неинициализированных субмодулей). `scripts/gen-llms.py`
  собрал `llms.txt` (входная дверь агента). `scripts/lint.py`: 27 битых wikilink (заглушки
  Фазы 1 на будущий контент вне графа-seed — курсы/пресса/концепты, известный пробел, не чинится
  генерацией из графа), 57 сирот → 26 автопривязано к своему кластерному MOC по типу
  (channel/tooling-class), 31 осталось как cross-cutting (person/legal-entity/outreach без
  единого навигационного кластера — ожидаемо), 3 patent без внешнего id (Kazpatent-заявки без
  присвоенного номера в seed), 34 project/publication без `title_ru` (нет русской пары в seed).
  Ничего не выдумано сверх seed; `context/`, `.gitmodules`, курируемый «мозг» Фазы 1 не менялись.

- **2026-07-09 — инициализация курируемого слоя (Фаза 1).** Создан «мозг» `asrp.memory`:
  `AGENTS.md` (схема + Ingest/Query/Lint), `CLAUDE.md`, `memory-policy.md`, `_taxonomy.md` (16 типов),
  `decisions/ADR-0001`, реестры `materials/` (identifiers, chronology, glossary, channels,
  partnerships-registry), карты `maps/home.md` + 6 кластеров. Источник истины — `context/*` +
  `ECOSYSTEM_GRAPH_SEED.md`. Субмодули (`sources/`) и entity-страницы (`maps/entities/`) — следующие фазы.
