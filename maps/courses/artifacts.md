---
title: "Course dossier — Артефакты как высокотехнологичные устройства: амулеты, талисманы, магические машины - производство и использование (репо artifacts, рабочее имя «Артефакты как устройства»)"
title_ru: "Досье курса — Артефакты как высокотехнологичные устройства: амулеты, талисманы, магические машины - производство и использование (репо artifacts, рабочее имя «Артефакты как устройства»)"
type: moc
lang: ru
source: "sources/courses-hub/courses/artifacts/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Артефакты как высокотехнологичные устройства: амулеты, талисманы, магические машины - производство и использование (репо artifacts, рабочее имя «Артефакты как устройства»)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Курс о проектировании артефактов как культурно-технических объектов: материалы, символы, протоколы использования, документация, wearables и исследовательская рамка (`sources/courses-hub/courses/artifacts/course.yaml:6`). Локальный текст — инженерно-дизайнерский и сознательно приземлённый: не обещает сверхъестественных эффектов, физической защиты или лечения (`knowledge/safety/artifacts-course-safety.md:3`). Аудитория — русскоязычные слушатели Arcanum12th.
## Автор и происхождение

- Атрибуция репо: «Created and architected for ASRP by Denis Bachenko» (`.asrp/project.yaml:2`), сгенерировано 2026-09-14 (`.asrp/project.yaml:3`); контекст — 2026-07-01 (`.asrp/context.md:3`).

- Тексты 10 уроков написаны как нейтральные учебные разборы на внешних источниках (музейные коллекции The Met / British Museum, material religion, extended mind) (`knowledge/deep-research/school-context.md:64-65`; `modules/04-magic-machines-wearables/lessons/01-sensory-feedback-i-embodied-interaction/content.md:20-23`, ссылки [REF-001][REF-002]).

- Школьный авторский источник найден, но не использован как основа: прямые фрагменты «Artifacts, amulets: manufacturing and usage technologies» и «The Society of Magi» лежат в submodule arcanum12th-documents (`knowledge/deep-research/school-context.md:34-35`). Автор лекций в репо не назван.

## Структура

- 5 модулей × 2 урока = 10 уроков, все `status: draft` (`README.md:28-33`). Тексты 32-86 строк, написаны полностью (433 строки суммарно).

- M1 Артефакт как система (объект/пользователь/контекст/protocol of use; амулет–талисман–инструмент), M2 Материал, символ, дизайн (материалы, форма, носимость; символические слои), M3 Производство и документация (технологическая карта; версионирование и provenance), M4 Магические машины и wearables (сенсоры и feedback; power/enclosure/durability/privacy), M5 Оценка, этика и эксплуатация (протокол наблюдений; плацебо/ноцебо и ограничения заявлений) (`README.md:29-33`; заголовки в `lesson.yaml`).

- Платформенного снимка (platform-snapshot) в этом репо нет — в отличие от tarot/lucid-dreams; открытый вопрос «есть ли live-экспорт курса» не закрыт (`knowledge/deep-research/open-questions.md:3-6`).

## Статус

- `status: draft`, `remote_id` пуст (`course.yaml:9`, `:3`). Цена/формат не указаны.

- Метрика с сайта по памяти — 1 урок / 15 студентов (`maps/clusters/education.md:54`), т.е. на платформе опубликован минимальный каркас; в репо — 10 готовых черновиков.

- Открыты вопросы: какие артефакты будут делать студенты, есть ли авторские manufacturing-протоколы, фото, BOM (`open-questions.md:5-10`).

## Связи с экосистемой ASRP

- [[daat-crystal]] — прямой связи НЕТ: grep по репо на «DAAT / Inspira / hyperbol / гиперболич» — 0 совпадений; курс про амулеты и носимые объекты, а не про устройство DAAT. Единственный смежный след: школьный документ «Crystals and their possible interaction with… chakras» назван «adjacent crystal/chakra hypothesis; school hypothesis only» (`knowledge/deep-research/school-context.md:38`). Это тот же документ, который анализирует курс extrasensory как «research bridge» (там же упоминаются «гипотетические гравитационные/гиперболические поля», `sources/courses-hub/courses/extrasensory/knowledge/documents/materials-analysis/crystals-energy-centers/analysis.md:13`), но кристальный продукт [[daat-crystal]] ни в одном из двух репо не назван.

- [[hyperbolic-field-theory]] — связи нет: в M4 урок про wearables говорит о сенсорах, вибро-/свето-feedback, батарее, приватности данных — без полей и без гиперболики (`modules/04-magic-machines-wearables/lessons/01-*/content.md:1-30`).

- [[denis-banchenko]] — только атрибуция репо (`.asrp/project.yaml:2`) и школьные фрагменты (`school-context.md:34-35`).

- [[arcanum12th-education]] — платформа; [[asrp-media]] — смежный контекст «UAP и космология» «только для границ спекулятивных артефактов» (`school-context.md:28`).

- [[uap-reverse-engineering]] — косвенно: topic `uap-and-cosmology` использован лишь как boundary-setting (`school-context.md:28`); отдельный репо uap-reverse-engineering есть среди 15 курсов hub.

## Заявления и оговорки

- Заявлено в названии курса: «высокотехнологичные устройства… магические машины — производство и использование» (`course.yaml:5`) — маркетинговая формула; тело курса говорит об ином: эффект «наблюдаемый и повторяемый на уровне внимания, ритма и жеста, а не обещание сверхъестественной силы» (`modules/04-magic-machines-wearables/lessons/01-*/content.md:7-9`).

- Урок M5.2 посвящён плацебо/ноцебо и пределам заявлений (заголовок `lesson.yaml`, `modules/05-evaluation-ethics/lessons/02-*/`) — самоограничение курса.

- Внутреннее расхождение: название обещает «производство», а источниками школьных протоколов изготовления репо не располагает (open-questions:7-8).

## Расхождения с памятью

- Память: «Artifacts as High-Tech Devices (Amulets/Talismans) — 1 / 15 · magic» (`maps/clusters/education.md:54`) — «magic» как категория. Репо: курс написан как дизайн/инженерия и research-этика, магические утверждения не принимаются как факты.

- Память не упоминает связей курса с DAAT/гиперболическим полем — репо их тоже не показывает; гипотеза «artifacts → DAAT Crystal» не подтверждена.

## Что не прочитано

Читались: README, course.yaml, safety, school-context (частично), open-questions, один урок M4 (начало); остальные 9 уроков — только заголовки и размер; `deep-research/sources.yaml`, `research/artifacts-course-references.md`, `.asrp/commands/*`; submodule arcanum12th-documents отсутствует в sparse-клоне.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Artifacts / Amulets—manufacturing and usage technologies—course fragment](../../sources/knowledge/arcanum12th-documents/documents/artifacts-amulets-manufacturing-and-usage-technologies-course-fragment/) — school, фрагмент курса
- [“For the Chosen Ones” or does “Magic” really exist — Part One](../../sources/knowledge/arcanum12th-documents/documents/for-the-chosen-ones-or-does-magic-really-exist-part-one/) — school, упоминает
- [“I See You” is an ancient greeting among one of the African peoples, namely the Zulus](../../sources/knowledge/arcanum12th-documents/documents/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/) — school, продвигает
- [Знай свою “Касту” (Know Your “Caste”)](../../sources/knowledge/arcanum12th-documents/documents/know-your-caste/) — school, упоминает
- [Магические технологии—часть первая (Magical technologies—part one)](../../sources/knowledge/arcanum12th-documents/documents/magical-technologies-part-one/) — school, фрагмент курса
- [Market of Magical forms, objects, and technologies](../../sources/knowledge/arcanum12th-documents/documents/market-of-magical-forms-objects-and-technologies/) — school, фрагмент курса
- [Secret spell known to all USSR citizens from TV screens](../../sources/knowledge/arcanum12th-documents/documents/secret-spell-known-to-all-ussr-citizens-from-tv-screens/) — school, упоминает
- [The seductive mummy, or there would be no happiness, if not for happiness helped](../../sources/knowledge/arcanum12th-documents/documents/the-seductive-mummy-or-there-would-be-no-happiness-if-not-for-happiness-helped/) — school, продвигает
- [The Society of 'Magi'—a fragment of the 'Artifacts' course](../../sources/knowledge/arcanum12th-documents/documents/the-society-of-magi-a-fragment-of-the-artifacts-course/) — school, фрагмент курса
- [Totem or “Magical Animal of Power”](../../sources/knowledge/arcanum12th-documents/documents/totem-or-magical-animal-of-power/) — school, фрагмент курса
- [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lec…](../../sources/knowledge/arcanum12th-documents/documents/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/) — school, упоминает
- [What Covid-19 taught me or how Magic and creating courses helped me survive at the height…](../../sources/knowledge/arcanum12th-documents/documents/what-covid-19-taught-me-or-how-magic-and-creating-courses-helped-me-survive-at-the-height-of-the-pandemic/) — school, продвигает
<!-- materials:end -->
