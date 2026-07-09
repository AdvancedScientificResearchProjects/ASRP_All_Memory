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

- **2026-07-09 — CI-автоматизация настроена (Фаза 5).** Три GitHub Actions workflow в
  `.github/workflows/` (описание — `.github/workflows/README.md`): `regen.yml` (регенерация
  `index.md`/`llms.txt` через `scripts/gen-index.py`+`scripts/gen-llms.py` при push в `main` по
  путям курируемого слоя, защита от петли двойная — path-фильтр без index.md/llms.txt + `[skip
  ci]` в коммите бота), `lint.yml` (запуск `scripts/lint.py` на PR+push, неблокирующий
  `continue-on-error: true` из-за известных 27 битых wikilinks/31 сироты — задокументировано в
  workflow, как сделать блокирующим позже — тоже), `bump-submodules.yml` (ручной+еженедельный
  bump gitlink-указателей `sources/*` без клонирования байт через новый `scripts/bump-
  submodules.py` + `gh api .../commits/HEAD`; требует секрет `SUBMODULE_PAT` — org-scoped
  fine-grained PAT с read-доступом к приватным репо; guard-шаг делает workflow no-op, если
  секрет не настроен, вместо падения). Ни `context/`, ни entity-страницы, ни записи
  `.gitmodules` не тронуты — только новый `scripts/bump-submodules.py` и `.github/workflows/*`.
