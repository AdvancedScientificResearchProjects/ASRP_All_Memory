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
| 0 подготовка + замер «до» | ✅ | golden-v2 (W1–W20), baseline: 70 → 96.2% Haiku; W20 → 53.3% Haiku / 60% Sonnet (15% ложь) |
| 1 опись | ✅ | 25 705 файлов / 541 каталог решены; `coverage/`; 35 внешних репо в `~/.cache/asrp-memory-v2/ext` |
| 2 схема | ✅ | `schema/README.md` §1–8; закон AGENTS.md/CLAUDE.md переписан; START.md |
| 3 миграция ядра | ✅ | 650/650 строк реестров v1 покрыты (losscheck); факты сверены provenance-аудитом |
| 4 смысл и дыры | ✅ | 55 страниц (company, 4 направления, ideas, projects, 8 потоков, people); +181 факт, аудит, правка ссылок |
| 5 мозг | ✅ (часть) | weave 468 + B1 lineage (44 strong/24 weak) + B2 cross (14/49); recall (RU→EN), learn. Не сделано: засеять usage-лог |
| 6 виды и инструменты | ✅ | gen_views (EN+RU, 5 брифов), check --schema/--cites/текст, identifiers |
| 7 чистка | ✅ | archive/v1 (git mv), REDIRECTS 453/453, CI переписан, README 1 экран |
| 8 замер «после» + ревью | в работе | eval в основном checkout (detached на ветке!), 2 adversarial-ревьюера → `~/.cache/asrp-memory-v2/review/` |
| 9 сон | — | |

## ВНИМАНИЕ
Основной checkout `~/Projects/asrp/asrp.memory` во время замера «после» стоит в detached HEAD на ветке.
После замера: `git -C ~/Projects/asrp/asrp.memory checkout main`.

## Следующий шаг
Итоги eval → MORNING-REPORT; исправить находки ревью (FIX → REVERIFY); засеять usage/log.jsonl из трасс eval → learn.py;
вопросы B1/B2 → QUESTIONS-FOR-OWNER; push ветки + PR (без мержа).
