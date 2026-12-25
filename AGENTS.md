# AGENTS.md — канон для любого AI-инструмента (v2, ADR-0005)

Кросс-инструментальный контракт `asrp.memory`. Минимален намеренно. Вход — `START.md`; формат всего —
`rules/schema.md`. `CLAUDE.md` наследует этот файл строкой `@AGENTS.md`.

## Что где (один дом у каждого знания)
- `brain/entities.yaml` — нейроны: `id` (kebab-case, стабильный, = старый slug), `kind` из закрытого словаря schema §1.
- `brain/facts/<id>.yaml` — факты: `claim · status (proven|stated|open|refuted) · source (path:line) · as_of · checked ·
  external (ok|caveat|no) · say_en · say_ru · supersedes · origin`. Ключ — внешний ID там, где он есть.
- `brain/links/strong.yaml` — курированные связи, тип из закрытого словаря (schema §3); `brain/links/weak.yaml` — гипотезы
  (вес меняет только `tools/learn.py`).
- Страницы (`pages/company.md`, `pages/directions/`, `pages/ideas/`, `pages/projects/`, `pages/flows/`, `pages/people/`) — EN, frontmatter schema §6;
  каждое число/дата/статус/ID — со ссылкой `[f:<fact-id>]`. Плейсхолдеров нет.
- `rules/speech.yaml` — правила речи наружу; `rules/lexicon.yaml` — RU→EN мост для поиска.
- RU-тексты для людей — `views/ru/` (генерируются, не править руками).

## 3 процесса
- **Query.** `START.md` → `pages/company.md`/`pages/directions/` или `tools/recall.py` → `brain/facts/` → первоисточник.
- **Write (самодостраивание, ADR-0005 D3).** Новое нейтральное (работы, события, термины, связи) — сразу, `status`
  по доказательству, `origin: agent:<дата>`, источник path:line. Изменение факта — новой версией (`supersedes`).
  Патенты, деньги, юридическое, люди, первое `external: ok` → `private/owner/proposals/` (закрытый сабмодуль, может отсутствовать; путь по ADR-0009) до «да» владельца. Проверка партии —
  другим агентом (verifier ≠ writer). Строка в `brain/usage/log.jsonl` (путь по ADR-0009).
- **Check.** Согласованность номеров/дат между файлами обеспечена устройством: каждый номер живёт в одном факте
  (`brain/facts/`), страницы ссылаются на него `[f:…]`. `python3 tools/check.py --schema` (схема, ссылки страниц, PII) · `python3 tools/check.py <файл>` (речь
  наружу) · `python3 tools/check.py --cites` (источники существуют, строки в пределах файла).
  Перед PR также: `python3 tools/build_public.py` (после любой правки `brain/facts/`: собирает публичные файлы и обновляет копию `brain/vnext/`, ADR-0014;
  вердикты по связям с переключения — события `brain/vnext-edge-events.jsonl` (`python3 tools/vnext_judge.py`), файлы в `brain/vnext-support/` — ошибка check, позднее приложение дописывает `python3 tools/vnext_switch.py --import-sidecar FILE`) · `python3 tools/check_visibility.py` (видимость) · `python3 tools/build_public.py --check` (сгенерированные
  файлы актуальны) · `python3 -m unittest discover -s tests` (все тесты; в CI их запускает `check.py --schema`) ·
  `python3 tools/page_drift.py origin/main` (строки страниц, которые цитируют изменённые факты, — перечитать).

## Законы
- Что куда (публично / `private/` / никуда) — `docs/agents/PUBLISHING.md` (ADR-0009 D10). Читать до добавления или переноса.
- PII/секреты — никогда (`rules/memory-policy.md`). Не читать `sources/legal/data-dumps`.
- Патенты: заявка ≠ выданный; заявители — физлица; «патент компании» — запрещено.
- Мерж в main — только владелец. Изменение этого файла/схемы — только через ADR.

## Именование
- id нейрона = имя файла фактов = kebab-case EN. ADR: `decisions/ADR-NNNN-<kebab-title>.md`.
