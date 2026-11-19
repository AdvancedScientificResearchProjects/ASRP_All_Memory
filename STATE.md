# STATE — сборка asrp.memory v2 (ADR-0005)

Ветка `feat/memory-v2`, worktree `~/Projects/asrp/asrp.memory-v2`. Основной checkout `~/Projects/asrp/asrp.memory`
остаётся на `main` (там скачаны субмодули; eval «до» гоняется по нему). Внешние репо охвата D5 — неглубокие клоны
в `~/.cache/asrp-memory-v2/ext/<repo>` (LFS не тянется), в памяти цитируются как `ext/<repo>/path:line`.

## Законы сессии (сверх PROMPT-memory-build.md)
- **Ничего не мержить** (владелец 2026-11-19: «только не мерджи, я утром проверю все пулл реквесты»). Только ветки/PR.
- Пины субмодулей не двигать (волна 3 могла быть активна).

## Фазы
| фаза | статус | итог |
|---|---|---|
| 0 подготовка + замер «до» | в работе | ветка, ADR accepted, run_eval `--gold/--repo`, golden-v2 (20 W-вопросов, проверка эталонов), baseline 70×3 Haiku идёт |
| 1 опись | в работе | `tools/coverage.py` → `coverage/registry-dirs.tsv` (25 705 файлов, 541 каталог); классификация каталогов Haiku-агентами |
| 2 схема | — | |
| 3 миграция ядра | — | |
| 4 смысл и дыры | — | |
| 5 мозг | — | |
| 6 виды и инструменты | — | |
| 7 чистка | — | |
| 8 замер «после» + ревью | — | |
| 9 сон | — | |

## Следующий шаг (обновлено 2026-11-20)
- В работе: eval «до» (70×3 Haiku докачка r2 → W20×3 Haiku → W20 Sonnet; итоги в `.eval/results/base-v1-*.json`);
  опись — 7 Haiku-агентов (A,B,C,D1,D2,E,F) → `~/.cache/asrp-memory-v2/inventory/<G>.tsv` + `<G>-gaps.md`;
  миграция — 3 Sonnet-агента (M1 identifiers/partners/channels, M2 claims/open-questions, M3 chronology/glossary/repos)
  → `~/.cache/asrp-memory-v2/migrate/<M>/` (бриф `migrate/BRIEF.md`).
- Готово: `schema/README.md` (черновик), `entities.yaml` (206 из v1), `tools/recall.py`, `tools/learn.py`,
  `tools/merge_staging.py`, `tools/losscheck.py` (698 строк реестров v1 к покрытию).
- Дальше: слить staging (`merge_staging.py ... --write`) → verifier-агент по фактам (proven без первоисточника →
  stated) → losscheck = 0 → миграция страниц maps/entities, studies, patents, courses (M4–M6, с дедупом против
  facts/) → слить опись в registry-dirs.tsv → Фаза 4.
