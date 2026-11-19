---
title: "Story — Hyperbolic field and plants: a planned RCT with pilot image analyses"
title_ru: "История — гиперболическое поле и растения: запланированный RCT и пилотные анализы изображений"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-agricultural/README.md"
related: ["[[hyperbolic-agricultural]]", "[[hyperbolic-plants]]", "[[channel-17]]", "[[pub-chrono-regulatory]]", "[[fbhfs-patent]]"]
status: draft
updated: 2026-11-19
---
# Растения и гиперболическое поле: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/hyperbolic-agricultural](../studies/hyperbolic-agricultural.md). `S/` = `sources/research-hub/studies/hyperbolic-agricultural/`.

## Зачем
Репо описывает рандомизированное контролируемое испытание (RCT, протокол v8.3) влияния «гиперболического поля» на прорастание, рост и урожайность: прямое облучение, обработка воды и через кристалл, 6 культур, 8 субстратов, включая симулянты марсианского и лунного реголита (`S/archive/README_2026-11-19_pre-showcase.md:58`). В экосистеме агро-линия — предполагаемая база коммерциализации HFAS (claims-ledger C21). README при этом прямо говорит: количественных результатов RCT нет, все целевые значения — гипотезы протокола (`S/archive/README_2026-11-19_pre-showcase.md:60`).

## Что доказано
- README сам фиксирует, что количественных результатов нет, а целевые эффекты G1–G7 (T50 −20–40%, всхожесть +10–20% и т.д.) — плановые цели, не данные (`S/archive/README_2026-11-19_pre-showcase.md:60`). Сами цели — в «Заявлено».
- Ни одно фото не отнесено к 13 ячейкам RCT; CH19 и CH21 — ноль фото (`S/data/README.md:96`); единственная помеченная пара «облучённый/контроль» (горох) содержит неконтролируемое влияние плесени (`S/data/photos/README.md:80`).
- Слепая LLM-панель на одном кадре редиса: 10/10 прогонов выбрали обработанную сторону; пиксельные метрики это не подтвердили; p — только описательный, прогоны одной модели на одном кадре не независимы (`S/reports/2026-06-16_llm-blind-photo/report_en.md:102`, `:104`).
- На этапе закладки exp29 три слепых наблюдателя эффекта не видели (`S/reports/2026-06-29_exp29-setup-observation/report_ru.md:10`).
- Микроскопический пилот 8 кадров (3/5): ExG 12,2 vs 16,6 — отчёт в итоге (`report_en.md:14`) пишет «Treated samples are greener… confirmed by color metrics and blind vision models», но тут же оговаривает: «greenness partly depends on the phone's white balance and exposure (the single greenest frame is actually a control)… cannot yet be confirmed as an irradiation effect» (`S/reports/2026-07-02_microscopy-cell-structure/report_en.md:45`). Принимаем оговорку, не итог.

## Что заявлено, но не доказано
- Плановые цели G1–G7 (T50 −20–40%, всхожесть +10–20% и т.д.) — гипотезы протокола, данных нет (`S/archive/README_2026-11-19_pre-showcase.md:118`–`121`).
- Предварительно, не доказательство: 52 кадра (34/18), DINOv2 balanced accuracy 0,921, перестановочный p=0,001 — уровень кадра; отчёт сам пишет, что разбиение по кадрам допускает утечку и «both the 92% and the p are inflated» (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:49`, `:85`); долю площади ядер 0,094 vs 0,146 независимо воспроизвели из `per_frame_metrics.json` (пересчёт агента).
- RCT как таковой — план; текст протокола v8.3 в репо отсутствует (`S/archive/README_2026-11-19_pre-showcase.md:58`); 15 600 семян — расчётное число, не исполненное испытание (`S/archive/README_2026-11-19_pre-showcase.md:104`); график ~7 месяцев, issues #4–#8 открыты (`S/archive/README_2026-11-19_pre-showcase.md:100`).
- Мутагенез канала 14 (новые сорта) — данных нет (`S/archive/README_2026-11-19_pre-showcase.md:135`); выживаемость >80% в реголите — цель (`S/archive/README_2026-11-19_pre-showcase.md:118`); кристаллический режим спроектирован, не выполнен, кристалл не назван (`S/archive/README_2026-11-19_pre-showcase.md:121`).
- После Бонферрони выживают только когерентность и плотность ядер; площадь ядер — на грани (`S/reports/2026-07-03_pattern-embedding-analysis/report_en.md:65`); биологическая правдоподобность — интерпретация, отчёт сам называет слабой (`…:82`).
- Впечатления перципиента (ECP, n=3) — гипотезы, не измерения; сессии «censor fractal» не были слепыми — нулевая доказательная ценность (`S/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:5`, `:49`).
- Exp29 заложен 2026-06-29, результат роста ожидался, а не получен (`S/protocols/2026-06-29_exp29-irradiated-germination.md:4`).

## Откуда и куда
- Платформа → агро-RCT: 🟡 план в README; ✅ протокол и несколько пилотных отчётов есть; ❌ результатов RCT нет ([платформа](hyperbolic-platform.md)).
- Агро → статья 003: ✅ входит в сводный отчёт; 🟡 003 сама говорит, что фото растений «веса не несут», все 13 ячеек RCT пусты, единственное датированное сравнение — одна повторность с плесенью на контроле (досье журнала § Поправки; [журнал](asrp-science-journal.md)).
- Агро → HFAS / коммерция: ❌ «живые полевые испытания, Day-4+, двойное слепое» (C21) в репо не подтверждены.
- Агро → патент FBHFS: 🟡 заявка названа основой; текст заявки растения не упоминает по реестру (`materials/identifiers.md`).
- Память vs репо: README «нет количественных результатов» против отчётов — разрыв объясняет история git (коммиты 8704260 и 3df2a28 от 2026-06-15) (досье § Поправки).

## Как честно говорить снаружи
Исследование растений — запланированное контролируемое испытание, которое пока не дало количественных результатов. Есть небольшие пилотные анализы фотографий и микроскопии, которые авторы сами называют предварительными и не позволяющими приписать эффект обработке. Патентная заявка на экспертизе.

## Слабые места и открытые вопросы
- Какие 6 культур и где проводится RCT; рандомизация и ослепление в протоколе v8.3 (текст не опубликован).
- Результат exp29 (ожидался ≈2026-07-02); что значат коды «17А/22А/F/R/O/FRAC».
- Параметры эмиттера для прямого и crystal-режимов; какой кристалл.

## Материалы
[studies/hyperbolic-agricultural](../studies/hyperbolic-agricultural.md) · [[hyperbolic-agricultural]] · `S/README.md` · `S/reports/2026-07-03_pattern-embedding-analysis/report_en.md` · `materials/claims-ledger.md` C21
