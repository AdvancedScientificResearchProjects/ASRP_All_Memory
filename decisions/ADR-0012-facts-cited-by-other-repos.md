---
title: "ADR-0012 — Facts cited by other repositories: stable anchors, value and unit"
title_ru: "ADR-0012 — Факты, на которые ссылаются другие репозитории: постоянные якоря, значение и единица"
type: moc
lang: ru
status: accepted
related: ["[[ADR-0005-memory-v2-brain]]", "[[ADR-0009-visibility-public-memory]]", "[[ADR-0011-generated-public-presentation]]"]
updated: 2026-12-21
---

# ADR-0012 — Факты для других репозиториев

**Статус:** accepted 2026-12-21 (решение владельца; предложено 2026-12-21). Основание — решение владельца 2026-12-21: маркетинг (ASRP_Ecosystem_Marketing)
ссылается на факты памяти, сверяет с ними свои числа в CI и позже строит ключевые числа из фактов.

## Решения
**D1. Постоянный адрес факта.** `tools/build_public.py` пишет `docs/facts/<neuron>.md`: каждый публичный факт под
якорем `#<fact-id>`. Адрес: `https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory/blob/main/docs/facts/<neuron>.md#<fact-id>`.
id факта не меняется; новая версия называет старую в `supersedes`, якорь остаётся тем же.

**D2. Машинная форма.** У каждого факта в `docs/data/memory.json`: `id, neuron, claim, status, as_of, checked,
external, say_en, say_ru, source, source_url, value, unit, amount_public, supersedes, url`. Описание полей лежит в
`meta.fact_fields`, шаблон адреса — в `meta.fact_url`. Другие репозитории закрепляют коммит памяти и берут файл
оттуда, а не с `main`.

**D3. Поля `value` и `unit`** (схема 2.2, необязательные). Главное число утверждения и его единица. Ставятся у
фактов, которые цитируют другие репозитории. Число в `claim` и `value` должно совпадать. Деньги — только с
`amount_public: true` (ADR-0009 V4).

**D4. Модели — не факты о стоимости.** Оценки (стоимость замещения, сценарии) записываются как `stated` со словом
«модель» или «оценка» в `claim`; `say_en/say_ru` тоже так говорят.

## Последствия
- Плюс: маркетинг и другие витрины ссылаются на один дом числа; CI маркетинга ловит расхождения.
- Минус: переименовать факт теперь дорого: ссылки снаружи. Поэтому id не меняют, только версии.

## Открыто → владельцу (решено: accepted 2026-12-21, решение владельца)
1. Принять D1–D4?
