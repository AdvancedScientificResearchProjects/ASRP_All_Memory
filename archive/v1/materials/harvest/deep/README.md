---
title: "Deep-read findings of study repositories (inputs)"
title_ru: "Результаты глубокого чтения репозиториев исследований (входные данные)"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# materials/harvest/deep — входные данные глубокого чтения

**Что это.** 15 файлов `<study>.json` — сырые находки глубокого чтения репозиториев исследований (13 исследований + журнал
`asrp-science-journal` + `global-forecasting-system`). Схема: `story` (what / proven / claimed_not_proven / status_now),
`links`, `memory_gaps` (что досье памяти говорит vs что в репозитории), `notes`. Поле `commit` — коммит репозитория, на котором
сделано чтение (указатель субмодуля `sources/research-hub` может быть старше).

**Дата и метод.** 2026-11-19; чтение моделями Sonnet/Haiku по полному клону каждого репозитория; каждая цитата проверялась
точным поиском в файле. Из копий убраны потенциальные ПДн (имена участников, e-mail, поминутные данные доноров).

**Статус.** Это входные данные, НЕ канон. Факты в памяти — только после сверки с репозиторием (см. `maps/studies/<study>.md`,
раздел «Доказано / заявлено»). Конфликт: реестры `materials/` и первичный документ выше этих файлов. Обзор:
[[global-forecasting-system]] · [[hyperbolic-platform]] · [[asrp-science-journal]] (перечень досье: `maps/studies/`).
