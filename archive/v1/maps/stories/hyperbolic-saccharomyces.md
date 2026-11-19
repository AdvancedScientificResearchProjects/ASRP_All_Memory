---
title: "Story — Hyperbolic field and baker's yeast: a density signal, not fermentation kinetics"
title_ru: "История — гиперболическое поле и пекарские дрожжи: сигнал плотности, а не кинетики ферментации"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-saccharomyces/README.md"
related: ["[[hyperbolic-saccharomyces]]", "[[channel-17]]", "[[pub-chrono-regulatory]]", "[[hyperbolic-blood-plasma]]"]
status: draft
updated: 2026-11-19
---
# Дрожжи и гиперболическое поле: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/hyperbolic-saccharomyces](../studies/hyperbolic-saccharomyces.md). `S/` = `sources/research-hub/studies/hyperbolic-saccharomyces/`.

## Зачем
Проверка, меняет ли облучение «гиперболическим полем» (каналы CH17, CH19, CH21 против контроля CH0) динамику деления и ферментации пекарских дрожжей. Предсказания по каналам перенесены из плазменного исследования: CH19 — «ускорение», CH21 — «замедление», CH17 — заранее неизвестен ([плазма](hyperbolic-blood-plasma.md)).

## Что доказано
- Число клеток на поле 100×, циклы 2–3: CH0 112, CH17 205 (+83%), CH19 118, CH21 88 (−21%); агрегат по циклам 2–3 — пересчёт агента из `S/results/cv_analysis/white_counts.csv` (сам отчёт даёт только построчную таблицу по циклам: `S/reports/2026-06-09_density-analysis/report_en.md:106`–`107`, средние там не приведены).
- CH17 — первое, CH21 — четвёртое место в обоих циклах с данными 100× (`…:106`).
- Цикл 1 (только занятость) инвертирует порядок: CH21 0,246 против контроля 0,141; репо документирует смену знака само (`…`, досье § Доказано).
- Предсказание CH19 «тоньше/удлинённее клетки, ускоренное деление» на этой выборке не поддержано (площадь клеток −7,6%, но все каналы меньше; почкование плоское) (`…`).
- Проанализированная партия без витального красителя: измеряет плотность, не жизнеспособность и не ферментацию (`S/reports/experiment_protocol_en.md:81`).
- 990 изображений, датированы только 198 (2026-04-19 / 04-22), 792 без даты (`…report_en.md`); одна проба (2-0-P1) пролита и исключена.

## Что заявлено, но не доказано
- OSF `osf.io/vxkum` «зарегистрирован 2026-04-04» — запись самого репо (`S/OSF_PREREGISTRATION.md:14`); DOI регистрации «TBD», архива нет (`:13`); текст в репо — пост-хок зеркало (см. ниже), так что регистрация до данных не подтверждена.
- Основная зарегистрированная программа — кинетика ферментации (скорость, газ, индексы FAI/FDI/FPI); данных ферментации, газа, OD600 в репо нет (`S/archive/README_2026-11-19_pre-showcase.md:66`); LME по OD не запускалась (`S/archive/README_2026-11-19_pre-showcase.md:311`).
- «11 гипотез пререгистрированы до сбора данных» — `OSF_PREREGISTRATION.md` впервые закоммичен 2026-06-10, после данных (2026-04-19..22) и отчёта 06-09, и сам содержит наблюдённый результат — это пост-хок зеркало, не замороженный текст (`S/OSF_PREREGISTRATION.md:33`).
- README: «воспроизводимый направленный эффект»; отчёт: «пока не воспроизводимый эффект» — README сильнее источника (`S/archive/README_2026-11-19_pre-showcase.md:402`).
- «RCT, двойное слепое, ГСЧ, N=25–50» — слепота только при скоринге, привязка каналов — из рукописного журнала, журнала рандомизации нет (досье § Заявлено).
- «Прецедент CH17 в исследованиях синих китов» — нигде в репо не источниковано (`S/archive/README_2026-11-19_pre-showcase.md:204`).
- Подтверждение сигнала CH17/CH21 требует ≥5 циклов в едином протоколе — будущая работа (`…report_en.md:165`).

## Откуда и куда
- Плазма → дрожжи: ✅ каналы и предсказания перенесены; ❌ CH19 не подтвердился.
- Дрожжи → статья 003: ✅ входят в сводный отчёт; 🟡 «+83%» существует только в циклах 2–3 по счёту клеток, не по кинетике ферментации — сайт «кинетика ферментации» (C20) расходится ([журнал](asrp-science-journal.md)).
- Дрожжи → [платформа](hyperbolic-platform.md) («конвергенция между субстратами»): 🟡 «предварительно, неподтверждающе» по самому синтезу.
- Дрожжи → arcanum12th-education («лабораторное исследование»): ❌ в репо названа только организация ASRP (досье § Поправки).
- Дрожжи → курс / патент / независимая публикация: ❌ нет звеньев.

## Как честно говорить снаружи
Наблюдалась разница в плотности клеток между каналами в двух циклах из трёх; в первом цикле порядок обратный. Это предварительное описание, не доказанный эффект и не данные о ферментации. Пререгистрация в репо — зеркало, подготовленное после данных.

## Слабые места и открытые вопросы
- Что физически различает CH17/CH19/CH21; откуда взят CH17.
- На каком часу после облучения сняты поля; истинное n на условие и рандомизация на деле.
- Среды N и P агрегированы; идентичен ли текст OSF vxkum файлу репо в части CH19.

## Материалы
[studies/hyperbolic-saccharomyces](../studies/hyperbolic-saccharomyces.md) · [[hyperbolic-saccharomyces]] · `S/reports/2026-06-09_density-analysis/report_en.md` · `S/OSF_PREREGISTRATION.md` · `materials/claims-ledger.md` C20
