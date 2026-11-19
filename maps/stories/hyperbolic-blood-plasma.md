---
title: "Story — Hyperbolic field and blood plasma: unblinded photos, weak signals"
title_ru: "История — гиперболическое поле и плазма крови: нешифрованные фото, слабые сигналы"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-blood-plasma/README.md"
related: ["[[hyperbolic-blood-plasma]]", "[[channel-17]]", "[[fbhfs-patent]]", "[[pub-chrono-regulatory]]", "[[valeria-ovseannicova]]"]
status: draft
updated: 2026-11-19
---
# Плазма крови и гиперболическое поле: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/hyperbolic-blood-plasma](../studies/hyperbolic-blood-plasma.md). `S/` = `sources/research-hub/studies/hyperbolic-blood-plasma/`.

## Зачем
Эксперимент: плазму 7 доноров делили на контроль и две пробы на излучателях «гиперболического поля» (канал 19 — «ускорение времени», канал 21 — «замедление»), затем фотографировали пробирки смартфоном; гипотеза — канал 19 ускоряет свёртывание, 21 замедляет. Это первое и самое «клиническое» из исследований семейства: его предсказания по каналам переносились в дрожжи ([дрожжи](hyperbolic-saccharomyces.md)), а цифры питали заявления о результатах платформы (claims-ledger C19).

## Что доказано
- Набор данных по README: 7 доноров, 101 фото, 11 PDF-протоколов (`S/original_research/README.md:77`); сверка сумм с `analysis.json` (`S/original_research/data/patient-02/en/analysis.json` и др.) здесь не повторялась.
- Слепой прогон Gemini: 11 из 19 триплетов выбрали пробу канала 19 (B=11, A=5, C=3) (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114`); точный биномиальный p для 11/19 против 1/3 — 0,024, не 0,027 из README (`S/archive/README_2026-11-19_pre-showcase.md:84`, `:438`).
- Ни одна CV-модель не достигает p<0,05 на 19 триплетах; zero-shot — на уровне или ниже случайности (26–37%); лучший результат авторы называют «suggestive but inconclusive» (p=0,15) (`S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:231`, `:253`).
- Обрезка до плазмы убирает сигнал DINOv2 (47,8% → 34,3%): сигнал — контекст пробирки, не жидкость (`S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:277`).
- Прайминг меткой реален: те же фото, слепо 53% ch19, неслепо 0% (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:296`).
- Репо само отвергает свой CV-детектор сгустков (источник заголовка −37%/−42%): 95%+ ложных срабатываний (`S/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:228`).
- Порядок меток фиксирован (A=контроль, B=ch19, C=ch21), перемешивания нет: позиционный эффект неотделим от канала — утверждение досье ([studies/hyperbolic-blood-plasma](../studies/hyperbolic-blood-plasma.md) § Доказано), здесь не сверено: в самом отчёте подписи нейтрализованы и переотображены программно (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:53`–`59`).
- Лизис виден на одном фото из 101 (n=1) (`S/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:150`).

## Что заявлено, но не доказано
- Issue #1 объявляет гипотезу подтверждённой при неслепом описательном анализе без теста; Issue #8 называет цифры детектора «готовыми к публикации» (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md`, `S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:317`).
- p=0,027 в KEY METRICS как «Significant»: один прогон, 19 вердиктов, односторонний, без поправок (`S/archive/README_2026-11-19_pre-showcase.md:84`).
- Биохимия (фибриноген r=0,72, D-димер) — без данных, n и метода; папки данных «planned» (досье § Заявлено).
- Рецензируемая публикация «апрель–май 2026» — план, рукописи нет (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`); OSF «до сбора данных» датирована 25.01.2026 (`S/OSF_PREREGISTRATION.md:14`; заголовок — `:3`), а сессия донора 01 — 24.01.2026 (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_6_UPDATED.md:65`).
- «Воспроизводимый сигнал» при большинстве слепых прогонов на уровне случайности (GPT-5 23,6%, Groq 33,3%) (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:117`–`118`).
- Согласие доноров и скрининг указаны в протоколе, артефактов согласия в репо нет; 2 донора принимали антибиотики (досье § Заявлено).
- Каналы 19/21 — только ярлыки, частоты/мощности/геометрии эмиттера нигде нет (`S/original_research/reports/experiment_protocol_en.md:15`).

## Откуда и куда
- Теория платформы → эксперимент: 🟡 соответствие T₊/T₀/T₋ каналам 19/0/21 в репо не сказано ([платформа](hyperbolic-platform.md)).
- Плазма → дрожжи: ✅ предсказания по каналам перенесены в дрожжевое репо ([дрожжи](hyperbolic-saccharomyces.md)); ❌ они не подтвердились в дрожжах для CH19.
- Плазма → статья 003: ✅ вошла в сводный отчёт; ❌ собственный p плазмы не прошёл поправку ([журнал](asrp-science-journal.md)).
- Плазма → патент FBHFS: 🟡 связь заявлена в README/issue; текст заявки плазму не упоминает (`materials/identifiers.md`).
- Плазма → независимая публикация: ❌ нет.
- Плазма → курс: ❌ нет.

## Как честно говорить снаружи
Это пилотный эксперимент на 7 донорах с фотографической оценкой пробирок; результаты предварительные, самоизданные, не независимо воспроизведены. Ни одна модель компьютерного зрения не достигла p<0,05; авторы сами называют лучший результат неубедительным. Патентная заявка — на экспертизе.

## Слабые места и открытые вопросы
- Рандомизация проб и ослепление при съёмке; контроль стоял в 1,5 м от излучателей, плацебо-излучателя нет.
- Протоколы расходятся: экспозиция 30 / 35–40 / 68–94 мин; пробирки и центрифугирование — issue #3 против журнала; один оператор vs внешний специалист (досье § Поправки).
- Что физически «канал 19/21».
- Время от облучения до фото не приведено.

## Материалы
[studies/hyperbolic-blood-plasma](../studies/hyperbolic-blood-plasma.md) · [[hyperbolic-blood-plasma]] · `S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md` · `S/README.md` · `materials/claims-ledger.md` C19 · [журнал](asrp-science-journal.md)
