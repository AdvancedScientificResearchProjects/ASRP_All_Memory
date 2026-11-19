---
title: "Thread — Inspira-X / drift / DAAT 'stack' (marketing stack vs interfaces)"
title_ru: "Нить — «стек» Inspira-X / Drift / DAAT: маркетинговая связка против интерфейсов"
type: moc
lang: ru
source: "materials/claims-ledger.md"
related: ["[[inspira-x]]", "[[asrp-drift]]", "[[daat-crystal]]", "[[hyperbolic-daat-crystal]]", "[[inspira-x-patent]]", "[[biophotonic-patent]]", "[[drift-patent]]", "[[pub-inspira-x-validation]]", "[[inspira-x-crowdfunding]]", "[[crowdfunding-inspira-x]]"]
status: draft
updated: 2026-11-19
---
# Нить: стек Inspira-X / Drift / DAAT

> Смысловой слой (draft, не канон). Истории: [Inspira-X](../stories/inspira-x.md) · [drift](../stories/asrp-drift.md) · [DAAT Crystal](../stories/hyperbolic-daat-crystal.md). Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
Сайт и seed показывают «стек»: кристалл DAAT носится у нейроэндокринного центра, Inspira-X даёт дыхательный биосенсор, нейроинтерфейс — ЭЭГ, drift — ИИ-слой. Для кампании по Inspira-X ([[crowdfunding-inspira-x]]) эта картинка — главный соблазн: продать «стек», которого нет. Нить показывает, где реально есть устройство/документ, а где только стрелка на схеме.

## Узлы
[[inspira-x]] (устройство + статья [[pub-inspira-x-validation]], заявка [[inspira-x-patent]]) · [[asrp-drift]] (концепция + заявка [[drift-patent]]) · [[daat-crystal]] / [[hyperbolic-daat-crystal]] (протокол) · [[biophotonic-patent]] (нейродиагностика; комплемент Inspira-X) · кампания [[inspira-x-crowdfunding]].

## Что доказано / заявлено
1. Inspira-X → статья 001: ✅ статья и DOI `10.66082/asrp-2026-001` есть (self-published); пилот N=77, без контроля, до/после; «статистически значимо» без теста; таблицы между собой не сходятся ([Inspira-X](../stories/inspira-x.md), [журнал](../stories/asrp-science-journal.md); C18).
2. Inspira-X → «клинически валидирован»: ❌ статьи об этом не хватает; прибор — не сертифицированное медицинское изделие (`sources/research-hub/studies/inspira-x/archive/README_2026-11-19_pre-showcase.md:352`; C18).
3. Inspira-X: есть ли физический образец, код, демо: ❌ в репо нет кода, демо, API, первичных дампов (`sources/research-hub/studies/inspira-x/product-and-hardware/raw/PROVENANCE.md:3`).
4. Заявка KZ 2025/0914.1: 🟡 подана 2025-09-20, формальная экспертиза пройдена 2025-12-11 (по `maps/clusters/rnd.md`, досье [patents/inspira-x](../patents/inspira-x.md)); в снимке кабинета 2026-07-14 её нет — владелец 2026-07-15: «другой патентный аккаунт» (ruling), документы показывают тот же Kazpatent (identifiers caveat h). Не выдана.
5. drift → заявка KZ 2026/0347.1: ✅ документы заявки есть; ❌ прототипа, кода, данных нет (`sources/research-hub/studies/asrp-drift/archive/README_2026-11-19_pre-showcase.md:92`; C23); срок ответа ведомству 2026-08-18, исход неизвестен ([drift](../stories/asrp-drift.md)).
6. Inspira-X ↔ drift («респираторный модуль»): 🟡 оба репо согласны, но из одного авторского конвейера; интерфейса нет (`sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:45`).
7. drift «питает» пять подсистем (Inspira-X, FBHFS, Biophotonic, GFS, ASRP.art): 🟡 одностороннее утверждение самого репо (`…/ecosystem-relations.md:196`); в GFS-репо потока от drift нет ([GFS](../stories/global-forecasting-system.md)).
8. drift = «ИИ-слой DAAT»: ❌ механизм не описан ни с одной стороны (`…/ecosystem-relations.md:130`; C16, C23).
9. Inspira-X → DAAT Crystal: 🟡 маркетинговый стек; в протоколе кристалла обработка на Inspira-X «to be confirmed»; результатов нет ([DAAT](../stories/hyperbolic-daat-crystal.md)).
10. DAAT Crystal: протокол v1.3 по записи репо зарегистрирован на OSF (самоотчёт); данных по людям нет; этического одобрения нет (`sources/research-hub/studies/hyperbolic-daat-crystal/README.md:39`; `…/protocols/README.md:24`; C16). Продажи DAAT «банковскому топ-менеджменту» — founder-disclosed, без подтверждения (C6).
11. Кампания: 🟡 [[inspira-x-crowdfunding]] — в подготовке, дата не зафиксирована; предзаказы «в ASRP LLC (Florida)» — план без даты (`maps/clusters/rnd.md:226`; `sources/research-hub/studies/inspira-x/archive/README_2026-11-19_pre-showcase.md:255`).

## Как честно говорить снаружи
«Inspira-X — прототипная система дыхательной тренировки с биофидбеком; не сертифицированное медицинское изделие. Опубликована пилотная статья (77 участников, без контрольной группы) в собственном журнале ASRP — это предварительные данные. Заявки на патент в Казахстане не выданы. Drift и DAAT — концепции/протоколы; интеграции между устройствами нет». Не писать: «клинически валидирован», «работающая экосистема устройств», «ИИ-слой drift обрабатывает данные Inspira-X», «запатентовано», «сертифицировано».

## Открытые вопросы
- Есть ли предсерийный образец, ЭКГ/ИИ-модуль (в статье описан только пневмограф), какие «22 методики».
- Этическое одобрение (в т.ч. для детей), тесты и p-значения для «значимости».
- Фактический статус 2025/0914.1 и 2026/0347.1 в кабинете после 2026-07-14.
- Что владелец разрешит обещать в кампании: сроки, предзаказы, юрлицо-получатель (ASRP LLC vs ТОО).
