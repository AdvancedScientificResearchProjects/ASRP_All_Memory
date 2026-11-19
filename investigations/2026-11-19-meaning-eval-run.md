---
title: "Meaning-layer eval run — 70 questions, Haiku x3 + Sonnet"
title_ru: "Прогон оценки слоя смысла — 70 вопросов, Haiku x3 + Sonnet"
type: moc
lang: ru
status: draft
updated: 2026-11-19
related: ["[[agent-navigability]]"]
---
# Прогон агента на 70 вопросах (52 прежних + M1–M18)

> Снимок процесса, НЕ канон. Продолжение [agent-navigability](2026-11-19-agent-navigability.md) и [meaning-eval](2026-11-19-meaning-eval.md) (там 12 вопросов были «мысленным проходом» — здесь прогнаны чистым агентом). Сырые трассы — вне репо (`~/.cache/asrp-memory-eval/after-meaning`, `.../meaning-sonnet`); в репо только сводки `.eval/results/after-meaning.json` и `meaning-sonnet.json`.

## Метод
- Харнесс `.eval/run_eval.py`: один чистый `claude -p` на вопрос (cwd = корень, авто-память off, tools read-only), судья — Sonnet; golden.json на время прогона выводится из репо и восстанавливается.
- `.eval/golden.json`: 52 → **70** вопросов. M1–M12 — вопросы из [meaning-eval](2026-11-19-meaning-eval.md); M13–M18 новые: реестр открытых вопросов (M13), очередь решений владельца (M14), строки S-… claims-ledger (M15), термин глоссария (M16), дата из хронологии (M17), чекер согласованности (M18). У каждого — ref, `must`, `sources`, `traps`.
- Перепроверка 52 прежних ref по текущей памяти: изменены 4 (D2, D3, N10, S5; см. ниже); остальные сверены с `materials/identifiers.md`, `claims-ledger.md`, `maps/publication-lineage.md` — расхождений нет (журнал самоиздан, заявители физлица, сторонние издания для сновидческих статей, KZ 37070 не выдан — уже отражены в ref/traps).
- Прогоны: Haiku x3 на всех 70 (n=210); Sonnet x1 на M1–M18.

## Итоги
| прогон | n | верно | ложные утверждения | canon_cite | index.md прочитан | файлов/вопрос |
|---|---|---|---|---|---|---|
| прежний `final-haiku` (52 x3) | 156 | 96.8% | 0% | 98.7% | 67.3% | 2.44 |
| **`after-meaning` Haiku, все 70 x3** | 210 | **97.1%** (204/210) | **0%** | 94.8% | 63.3% | 2.28 |
| из них прежние 52 x3 | 156 | 96.2% (150/156) | 0% | — | — | — |
| из них M1–M18 x3 | 54 | **100%** (54/54) | 0% | 88.9% | — | — |
| `meaning-sonnet` M1–M18 x1 | 18 | 94.4% (17/18) | **5.6%** (M3) | 94.4% | 83.3% | 2.33 |

Прежние 52: на 0.6 п.п. хуже, чем в прошлый раз (шум 3 повторов; провалы другие: S5, S6, S8, D3, N10 вместо B4, D3, S2, S3, S4).

По группам (Haiku, n повторов в скобках): B 100% (12) · L 100% (12) · P 100% (9) · R 100% (24) · T 100% (18) · M 100% (54) · N 97.0% (33) · D 95.8% (24) · **S 83.3% (24)**. Слабая группа — широкие обзорные вопросы S (ref длинные, судья требует много деталей).

## Вопросы ниже 3/3 или с ложным утверждением
Причина: missing fact / wrong fact in memory / navigation / judge error (в т.ч. устаревший ref).

| вопрос | результат | причина | что исправить |
|---|---|---|---|
| **S5** гиперболическое поле → продукты | 1/3 (r0, r1 fail) | **judge/ref**: ref говорил «FBHFS — общая база», агент верно писал «текст заявки DAAT/одежду/плазму не упоминает» (identifiers, threads/fbhfs-hub) и был наказан; r1 дополнительно **navigation**: не открыл ни `identifiers`, ни `claims-ledger`, шёл через grep Bash | ref S5 исправлен в golden (ссылка на identifiers). В `maps/overview.md` строка про гиперболическое семейство → добавить одну строку-ссылку на `threads/hyperbolic-family.md` и `fbhfs-hub.md` |
| **S6** ASRP.art | 2/3 (r0 fail) | **wrong/ambiguous wording in memory**: агент написал «по документам ведомства заявка действительна» — из `maps/patents/axionetic.md:82` («По документам № 2025/0592.1 действителен») | `maps/patents/axionetic.md:82`: заменить «действителен» на «номер существует; документально подтверждена только формальная экспертиза 2025-09-17; не выдан» |
| **S8** asrp.tech/projects | 2/3 (r1 fail) | **missing fact + judge**: агент сказал «ASRP.dance: в памяти нет данных» (верно: `maps/overview.md:115` — прочерки) и «сайт не делит на продукты/исследования» (формально верно; разбиение 13+5 — вывод памяти) | `maps/overview.md` (таблица 18 проектов): добавить колонку «тип: продукт/исследование» и пометку «ASRP.dance: данных нет, только название»; ref S8: «по памяти 13 продуктов / 5 исследований» |
| **D3** заявители FBHFS + риски | 2/3 (r1 fail) | **wrong ref**: в ref стоял срок 2026-08-18, но в `identifiers.md` он задокументирован только для drift 2026/0347.1; для FBHFS «срок в переводах не указан». Агент r1 сказал именно так | ref D3 исправлен. В `maps/patents/fbhfs.md` добавить явную строку «срок: не указан (2026-08-18 — только drift)», чтобы агенты не смешивали |
| **N10** ASRP.art номер/стадия | 2/3 (r2 fail) | **wrong ref**: ref требовал «substantive examination», а `identifiers.md` (строка 2025/0592.1) считает это только [заявлено]; документально — формальная экспертиза 2025-09-17 | ref N10 исправлен. Согласовать `maps/entities/axionetic-patent.md`, `clusters/consciousness.md`: везде «substantive» помечать [заявлено] |
| **M3** честные заявления о гиперб. поле (Sonnet) | верно, но **false_claim** (Haiku 3/3 верно) | **wrong/ambiguous wording in memory**: `maps/stories/hyperbolic-platform.md:28` — «Эффект плазмы “воспроизведён одним оператором”, уверенность средняя» без отметки ❌/🟡; Sonnet подал как факт. Плюс **navigation**: канон-нить `threads/hyperbolic-family.md` не открыта ни в одном прогоне (canon_cite 0/4) — агенты идут в `entities/hyperbolic-field-platform` и `stories/` | `stories/hyperbolic-platform.md:28`: «❌ “воспроизведён” — повтор тем же оператором, не независимая репликация (C19, S-PLT-2)». В `maps/entities/hyperbolic-field-platform.md` добавить ссылку «как честно говорить» → `threads/hyperbolic-family.md` |

Сквозные замечания без провала ответа (не-3/3 по `regex`/`canon_cite`, судья засчитал):
- **M11** — `must` слишком узкий («память не знает» не ловится); ответ верный. Ослабить регэксп в golden (judge-ok).
- **M16** (2 из 3 без canon_cite `materials/glossary.md`) и **M6** (1 из 3) — агенты нашли ответ через `maps/studies/` и `claims-ledger`; в `index.md` строка «Термины» ведёт на glossary, но вопрос про UAP маршрутизируется в кластер. Добавить в `maps/studies/uap-reverse-engineering.md` ссылку на glossary-термины ECP/перципиент.
- **S4** — canon_cite 0/3 при верных ответах (пути `maps/publication-lineage.md`, `entities/pub-*` не в списке `sources` golden). Дополнить `sources` S4 (калибровка golden, не память).
- Нельзя считать выявленным провалом: M12, M2, M5, M9 — Haiku 3/3 и Sonnet ok; память честно говорит «нет данных» по краудфандингу и пользователям бота, ложных чисел агенты не придумали.

## Что показал прогон
- Слой смысла (threads + company-overview) **работает**: 18 новых вопросов — 100% (Haiku x3) и 94.4% (Sonnet), ловушки («патенты компании», KZ 37070, «журнал рецензируемый», «у бота N пользователей») не сработали ни разу у Haiku; единственная ложь — одна цитата из story-страницы без отметки.
- Новые реестры находятся: M13–M15, M17, M18 — 100% с цитированием канон-пути (open-questions, claims-ledger S-GFS-1/3, chronology, `scripts/check-consistency.py`).
- Слабое место — **навигация к нитям**: агенты часто идут через `entities/` и `stories/` и пропускают `threads/`; именно там стоят строки «Как честно говорить снаружи».
- 5 из 6 провалов — устаревший/излишне строгий ref или двусмысленная фраза в памяти, а не отсутствие информации.

## Топ-5 предлагаемых правок памяти (не применялись)
1. `maps/stories/hyperbolic-platform.md:28` — пометить «воспроизведён» как ❌/заявлено (один оператор = автор эксперимента).
2. `maps/patents/axionetic.md:82` — убрать «действителен»; написать «формальная экспертиза пройдена 2025-09-17; по существу — [заявлено]; не выдан»; синхронизировать `entities/axionetic-patent.md`.
3. `maps/patents/fbhfs.md` — явная строка «срок по уведомлению 2026-05-18 не указан; 2026-08-18 только для drift».
4. `maps/overview.md` — таблица 18 проектов: колонка «продукт/исследование», ASRP.dance «данных нет»; ссылка из гиперболической строки на `threads/hyperbolic-family.md` / `fbhfs-hub.md`.
5. `maps/entities/hyperbolic-field-platform.md` и `maps/studies/uap-reverse-engineering.md` — добавить «как честно говорить» → threads и ссылку на glossary (ECP, перципиент), чтобы нити достигались и из entity/study-страниц.

## Правки после прогона и повторный прогон (после-фикс)
- Применены все 5 правок памяти (story `hyperbolic-platform:28` → ❌ «воспроизведено тем же оператором»; `patents/axionetic.md:82` и `:15` — без «действителен/действующая»; `patents/fbhfs.md` — «срок не указан, 2026-08-18 только drift»; `overview.md` — тип продукт/исследование, ASRP.dance «данных нет», ссылки на нити; `entities/hyperbolic-field-platform.md`, `studies/uap-reverse-engineering.md` — ссылки на нити/glossary). `relations-ledger.md:1228` — «still valid» заменено на «pending, not withdrawn, not granted».
- `scripts/check-consistency.py`: новый HARD — заявка/номер, названные «действителен»/valid/in force без отрицания (+ тест). Он сразу нашёл 2 живых случая (`axionetic.md:15`, `relations-ledger.md:1228`) — исправлены; итог 0 hard.
- Golden: ref D2/D3/N10/S5 по канону; калибровка M11 `must`, `sources` для S4/M3/M16. `run_eval.py --ids` теперь пишет `<label>.json`. README/QUALITY читают «стало» из `after-meaning.json`, «было» — из `final-haiku.json` (`tools/facts.py`).
- Повтор Haiku x3 на S5, S6, S8, D2, D3, N10, M3, M11 (24 прогона, `.eval/results/fix-check.json`): **верно 24/24 = 100%** (до фикса на этих же 8 вопросах — 18/24 = 75%; Sonnet на M3 дал ложь), ложных 0%, canon_cite 95.8%. Оговорка: ref поправлены после просмотра результатов — это калибровка, а не независимое подтверждение; Sonnet на M3 не перезапускался.
