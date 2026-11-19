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

## Следующий шаг (сессия прервана лимитом 2026-11-19)
1. golden-v2.json (W1–W20) написан и проверен provenance-auditor — готов. Открыто: KZ 37070 «не подтверждён»,
   статус drift (кабинет vs README), реестры Florida/ТОО — STATED.
2. Baseline 70×3 Haiku на v1 — `.eval/results/base-v1-70-haiku.json`: 82.9%, но почти все провалы в повторе r2 (вероятно, обрыв по лимиту API) — r2 НЕ валиден: удалить трассы `~/.cache/asrp-memory-eval/base-v1-70-haiku/*.r2.jsonl` с пустым ответом и перезапустить (харнесс докачает). Ещё нужно: W1–W20 ×3 Haiku + Sonnet ×1 на v1:
   `python3 .eval/run_eval.py base-v1-w20-haiku --gold .eval/golden-v2.json --reps 3 --repo ~/Projects/asrp/asrp.memory`.
3. Опись: бриф готов `~/.cache/asrp-memory-v2/inventory/BRIEF.md`; запустить 7 Haiku-агентов по группам
   (A исследования-ext, B бизнес/юр/патенты, C школа/курсы, D1 hyperbolic-*, D2 прочие studies+journal,
   E медиа/пресса/сайты, F DENIS_BANCHENKO_WORKSPACE+documents), затем слить в registry-dirs.tsv.
