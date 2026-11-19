---
title: "Story — Inspira-X: breathing biofeedback device, pilot paper, patent applications"
title_ru: "История — Inspira-X: дыхательный биофидбек-прибор, пилотная статья, патентные заявки"
type: moc
lang: ru
source: "sources/research-hub/studies/inspira-x/README.md"
related: ["[[inspira-x]]", "[[inspira-x-patent]]", "[[biophotonic-patent]]", "[[pub-inspira-x-validation]]", "[[asrp-drift]]", "[[daat-crystal]]"]
status: draft
updated: 2026-11-19
---
# Inspira-X: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/inspira-x](../studies/inspira-x.md). `S/` = `sources/research-hub/studies/inspira-x/`.

## Зачем
Inspira-X описан как программно-аппаратная платформа дыхательной коррекции с биофидбеком; хаб имеет два трека: «Product & Hardware» (устройство, внутренний софт, два патента, roadmap) и «Clinical Validation» (статья, методология, «22 дыхательные методики») (`S/archive/README_2026-11-19_pre-showcase.md:107`). В ASRP это «телесный» вход экосистемы: респираторный биосенсор в стеке DAAT и модуль drift — по заявлению хаба.

## Что доказано
- Кода, демо, API и первичных дампов в репо нет (`S/product-and-hardware/raw/PROVENANCE.md:3`).
- Сам хаб признаёт: аннотация, объём выборки и результаты статьи в репо отсутствуют (`S/clinical-validation/analysis/MASTER_clinical-validation.md:59`); факты клинического трека — только из data-pack (`…:4`).
- Список 22 методик — только количество (`S/archive/README_2026-11-19_pre-showcase.md:152`).
- Прибор заявлен как не сертифицированный медицинский, выводы предварительные (`S/archive/README_2026-11-19_pre-showcase.md:352`).
- Отношения с экосистемой самим хабом названы архитектурными, без инженерного потока данных (`S/analysis/ecosystem-relations.md:37`).
- Статья `10.66082/asrp-2026-001` (пилот N=77, без контрольной группы, до/после) — по заявлению журнала/памяти «сверена по Crossref», Crossref здесь не перепроверялся ([журнал](asrp-science-journal.md); claims-ledger C18).

## Что заявлено, но не доказано
- Клиническая валидация прибора (статьи нет в репо) (`S/archive/README_2026-11-19_pre-showcase.md:65`); та же статья «валидирует респираторный биосенсор в стеке DAAT» (`S/clinical-validation/README.md:7`) — C18/C16: утверждение не подтверждено.
- Заявка KZ 2025/0914.1 (основная): формальная экспертиза пройдена, по существу в процессе — по данным репо, PROVISIONAL, не сверено с кабинетом (`S/metadata.yaml:35`); в снимке кабинета 2026-07-14 её нет ([досье заявки](../patents/inspira-x.md)). Комплементарная — KZ 2025/1097.1 (Biophotonic) (`S/product-and-hardware/analysis/patents.md:30`); не путать с FBHFS KZ 2025/1095.1 — см. `materials/identifiers.md` (строки 56 и 60).
- Держатель «ТОО ПНИР» и лицензирование через ТОО — против решения владельца (заявители — физлица) (досье § Поправки).
- Real-time биофидбек и персонализированное обучение — возможности продукта со страницы (`S/intake/inspira-x-data-pack.md:18`); предзаказы идут «в ASRP LLC (Florida)» — план без даты (`S/archive/README_2026-11-19_pre-showcase.md:255`).
- «DAAT: Inspira-X — респираторный биосенсор» — декларация без технического интерфейса (`S/archive/README_2026-11-19_pre-showcase.md:244`).

## Откуда и куда
- Устройство → заявка KZ 2025/0914.1: 🟡 публичный патент-репо; ❌ в кабинете снимка нет; также в сводном письме ведомству о патентном поверенном (досье заявки).
- Устройство → статья 001: ✅ статья и DOI есть; ❌ «клиническая валидация» не обоснована тестами (таблицы не сходятся — [журнал](asrp-science-journal.md)).
- Inspira-X → drift («респираторный модуль»): 🟡 оба репо согласны, но из одного конвейера (`S/analysis/ecosystem-relations.md:27`); [drift](asrp-drift.md).
- Inspira-X → DAAT Crystal: 🟡 маркетинговый стек; в протоколе исследования кристалла Inspira-X «to be confirmed», результатов нет ([DAAT](hyperbolic-daat-crystal.md)).
- Inspira-X → курс: ❌ курс «Практики дыхания» прямой связи не имеет (grep 0) (`maps/courses/breathing-practices.md`).

## Как честно говорить снаружи
Inspira-X — прототипная система дыхательной тренировки с биофидбеком; не сертифицированное медицинское изделие. Опубликована пилотная статья в собственном журнале ASRP (77 участников, без контроля, до/после); это предварительные данные, а не клиническая валидация. Патентные заявки в Казахстане не выданы; статус экспертизы кабинетом не подтверждён (основная KZ 2025/0914.1 в снимке кабинета 2026-07-14 отсутствует); заявители — физические лица.

## Слабые места и открытые вопросы
- Какие именно 22 методики и где они перечислены; использовались ли ЭКГ и ИИ-модуль в исследовании (в статье описан только пневмограф).
- Тесты и p-значения за «statistically significant»; этическое одобрение (в т.ч. для детей).
- Есть ли серийный/предсерийный образец; номер заявки сайта vs кабинет не сверить по корпусу.
- Память (пилот N=77) и репо («Track 2 validates the device») формулируют статью по-разному — оба варианта привожу.

## Материалы
[studies/inspira-x](../studies/inspira-x.md) · [patents/inspira-x](../patents/inspira-x.md) · [[inspira-x]] · [[pub-inspira-x-validation]] · `S/analysis/ecosystem-relations.md` · `materials/claims-ledger.md` C16, C18
