---
title: "Thread — self-published validation loop (journal ↔ studies)"
title_ru: "Нить — самоопубликованный контур валидации (журнал ↔ исследования)"
type: moc
lang: ru
source: "sources/research-hub/journal/documents/README.md"
related: ["[[asrp-science]]", "[[pub-inspira-x-validation]]", "[[pub-chrono-regulatory]]", "[[pub-reincarnation]]", "[[inspira-x]]", "[[hyperbolic-blood-plasma]]", "[[hyperbolic-saccharomyces]]", "[[hyperbolic-agricultural]]"]
cluster: science
status: draft
updated: 2026-11-19
---
# Нить: журнал ↔ исследования (замкнутый контур)

> Смысловой слой (draft, не канон). Истории: [журнал](../stories/asrp-science-journal.md) · [Inspira-X](../stories/inspira-x.md) · [плазма](../stories/hyperbolic-blood-plasma.md) · [дрожжи](../stories/hyperbolic-saccharomyces.md) · [растения](../stories/hyperbolic-agricultural.md). Отметки ✅/🟡/❌ — как в [README нитей](README.md).

## Зачем эта линия
Исследования ASRP «валидируются» статьями в журнале ASRP.science, который издаёт та же организация под собственным префиксом DOI. Получается контур: проект → своя статья → ссылка на неё как на подтверждение. Важно не принять DOI за независимую рецензию.

## Узлы
Журнал [[asrp-science]] и три статьи: 001 [[pub-inspira-x-validation]], 002 [[pub-reincarnation]], 003 [[pub-chrono-regulatory]]. Источники статей: [[inspira-x]]; [[hyperbolic-blood-plasma]], [[hyperbolic-saccharomyces]], [[hyperbolic-agricultural]]. Связанные нити: [Inspira-X/drift/DAAT](inspira-drift-daat-stack.md), [семейство и каналы](hyperbolic-family.md).

## Что доказано / заявлено
1. Издатель: ✅ собственный Crossref-префикс `10.66082`, registrant — ASRP (`materials/identifiers.md:32`); три DOI сверены владельцами по Crossref (самоотчёт репо; здесь Crossref не перепроверялся) (`sources/research-hub/journal/documents/README.md:34`).
2. «Рецензируемый журнал»: ❌ записей о рецензировании, рецензентов, редакторов, ISSN нет (claims-ledger C26; `materials/claims-ledger.md:68`; [журнал](../stories/asrp-science-journal.md)); текст 002 сам называет ASRP.science «собственным каналом».
3. Состав: ✅ три настоящие статьи, 7 заглушек в БД (`sources/research-hub/journal/documents/migration-skipped.md:5`). Статья 003 внесена прямой SQL-вставкой в прод-БД, не через авторскую панель (`materials/identifiers.md:88`).
4. 001 (Inspira-X): 🟡 пилот N=77 без контроля; «значимое превосходство» без теста и группы сравнения (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:129`); таблицы не сходятся; даты шапки 2025-09-13 vs записи БД 2026-04-11.
5. 003 (плазма + дрожжи + растения): ✅ сама фиксирует нулевые результаты (морфология CH19 не подтверждена, цикл 1 инвертирован, перципиент на уровне случайности) (`…/chrono-regulatory-hyperbolic-field/content.en.md:73`); единственный значимый детектор плазмы не переживает поправку на множественность (`:53`). 🟡 при этом называет линию «плазма + дрожжи» «подтверждённой, хотя и предварительной» (`:121`); заголовочные 78/65/41% — из нешифрованного прохода (`:13`).
6. 003: этики, согласия, биобезопасности по плазме в записи нет; внешняя репликация невозможна (эмиттер проприетарный) (`:145`, `:137`); патентная заявка по тексту «на экспертизе» — статус не подтверждён кабинетом (`:149`).
7. 002 (реинкарнация): ✅ сама признаёт отсутствие эмпирического доказательства (`…/reincarnation-interdisciplinary-research/content.en.md:13`). 🟡 Расхождение 002 и 003: 002 пишет об «эмпирических коррелятах» поля, а 003 — что фото растений «веса доказательства не несут».
8. Контур замыкается: 🟡 сайт и seed пишут «validates» (Inspira-X, DAAT, плазма), а статьи этого не показывают (C16, C18–C21). Внешняя валидация: ❌ независимых рецензируемых публикаций по гиперболическому полю нет (`maps/publication-lineage.md`).
9. Что вне контура: ✅ три ранние работы Банченко и работа Grivtsova, whitepaper опубликованы в сторонних журналах (Opast, OAText, Moscow Econ. J., AJMCRR) — но это журналы, рецензирование которых здесь не проверялось (`materials/identifiers.md:74-83`; [lineage](../publication-lineage.md)).

## Как честно говорить снаружи
«Статьи вышли в собственном журнале ASRP под префиксом DOI ASRP; независимое рецензирование не проводилось, результаты предварительные, внешней репликации нет». Не писать: «рецензируемый журнал», «опубликовано в научном журнале» без оговорки, «клинически подтверждено статьёй», «DOI = валидация».

## Открытые вопросы
- Кто и как рецензировал; есть ли ISSN; кто четверо соавторов без аффилиаций.
- README журнала устарел (003 «not yet registered») — верить `metadata.yaml`.
- Решение владельца: переименовать ли самоописание журнала (убрать «peer-reviewed») на сайте/в README.
