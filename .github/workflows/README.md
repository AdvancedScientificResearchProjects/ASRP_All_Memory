# CI workflows — asrp.memory

Четыре GitHub Actions workflow, все переиспользуют существующие `scripts/*.py` (не дублируют логику
генерации/линта/верификации).

## `regen.yml` — регенерация `index.md` + `llms.txt`

- **Триггер:** `push` в `main` по путям курируемого слоя (`maps/**`, `materials/**`,
  `_taxonomy.md`, `AGENTS.md`, `decisions/**`, `.gitmodules`, `scripts/**`).
- **Шаги:** checkout без субмодулей (`submodules: false` — генерация читает только frontmatter
  `.md` + `.gitmodules`, содержимое субмодулей не нужно) → `python3 scripts/gen-index.py` →
  `python3 scripts/gen-llms.py` → если `index.md`/`llms.txt` изменились, коммит от лица
  `github-actions[bot]` с `[skip ci]` в сообщении и push в `main`.
- **Защита от бесконечного цикла (двойная):**
  1. path-фильтр триггера НЕ включает `index.md`/`llms.txt` — коммит бота сам по себе не
     подходит под фильтр;
  2. сообщение коммита бота содержит `[skip ci]` — GitHub Actions не запускает вообще никакой
     workflow для коммитов с этой меткой.

## `lint.yml` — целостность курируемого слоя

- **Триггер:** `pull_request` (любая ветка) + `push` в `main`.
- **Шаги:** checkout без субмодулей → `python3 scripts/lint.py`, вывод пишется в job summary.
- **Режим: неблокирующий.** Шаг запуска `lint.py` помечен `continue-on-error: true`. Причина:
  на момент настройки CI известны осознанные пробелы — 27 битых wikilinks (заглушки на будущий
  контент вне графа-seed: курсы/пресса/глоссарий) и 31 "сирота" (cross-cutting сущности без
  единого навигационного кластера — person·team/external, legal-entity, часть outreach/funding).
  См. `log.md` за 2026-07-09 и вывод самого `lint.py` для деталей.
- **Как сделать блокирующим позже:** когда пробелы закрыты (или зафиксирован ожидаемый baseline
  исключений), убрать `continue-on-error: true` у шага `Run lint.py` в `.github/workflows/lint.yml`.
  Если нужен baseline (не "0 проблем", а "не больше N известных"), обернуть вызов `lint.py` в
  скрипт, который сравнивает счётчики категорий с зафиксированным порогом и возвращает ненулевой
  exit code при превышении — сам `lint.py` намеренно всегда возвращает 0 (это отчётный линт, см.
  его докстринг), так что gate должен быть отдельным слоем поверх, а не правкой самого скрипта.

## `bump-submodules.yml` — обновление указателей субмодулей

- **Триггер:** `workflow_dispatch` (ручной запуск) + `schedule` (еженедельно, пн 06:00 UTC).
- **Требует секрет `SUBMODULE_PAT`** (может быть НЕ настроен — workflow это безопасно
  обрабатывает, см. ниже):
  - Почти все 39 из 40 субмодулей в `sources/` — приватные репозитории организации
    `AdvancedScientificResearchProjects` с `update = none` (см. `.gitmodules`, корневой
    `README.md`). Штатный `GITHUB_TOKEN` видим только этому репозиторию и не даёт read-доступа
    к другим приватным репо организации.
  - **Что создать:** fine-grained personal access token
    (https://github.com/settings/personal-access-tokens) с `Resource owner` =
    `AdvancedScientificResearchProjects`, `Repository access` = все репозитории организации (или
    явный список приватных `sources/*` репо), `Permissions` → `Contents: Read-only`,
    `Metadata: Read-only`. Сохранить как Actions secret `SUBMODULE_PAT` в этом репозитории.
  - **Guard-шаг** в начале workflow проверяет `secrets.SUBMODULE_PAT`: если не задан — пишет
    понятное предупреждение (`::warning::`) и завершается успешно (no-op), остальные шаги
    условно пропускаются (`if: steps.guard.outputs.has_pat == 'true'`). Workflow безопасен и без
    секрета — просто ничего не делает.
- **Механика bump (без клонирования байт):** `scripts/bump-submodules.py` резолвит relative URL
  из `.gitmodules` (`../repo.git`) в `owner/repo` того же org, запрашивает
  `gh api repos/<owner>/<repo>/commits/HEAD` (нужен `SUBMODULE_PAT` с read-доступом), и если SHA
  отличается от текущего gitlink — обновляет запись через
  `git update-index --cacheinfo 160000,<sha>,<path>` (только запись в git-дереве, не тянет
  содержимое). После bump перегенерирует `index.md`/`llms.txt` (`scripts/gen-index.py` +
  `scripts/gen-llms.py`) и коммитит изменения (с `[skip ci]`), если указатели/файлы сдвинулись.

## `freshness.yml` — еженедельная сверка внешних ID (M2)

- **Триггер:** `workflow_dispatch` (ручной) + `schedule` (еженедельно, пн 07:00 UTC, через час после bump).
- **Шаги:** checkout без субмодулей (verify читает `materials/*.md` основного репо) →
  `python3 scripts/verify-freshness.py` (проверяет DOI/ORCID/ROR/copyright/Companies-House против живых
  реестров через doi.org/Crossref/copyright.gov, read-only) → при НОВОМ мёртвом ID (exit≠0, вне
  `KNOWN_DEAD`-allowlist) открывает issue с меткой `freshness` и роняет job для видимости сигнала.
- **Секреты НЕ требуются** (публичные API через curl). READ-ONLY: канон не мутируется; на смерть ID →
  человек заводит update-patch через skill `ingest` (ADR-0002 «M1 раньше M2»). Реализует M2 (freshness).
