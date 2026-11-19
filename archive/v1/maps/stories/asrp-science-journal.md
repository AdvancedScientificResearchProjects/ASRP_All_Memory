---
title: "Story — ASRP.science: self-published journal, three DOI articles"
title_ru: "История — ASRP.science: самоиздаваемый журнал, три статьи с DOI"
type: moc
lang: ru
source: "sources/research-hub/journal/documents/README.md"
related: ["[[asrp-science]]", "[[pub-inspira-x-validation]]", "[[pub-reincarnation]]", "[[pub-chrono-regulatory]]"]
status: draft
updated: 2026-11-19
---
# ASRP.science: история и смысл

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/FIGURES.md)

> Смысловой слой (draft, не канон). Досье: [studies/asrp-science-journal](../studies/asrp-science-journal.md). `J/` = `sources/research-hub/journal/documents/` (корень субмодуля; `J/documents/…` — это `sources/research-hub/journal/documents/documents/…`).

## Зачем
Журнал даёт ASRP собственный канал публикации под собственным префиксом Crossref `10.66082` — по README журнала (`J/archive/README_2026-11-19_pre-showcase.md:142`, самоописание, не внешняя проверка); репо — «content-mirror hub»: статическая копия статей с провенансом, DOI — «сверены по Crossref» по заявлению репо (`J/documents/README.md:34`). В нём три статьи: апробация Inspira-X (`asrp-2026-001`), теоретическая статья о реинкарнации (`-002`), сводный отчёт о гиперболическом поле на плазме, дрожжах и растениях (`-003`) ([`maps/publication-lineage.md`](../publication-lineage.md), строки 8–10). Репо само оговаривает, что зеркало не верифицирует научные утверждения статей (`J/archive/README_2026-11-19_pre-showcase.md:208`).

## Что доказано
- Три DOI, по заявлению репо, проверены владельцами по Crossref (`J/documents/README.md:34`); здесь Crossref не перепроверялся.
- БД журнала тонкая: 9 строк, 3 настоящие статьи, 7 заглушек (`J/migration-skipped.md:5`).
- Статья 003 сама фиксирует нулевые результаты: морфология CH19 не подтверждена, цикл 1 инвертирован, перципиент на уровне случайности (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:73`) и что единственный значимый детектор плазмы не переживает поправку на множественность (`…:53`).
- Рецензентов, редакторов и ISSN в репо нет; сам текст 002 называет ASRP.science «собственным каналом» (досье § Поправки).

## Что заявлено, но не доказано
- Журнал назван рецензируемым (`J/archive/README_2026-11-19_pre-showcase.md:55`) — записи о рецензировании нет (claims-ledger C26: unbacked).
- 001: «статистически значимое превосходство» над другими методами дыхания — тест, p-value и группа сравнения не приведены (`J/documents/inspira-x/content.en.md:129`); таблицы 001 между собой не сходятся (досье § Поправки).
- 003 называет линию «плазма + дрожжи» «подтверждённой, хотя и предварительной» при собственном p-value, не прошедшем поправку (`…/content.en.md:121`); заголовочные цифры 78/65/41% — из нешифрованного (unblinded) прохода, самого слабого (`…:13`).
- 003: внешняя репликация невозможна, эмиттер проприетарный (`…:137`); заявка на патент — по тексту статьи на экспертизе (статус не подтверждён кабинетом), не выдана (`…:149`); этики/согласия/биобезопасности по плазме в записи нет (`…:145`).
- 002 сама признаёт отсутствие эмпирического доказательства реинкарнации (`J/documents/reincarnation-interdisciplinary-research/content.en.md:13`); номер выпуска не разрешён (`…/metadata.yaml:14`).

## Откуда и куда
- Inspira-X (устройство) → статья 001: ✅ статья есть, DOI сверен; ❌ «клиническая валидация» — N=77 без контроля, дата шапки 2025-09-13 vs запись БД 2026-04-11 ([Inspira-X](inspira-x.md)).
- Гиперболические исследования (плазма, дрожжи, растения) → статья 003: ✅ текст есть; 🟡 выводы сильнее собственных таблиц (см. выше); исходные [плазма](hyperbolic-blood-plasma.md), [дрожжи](hyperbolic-saccharomyces.md), [растения](hyperbolic-agricultural.md).
- 002 → ранние работы ASRP: ✅ цитирует [44]–[47], [99]–[100] (lucid dreaming, dream sync, forecasting, OSF GWA9E); 🟡 пишет о «эмпирических коррелятах» поля, тогда как 003 того же круга — «веса доказательства не несут» для фото растений (досье § Поправки).
- Журнал → внешняя валидация: ❌ нет; независимых рецензируемых публикаций по гиперболическому полю по-прежнему нет (`maps/publication-lineage.md`).

## Как честно говорить снаружи
ASRP.science — собственное издание ASRP: по данным журнала статьи имеют DOI под префиксом ASRP (`10.66082`; самоописание README), но не проходили независимое рецензирование (записей рецензирования нет). Результаты по Inspira-X и гиперболическому полю — предварительные, самоопубликованные; патентные заявки не выданы (статус экспертизы не подтверждён), патентов нет.

## Слабые места и открытые вопросы
- Кто и как рецензировал; есть ли ISSN; кто такие четверо соавторов без аффилиаций.
- README журнала устарел (003 помечена «not yet registered»); верить `metadata.yaml` (досье § Поправки).
- Расхождение 002 и 003 по доказательной силе растительных данных; в 003 FBHFS названа и «защищённой патентом», и заявкой.
- Правообладатель в 003 — «ASRP LLP», вопреки решению владельца (заявители — физлица).

## Материалы
[studies/asrp-science-journal](../studies/asrp-science-journal.md) · [publication-lineage](../publication-lineage.md) · [[asrp-science]] · `J/documents/chrono-regulatory-hyperbolic-field/content.en.md` · `materials/identifiers.md` § DOI · `materials/harvest/deep/asrp-science-journal.json`
