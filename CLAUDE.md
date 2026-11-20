@AGENTS.md

# asrp.memory — мозг компании ASRP (v2, ADR-0005)
Агрегатор знания холдинга: нейроны (`entities.yaml`), факты (`facts/`), связи (`links/`), страницы-рассказы
(`company.md`, `directions/`, `ideas/`, `projects/`, `flows/`, `people/`) + субмодули первоисточников в `sources/`.

## Навигация (протокол)
1. **Сначала `START.md`** (≤2 экрана): как отвечать, карта, правила правды.
2. Вопрос «о целом» → `company.md` → `directions/<...>.md`; или `python3 tools/recall.py "<вопрос>"`.
3. Номера/даты/статусы → `facts/<id>.yaml` (статус proven/stated/open/refuted + источник path:line).
4. Нужен первоисточник → `sources/<x>` (пустая папка: `git submodule update --init --checkout --depth 1 sources/<x>`,
   флаг `--checkout` обязателен) или `ext/<repo>` — это не папка в репо, а GitHub-репо организации (читать через `gh` или клон).
5. Старая память v1 удалена из дерева; она только в истории git: `git show d4e801b:<старый путь>`. Источник `v1:<путь>:<строка>` в факте = этот снимок.

## Правила (Conflict Rule)
- Память не канонична: конфликт с первоисточником → прав первоисточник, исправь факт (новая версия + `supersedes`).
- Trust order: живой источник > документ > ADR/решение владельца > память > архив.
- Слабые связи (`links/weak.yaml`) — гипотезы, не факты. Секреты/PII — НИКОГДА (`memory-policy.md`).
- После задачи — строка в `usage/log.jsonl` (см. START.md).
