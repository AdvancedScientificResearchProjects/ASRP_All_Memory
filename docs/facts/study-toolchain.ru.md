**[English](study-toolchain.md) | Русский**

[Карта памяти ASRP](../../README.ru.md) › [Реестр фактов](../../views/ru/claims.md) › **Карточка фактов**

# Общий инструментарий исследований (провайдеры, набор рисунков, слепой протокол, реестр агентов) — факты

Карточка сформирована автоматически. Статус «задокументировано» означает, что утверждение есть в документе. Поддержка источников показывает, в какой мере прочитанные материалы подтверждают формулировку. Для цитирования выбирайте записи, разрешённые для внешнего использования. Сохраняйте указанные оговорки и приводите дату факта. Дата проверки и срок следующей проверки указаны отдельно.

<a id="f-study-toolchain.blind-photo-protocol"></a>
<a id="study-toolchain.blind-photo-protocol"></a>

### `study-toolchain.blind-photo-protocol`

Из слепых тестов по фото растений и дрожжей только в растительном есть зеркальное отражение кадра для контроля позиционного смещения.

- **Статус:** задокументировано · **поддержка источников:** подтверждает частично · **дата факта:** 19 ноября 2026 г. · **проверено:** 24 декабря 2026 г. · **внешнее использование:** разрешено
- **Источник:** https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/739c269cbdd5aeaa1014d0cd55db9d33f5e16b08/scripts/llm_analysis/run_blind_panel.py#L9
- **Также:** <https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/ed9d059569a8ead0122d44e25c430f5781bfa598/results/llm_blind/blind_run_1.json#L1>
- **Заменяет:** `study-toolchain.blind-photo-protocol@2026-11-19`
- **График проверки** (на 26 декабря 2026 г.): срок не определён · **следующая проверка:** —

<details><summary>Формулировка записи (на английском)</summary>

Agricultural run_blind_panel.py defines a blind LLM photo protocol: neutral filenames, original (A) and horizontally flipped (B) orientation as position-bias control, 5+5 runs; the yeast blind runs contain no flip/orientation control, so the two designs differ.

</details>

<a id="f-study-toolchain.provider-layer-lineage"></a>
<a id="study-toolchain.provider-layer-lineage"></a>

### `study-toolchain.provider-layer-lineage`

Код оценки изображений в исследовании дрожжей построен по образцу кода исследования плазмы.

- **Статус:** задокументировано · **поддержка источников:** подтверждает частично · **дата факта:** 19 ноября 2026 г. · **проверено:** 25 декабря 2026 г. · **внешнее использование:** разрешено
- **Источник:** https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/ded36517f8a183cbd6ae678f7f79256fb402de7b/original_research/scripts/llm_analysis/providers.py#L3-L4
- **Также:** <https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/ded36517f8a183cbd6ae678f7f79256fb402de7b/original_research/scripts/llm_analysis/providers.py#L80-L138> · <https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/ed9d059569a8ead0122d44e25c430f5781bfa598/scripts/llm_analysis/providers.py#L4-L6> · <https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/ed9d059569a8ead0122d44e25c430f5781bfa598/scripts/llm_analysis/providers.py#L36-L61>
- **Заменяет:** `study-toolchain.provider-layer-lineage@2026-11-19`
- **График проверки** (на 26 декабря 2026 г.): срок не определён · **следующая проверка:** —

<details><summary>Формулировка записи (на английском)</summary>

The multi-provider vision-LLM layer of the blood-plasma study was adapted from the asrp.science-llm app; its header lists 8 providers, while its configuration has 9 entries (Perplexity is missing from the header). The provider layer of the yeast study is modelled on it and has 3 entries, of which only the Anthropic / Claude Opus 4.8 entry is active.

</details>
