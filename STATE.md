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

## Следующий шаг (сессия прервана лимитом 2026-11-20)
1. Замер «после» №1 (коммит f3d6204, ДО ревью-правок): 70 старых Haiku 87.1% (v1 96.2%); W20 Haiku 51.7% (v1 53.3%),
   ложь 11.7%; Sonnet 60%. Причины разобраны: (а) баг харнесса — брался последний `result` (заметка о фоновом grep), исправлен
   (`answer = max(answers, key=len)`, кэш судьи по хэшу); (б) смысл обзора (6 кластеров, 18 проектов) потерян → добавлены
   `projects/portfolio.md` и раздел в company.md; (в) находки B1/B2 внесены в страницы; (г) факты LLC/ТОО ослаблены до stated;
   (д) эталоны B4, M18 перекалиброваны (принимают v1 и v2); (е) START: поиск без sources/, лог только при праве записи.
2. Переоценка (--rescore) упала на лимите — результаты НЕ сохранены. Повторить:
   `--rescore` для base-v1-70-haiku, base-v1-w20-haiku/-sonnet (v1 с исправленным харнессом), затем НОВЫЙ прогон v2:
   `git -C ~/Projects/asrp/asrp.memory checkout --detach feat/memory-v2` → run_eval v2b-70-haiku / v2b-w20-haiku / v2b-w20-sonnet
   (`--repo ~/Projects/asrp/asrp.memory`, W20 gold: ~/.cache/asrp-memory-eval/golden-v2.copy.json) → checkout main.
3. Засеять usage (`tools/seed_usage.py .eval/results/v2b-*.json --write` → `tools/learn.py --write`).
4. MORNING-REPORT «было → стало», push ветки + PR (НЕ мержить).
