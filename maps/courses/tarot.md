---
title: "Course dossier — Курс по технологии взаимодействия и синергии в системе Таро как области исследования: семиотика, метаанализ и герменевтика в исследовании сознания через архетипы (репо tarot, рабочее имя «Таро: семиотика и герменевтика»)"
title_ru: "Досье курса — Курс по технологии взаимодействия и синергии в системе Таро как области исследования: семиотика, метаанализ и герменевтика в исследовании сознания через архетипы (репо tarot, рабочее имя «Таро: семиотика и герменевтика»)"
type: moc
lang: ru
source: "sources/courses-hub/courses/tarot/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Курс по технологии взаимодействия и синергии в системе Таро как области исследования: семиотика, метаанализ и герменевтика в исследовании сознания через архетипы (репо tarot, рабочее имя «Таро: семиотика и герменевтика»)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Исследовательский курс о Таро как языке символов: история, семиотика, архетипы, герменевтика, метаанализ интерпретаций и дисциплина журнала (`sources/courses-hub/courses/tarot/course.yaml:6`). Рамка — культурно-семиотическая, «не обещать предсказания, лечение или знание будущего» (`README.md:58`). Аудитория — русскоязычные слушатели платформы Arcanum12th (`course.yaml:7`).
## Автор и происхождение

- Атрибуция репо: «Created and architected for ASRP by Denis Bachenko» (`.asrp/project.yaml:2`), сгенерировано 2026-09-14 (`.asrp/project.yaml:3`); контекст обновлён 2026-07-01 (`.asrp/context.md:3`).

- 10 локальных уроков — нейтральный научно-популярный текст на внешних источниках (Peirce, Britannica, «A Wicked Pack of Cards» и др.), а не пересказ авторских лекций (`knowledge/research/tarot-course-references.md:5-11`; `modules/01-history-evidence-boundaries/lessons/01-*/content.md:7-11`).

- Платформенный оригинал — школьный курс «Таро как наука: краткий курс по гаданию на картах таро для начинающих» (поток 005 в бэкапе) (`knowledge/deep-research/school-context.md:50`). Авторство лекций в репо не названо.

## Структура

- 5 модулей × 2 урока = 10 уроков, все `status: draft` (`README.md:26-32`; `lesson.yaml` ×10). Тексты 35-101 строка, написаны полностью (750 строк в сумме).

- M1 История и границы (карта колод; evidence ladder), M2 Семиотика (знак/индекс/икона/символ; композиция карты), M3 Архетипы (архетип как модель, не диагноз; сознание/проекция), M4 Герменевтика (расклад как протокол; тезис–контртезис), M5 Метаанализ (кодирование наблюдений; этика чтения) (`README.md:28-32`).

- Платформенный снимок (бэкап 2026-03-09): 13 модулей, 52 урока (50 с контентом), 188 ДЗ, 0 видео (`knowledge/platform-snapshot/README.md:15-24`; `school-context.md:15-24`). Т.е. репо покрывает ~19% структуры платформы.

## Статус

- `status: draft`, `remote_id` пуст — не синхронизировано с платформой (`course.yaml:9`, `:3`). Цена и формат не указаны.

- Открытые вопросы редакции (лицензии на изображения колод, «works»-язык, дисклеймеры для чтения про здоровье) не закрыты (`knowledge/deep-research/open-questions.md:5-29`).

- Нет `docs/reviews/` — внешнего ревью, как у lucid-dreams/extrasensory, нет.

## Связи с экосистемой ASRP

- [[uspto-copyright-office]] / US Copyright TXu002122428 — репо НЕ упоминает ни номер, ни «copyright» как регистрацию (grep `TXu|copyright` по репо: только оговорки об авторских правах книг, `knowledge/deep-research/sources.yaml:35`). Косвенно совпадает название: регистрация «The short divination tarot couse for beginners» (2018-10-23, `materials/identifiers.md:43`) ≈ школьный поток «Таро как наука: краткий курс по гаданию… для начинающих» (`school-context.md:50`). Совпадение по смыслу, не по ID; сам репо — переписанный нейтральный курс, а не тот текст.

- [[denis-banchenko]] — автор школьных материалов и интервью «От тёмной стороны силы к свету знаний», использованных как контекст (`school-context.md:62-84`), и атрибуции репо (`.asrp/project.yaml:2`).

- [[arcanum12th-education]] — платформа; материалы «6-й системный канал…расклад в Таро», «Кокон», «Точка сборки», «Знай свою касту» — школьный язык, «не доказательство предсказания» (`school-context.md:60-69`, `:84`).

- Курс extrasensory (репо) — пересечение: модуль 6 «Таро и стихии» и практикум Малых Арканов (M8, 12 уроков) (`sources/courses-hub/courses/extrasensory/README.md:60`, `:62`); название extrasensory включает «систему Таро» (`extrasensory/course.yaml:5-10`).

- [[asrp-media]] — медиа-тексты как контекст символической интерпретации и дневниковой культуры (`school-context.md:71-84`).

- Связей с [[banchenko-algorithm]], [[daat-crystal]], гиперболическим полем, патентами: в репо нет (grep по DAAT/Inspira/hyperbol/patent — 0).

## Заявления и оговорки

- Курс сознательно ограничивает claims: evidence ladder из 4 ступеней (факт / гипотеза / практическая рамка / личная интерпретация), «значения карт» — не факты (`modules/01-history-evidence-boundaries/lessons/02-*/content.md:7-20`).

- Историческая тезис-реконструкция (игра XV в. → «египетская» атрибуция конца XVIII в. → оккультизм XIX в.) подана как документированная, со ссылками на REF-002/006 (`lessons/01-*/content.md:9-13`).

- Название курса в `course.yaml:5` («технология взаимодействия и синергии… исследование сознания через архетипы») звучит громче содержания (10 нейтральных уроков) — тот же тип разрыва, что у lucid-dreams.

## Расхождения с памятью

- Память: «Tarot — 25 уроков / 96 студентов» (`maps/clusters/education.md:51`). Репо: 10 локальных уроков; платформа по снимку 2026-03: 52 урока. 25 не найдено нигде — вероятно, метрика сайта.

- Память: «taro (future entity) — справочник таро (репо `TARO`; US Copyright TXu002122428)» (`education.md:59`). В courses-hub такого репо нет (15 репо: список `sources/courses-hub/courses/`), копирайт относится к более раннему 2018 тексту про гадание (`materials/identifiers.md:43`), а репо tarot — исследовательский курс без номера. Связь «tarot-course ↔ TXu002122428» — гипотеза по названию, не факт.

## Что не прочитано

Уроки читались выборочно (M1 оба урока и заголовки остальных 8); `knowledge/deep-research/sources.yaml` (список ссылок), `research-brief.md`; платформенный `backup-export/` и submodule `arcanum12th-documents` отсутствуют в sparse-клоне; `.asrp/commands/*` пропущены.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Does Magic Exist](../../sources/knowledge/arcanum12th-documents/documents/does-magic-exist/) — school, продвигает
- [“For the Chosen Ones” or does “Magic” really exist — Part One](../../sources/knowledge/arcanum12th-documents/documents/for-the-chosen-ones-or-does-magic-really-exist-part-one/) — school, упоминает
- [“For the chosen ones” or does “Magic” really exist — part two](../../sources/knowledge/arcanum12th-documents/documents/for-the-chosen-ones-or-does-magic-really-exist-part-two/) — school, продвигает
- [How to become a successful person or what am I doing wrong](../../sources/knowledge/arcanum12th-documents/documents/how-to-become-a-successful-person-or-what-am-i-doing-wrong/) — school, продвигает
- [Знай свою “Касту” (Know Your “Caste”)](../../sources/knowledge/arcanum12th-documents/documents/know-your-caste/) — school, продвигает
- [Market of Magical forms, objects, and technologies](../../sources/knowledge/arcanum12th-documents/documents/market-of-magical-forms-objects-and-technologies/) — school, упоминает
- [Мотивация и шкала ценностей или продолжение истории с “Кастами” (Motivation and value sca…](../../sources/knowledge/arcanum12th-documents/documents/motivation-and-value-scale-or-the-continuation-of-the-story-with-castes/) — school, продвигает
- [Философия и тайный смысл - “Donation” (Philosophy and the secret meaning - 'Donation')](../../sources/knowledge/arcanum12th-documents/documents/philosophy-and-the-secret-meaning-donation/) — school, упоминает
- [The power of attraction or the 6th systemic channel of 'The Genius of Planet Earth' and t…](../../sources/knowledge/arcanum12th-documents/documents/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/) — school, фрагмент курса
- [The power of attraction or the 6th systemic channel of 'The Genius of Planet Earth' and t…](../../sources/knowledge/arcanum12th-documents/documents/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/) — school, продвигает
- [The Society of 'Magi'—a fragment of the 'Artifacts' course](../../sources/knowledge/arcanum12th-documents/documents/the-society-of-magi-a-fragment-of-the-artifacts-course/) — school, упоминает
- [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lec…](../../sources/knowledge/arcanum12th-documents/documents/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/) — school, упоминает
- [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second…](../../sources/knowledge/arcanum12th-documents/documents/what-is-cocoon-the-art-of-dreaming-first-gate/) — school, упоминает
- [Why would an eagle need binoculars if it won't even look at a hummingbird, or how officia…](../../sources/knowledge/arcanum12th-documents/documents/why-would-an-eagle-need-binoculars-if-it-wont-even-look-at-a-hummingbird/) — school, продвигает
- [You Have the Right](../../sources/knowledge/arcanum12th-documents/documents/you-have-the-right/) — school, продвигает
- [You Have the Right](../../sources/knowledge/arcanum12th-documents/documents/you-have-the-right/) — school, сообщает о результатах
<!-- materials:end -->
