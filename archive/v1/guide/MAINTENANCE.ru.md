**[English](MAINTENANCE.md) | Русский**

[← asrp.memory](../README.ru.md) · [Индекс руководства](README.ru.md)

<div align="center">

# Обслуживание: как память держат в порядке

</div>

## Ритуал записи

Preflight — прочитай `index.md` и нужный раздел. После значимой работы — обнови наименьший релевантный файл (entity / реестр / `log.md`), не пиши память для транзиентных изменений. Полный процесс — в `memory-policy.md` (Write Pattern, After-Work Update Prompt).

В [`AGENTS.md`](../AGENTS.md) определены три процесса:

- **Ingest.** Новое знание: определи `type` и `cluster`, напиши или обнови наименьший релевантный файл (entity-страницу или реестр `materials/`), ключуй по внешнему ID, добавь минимум один wikilink в MOC (нет сирот), допиши строку в [`log.md`](../log.md). Механика: запись находки, затем её дом, затем готовый патч в канон с аппрувом владельца (`investigations/2026-07-14-m1-cheap-ingest-design.md`).
- **Query.** Вопрос идёт в `index.md`, затем в карту кластера, затем на entity-страницу; bulk-контент — через стаб источника (см. [Навигация](NAVIGATION.ru.md)).
- **Lint.** Frontmatter валиден по схеме, `type` из словаря, нет битых wikilinks и сирот, реестры ключуются по внешним ID, пары EN/RU не разошлись по `updated` (см. [Качество](QUALITY.ru.md)).

Долговременные выводы коммитятся в `log.md` или `decisions/`. Секреты и PII студентов — никогда (см. [Безопасность](SECURITY.ru.md)).

## CI-workflow

Четыре workflow в [`.github/workflows/`](../.github/workflows/README.md), все переиспользуют скрипты из `scripts/`:

| Workflow | Что делает | Триггер |
|---|---|---|
| `regen.yml` | регенерирует `index.md` и `llms.txt` | push в `main` по путям курируемого слоя |
| `lint.yml` | запускает `scripts/lint.py`, неблокирующе | pull request, push в `main` |
| `bump-submodules.yml` | двигает зафиксированные указатели субмодулей; нужен `SUBMODULE_PAT` | вручную, еженедельно по понедельникам 06:00 UTC |
| `freshness.yml` | сверяет внешние ID с живыми реестрами, только чтение | вручную, еженедельно по понедельникам 07:00 UTC |

## Пересборка этой витрины

Главная страница и руководство строятся из данных, а не набираются вручную. Из корня репозитория:

```
python3 tools/build_facts.py          # посчитанные числа в README*.md и guide/*.md, дерево папок
python3 tools/build_visuals.py        # SVG-баннер, диаграммы и иконки в guide/assets/
python3 tools/build_readme_excerpts.py  # выдержки на главной из страниц руководства
python3 tools/build_legacy_map.py     # прежние якоря заголовков над разделами README
python3 tools/verify_no_loss.py       # ничего из архивного README не потеряно
python3 -m unittest discover -s tests
```

`tools/ci/verify.yml` — готовый workflow, который гоняет тесты и проверяет, что сгенерированные файлы закоммичены как собраны; он лежит в `tools/ci/` и не включён, пока его не скопируют в `.github/workflows/` (для пуша нужен токен с правом `workflow`). Прежний README сохранён дословно в [`archive/`](../archive/README_2026-11-19_pre-marketing-update.md); `tools/verify_no_loss.py` сверяет с новыми страницами каждый якорь заголовка, ссылку, URL, строку таблицы, число, дату, code span и фрагмент текста из него, а каждое осознанное отклонение — записанный waiver с причиной в `tools/waivers.json`.
