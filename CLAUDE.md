@AGENTS.md

# asrp.memory — мозг компании ASRP (v2, ADR-0005)
Агрегатор знания холдинга: нейроны (`brain/entities.yaml`), факты (`brain/facts/`), связи (`brain/links/`), страницы-рассказы
(`pages/company.md`, `pages/directions/`, `pages/ideas/`, `pages/projects/`, `pages/flows/`, `pages/people/`) + субмодули первоисточников в `sources/`.

## Навигация (протокол)
1. **Сначала `START.md`** (≤2 экрана): как отвечать, карта, правила правды.
2. Вопрос «о целом» → `pages/company.md` → `pages/directions/<...>.md`; или `python3 tools/recall.py "<вопрос>"`.
3. Номера/даты/статусы → `brain/facts/<id>.yaml` (статус proven/stated/open/refuted + источник path:line).
4. Нужен первоисточник → `sources/<x>` (в основном закрытые сабмодули, могут отсутствовать; `private/` — закрытый модуль, ADR-0009) (пустая папка: `git submodule update --init --checkout --depth 1 sources/<x>`; для `sources/research-hub/studies/<study>` после этого ещё `git -C sources/research-hub submodule update --init --checkout --depth 1 studies/<study>`,
   флаг `--checkout` обязателен) или `ext/<repo>` — это не папка в репо, а GitHub-репо организации (читать через `gh` или клон).
5. Старая память v1 удалена из дерева; она только в истории git: закрытый модуль хранит ссылки; в публичных фактах такой источник показан как `closed ASRP materials`.

## Правила (Conflict Rule)
- Память не канонична: конфликт с первоисточником → прав первоисточник, исправь факт (новая версия + `supersedes`).
- Trust order: живой источник > документ > ADR/решение владельца > память > архив.
- Слабые связи (`brain/links/weak.yaml`) — гипотезы, не факты. Секреты/PII — НИКОГДА (`rules/memory-policy.md`).
- После задачи — строка в `brain/usage/log.jsonl` (см. START.md).
