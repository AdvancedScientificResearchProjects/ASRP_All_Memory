---
title: "Course dossier — Осознанные Сновидения: Первые Трансцендентальные Врата Онейрологии и Онейрогерменевтики (репо lucid-dreams)"
title_ru: "Досье курса — Осознанные Сновидения: Первые Трансцендентальные Врата Онейрологии и Онейрогерменевтики (репо lucid-dreams)"
type: moc
lang: ru
source: "sources/courses-hub/courses/lucid-dreams/README.md"
cluster: education
related: ["[[banchenko-algorithm]]", "[[pub-lucid-dreaming-induction]]"]
status: draft
updated: 2026-11-19
---
# Осознанные Сновидения: Первые Трансцендентальные Врата Онейрологии и Онейрогерменевтики (репо lucid-dreams)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Курс об осознанных снах (ОС), REM-сне, дневнике снов, тестах реальности, WBTB/MILD и безопасной интеграции практики (`sources/courses-hub/courses/lucid-dreams/course.yaml:6`). Аудитория: русскоязычные новички в практике ОС на платформе Arcanum12th (`course.yaml:7`). Репо содержит ДВА разных курса: короткий переписанный научный каркас (4 модуля, 7 уроков) и многомодульный авторский курс Банченко на платформе (9 модулей, 53 урока) — они тематически не пересекаются (`docs/reviews/2026-09-07-external-review.md:105-107`).
## Автор и происхождение

- Атрибуция репо: «Created and architected for ASRP by Denis Bachenko, CEO & Founder» (так, без «Ban-», `.asrp/project.yaml:2`), файл сгенерирован 2026-09-14 (`.asrp/project.yaml:3`); контекст обновлён 2026-07-01 (`.asrp/context.md:3`).

- Первоисточник по замыслу — 28 ASR-транскриптов видео (~18 ч, ~125 тыс. слов), загруженных 2026-06-26: лекции Дениса Банченко «Искусство сновиденья» I–XXIV (без IX), три лекции Татьяны Буриловой (названа «соавтор курса»), трейлер «I-й курс» и интро с НИИ ИВНДиН (`knowledge/transcripts/README.md:3-12`).

- Тексты 7 уроков «переписаны вручную» на основе научной литературы, а не транскриптов; автор «Денис» появляется в уроках без представления (`docs/reviews/2026-09-07-external-review.md:9`, `:55`).

## Структура

- Репо: 4 модуля, 7 уроков, все `status: draft` (`README.md:25-30`; `modules/01-vvedenie-i-bezopasnost/module.yaml:7`; `lesson.yaml` статус draft). M1 Введение и безопасность (2), M2 Базовые навыки осознания (2), M3 Вход в осознанный сон (2), M4 Интеграция и практика (1) (`modules/README.md:23-26`).

- Уроки: «Что такое осознанный сон», «Дневник снов и намерение», «Тесты реальности и память», «Пробуждения и MILD», «WBTB и гипнагогия», «Стабилизация сна», «План практики на 30 дней» (`modules/README.md:32-38`). Тексты 58-113 строк каждый, написаны полностью (wc: 671 строка суммарно).

- Платформа (снимок бэкапа 2026-03-09): 9 модулей, 53 урока, из них 28 с контентом, 118 ДЗ, 2 видео (`knowledge/platform-snapshot/README.md:7`, `:15-24`). Платформенный модуль «Banchenko algorithm» (14 частей) в репо НЕ перенесён (`docs/reviews/2026-09-07-external-review.md:105`, `:222`).

- Заявленные оценивания («зачёт» в M4) не существуют: ни заданий, ни критериев (`docs/reviews/2026-09-07-external-review.md:14`, `modules/README.md:16`).

## Статус

- `status: draft`, `remote_id` пуст, т.е. репо к платформе не синхронизировано (`course.yaml:9`, `:3`; `README.md:36`). Цена/формат в репо не указаны. Публикация гейтится планом `arcanum12th publish apply --confirm` (`README.md:68-70`).

- Внешнее ревью 2026-09-07: два блокера — заголовок обещает больше, чем есть; решение о судьбе 53 платформенных уроков не зафиксировано (`docs/reviews/2026-09-07-external-review.md:184-186`).

- Научный корпус: 18 публикаций ядра (LaBerge 1981, Voss 2009, Aspy 2020, Tan&Fan 2023 и др.) с DOI/PMID, собран 2026-06-26 (`knowledge/research/lucid-dreaming-publications.md:3`, `:11-43`) — публикации ASRP/Банченко в корпусе отсутствуют.

## Связи с экосистемой ASRP

- [[banchenko-algorithm]] — НЕ в уроках репо; в платформенном курсе — отдельный модуль из 14 частей (`knowledge/deep-research/school-context.md:74`); статья ASRP.media «The Banchenko Algorithm» помечена MEDIA-011 как «внутренний health/research claim, использовать осторожно» (`knowledge/source-materials/asrp-media.md:31`), в tsv карантин; ревью: «не перенесён — правильное решение» (`docs/reviews/2026-09-07-external-review.md:59`, `:222`).

- [[pub-lucid-dreaming-induction]] — в репо НЕ цитируется: ни DOI 10.15761/JBN.1000134, ни Banchenko 2023 нет в каталоге публикаций (`knowledge/research/lucid-dreaming-publications.md:7-43`); grep по репо (вне транскриптов) на «Banchenko/патент/DOI ASRP» даёт только атрибуцию и MEDIA-011.

- [[denis-banchenko]] — лектор транскриптов и автор «приёмов от автора» (сжатие кулака, «цикл взглядов руки→объект») (`knowledge/transcripts/README.md:8`; `docs/reviews/2026-09-07-external-review.md:55`, `:51-52`).

- [[tatyana-burilova]] — соавтор курса, три лекции (`knowledge/transcripts/README.md:9`).

- [[ihna-ras]] — интро «с НИИ ИВНДиН» и упоминание лаборатории физиологии сна (Дорохов) в транскрипте (`knowledge/transcripts/README.md:10`; `knowledge/source-materials/asrp-media.md:15`).

- [[body-food-system]] — заявлено только в названии курса («Система Питания Человеческого Тела / Body Food System» на генетике и микробиоме); в уроках отсутствует (`course.yaml:5`; `docs/reviews/2026-09-07-external-review.md:97`).

- [[arcanum12th-education]] — платформа; [[asrp-media]] — 12 материалов MEDIA-001..012 как контекст (`knowledge/source-materials/asrp-media.md:11-32`).

- [[pub-dream-synchronisation]] — связи нет: «синхрон*» встречается в транскриптах лишь в обычном смысле (11 файлов по 1-2 раза), публикации курсом не используются.

## Заявления и оговорки

- Заявлено (маркетинг): VR, нейротренинг, «технологии тренировки ориентации в многомерных пространствах», Body Food System; на платформе — «все участники сообщают о значительных позитивных изменениях» (`course.yaml:5`; ревью `:12`). Уроков под это нет.

- Внутри уроков: ни одна техника индукции не надёжна (Stumbrys 2012), MILD ~15-20% ночей (Aspy 2020) — курс сам занижает ожидания (`docs/reviews/2026-09-07-external-review.md:9`, `:23`).

- Ревью нашло 3 неверные атрибуции (Schredl 2025, Baird 2019, Aspy 2017) и спорные «гамма 40 Гц», «корреляция→причинность» (`:35-47`).

- Школьные материалы (кокон, точка сборки, адренохром) помечены как модель автора/карантин (`knowledge/source-materials/school.md:23-27`).

## Расхождения с памятью

- Память: «Lucid Dreams — 33 урока / 65 студентов» (`maps/clusters/education.md:52`, метрики с сайта 2026-07-09). Репо: 7 уроков локально, 53 (28 с контентом) в снимке платформы 2026-03-09. 33 нигде в репо не найдено — вероятно, число публичных на сайте уроков; сверить с сайтом.

- Память связывает курс с [[pub-lucid-dreaming-induction]] «по seed» (`maps/publication-lineage.md:30`); репо этой связи не подтверждает (публикация не цитируется), подтверждает лишь платформенный модуль «Banchenko algorithm».

- Память: карточка курса прямо ссылается на Body Food System (`education.md:64`) — верно только для заголовка (`course.yaml:5`).

## Что не прочитано

Транскрипты (28 файлов, ~125 тыс. слов) — только grep на «Банченко/алгоритм/синхрон»; тексты 7 уроков — только заголовки и ревью; `platform-snapshot/backup-export/` (в sparse-клоне нет, только README), `knowledge/deep-research/sources.yaml` (выборочно), `research-brief.md`, PDF корпуса.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [ASRP.art: Awakening art or how a dream becomes the soul of the canvas](../../sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/) — media, продвигает
- ["It's as if you become a superhuman with super vision and a sense of the world." An unusu…](../../sources/knowledge/media-documents/documents/its-as-if-you-become-a-superhuman-with-super-vision-and-a-sense-of-the-world-an-unusual-dream-during-scientific-research/) — media, упоминает
- [Adrenochrome, or how to become a superhuman—fragment of the course "The Art of Dreaming—T…](../../sources/knowledge/arcanum12th-documents/documents/adrenochrome-or-how-to-become-a-superhuman-fragment-of-the-course-the-art-of-dreaming-the-first-gate/) — school, фрагмент курса
- [“Consciousness access to the subconscious and direct control of the body”—“Autonomous ner…](../../sources/knowledge/arcanum12th-documents/documents/consciousness-access-to-the-subconscious-and-direct-control-of-the-body-autonomous-nervous-system-course-fragm/) — school, фрагмент курса
- [Eleven or all twelve dimensions of your consciousness—fragment of the course 'The Art of…](../../sources/knowledge/arcanum12th-documents/documents/eleven-or-all-twelve-dimensions-of-your-consciousness-fragment-of-the-course-the-art-of-lucid-dreaming-the-fir/) — school, фрагмент курса
- [How to Call the “Other Side”, or About the Phenomenon of Electronic Voice](../../sources/knowledge/arcanum12th-documents/documents/how-to-call-the-other-side-or-about-the-phenomenon-of-electronic-voice/) — school, продвигает
- [“I See You” is an ancient greeting among one of the African peoples, namely the Zulus](../../sources/knowledge/arcanum12th-documents/documents/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/) — school, продвигает
- [Market of Magical forms, objects, and technologies](../../sources/knowledge/arcanum12th-documents/documents/market-of-magical-forms-objects-and-technologies/) — school, упоминает
- ['Psychokinesis', 'Psionics' are myths and charlatan fabrications?](../../sources/knowledge/arcanum12th-documents/documents/psychokinesis-psionics-are-myths-and-charlatan-fabrications/) — school, упоминает
- [Secret spell known to all USSR citizens from TV screens](../../sources/knowledge/arcanum12th-documents/documents/secret-spell-known-to-all-ussr-citizens-from-tv-screens/) — school, упоминает
- [The power of attraction or the 6th systemic channel of 'The Genius of Planet Earth' and t…](../../sources/knowledge/arcanum12th-documents/documents/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/) — school, продвигает
- [The Society of 'Magi'—a fragment of the 'Artifacts' course](../../sources/knowledge/arcanum12th-documents/documents/the-society-of-magi-a-fragment-of-the-artifacts-course/) — school, упоминает
- [Точка Сборки — фрагмент курса 'Искусство Сновидений' — 'Первые врата' (вторая лекция втор…](../../sources/knowledge/arcanum12th-documents/documents/tochka-sborki-fragment-kursa-iskusstvo-snovideniy-pervye-vrata-vtoraya-lektsiya-vtorogo-tsikla-chast-vtoraya-m/) — school, фрагмент курса
- [Точка Сборки — фрагмент курса 'Искусство Сновидений' — 'Первые врата' (вторая лекция втор…](../../sources/knowledge/arcanum12th-documents/documents/tochka-sborki-fragment-kursa-iskusstvo-snovideniy-pervye-vrata-vtoraya-lektsiya-vtorogo-tsikla-chast-vtoraya-m/) — school, продвигает
- [Totem or “Magical Animal of Power”](../../sources/knowledge/arcanum12th-documents/documents/totem-or-magical-animal-of-power/) — school, упоминает
- [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lec…](../../sources/knowledge/arcanum12th-documents/documents/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/) — school, фрагмент курса
- [“What Are Dreams”—a fragment of the course—“The Art of Dreaming”—“First Gates” (first lec…](../../sources/knowledge/arcanum12th-documents/documents/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/) — school, продвигает
- [What Covid-19 taught me or how Magic and creating courses helped me survive at the height…](../../sources/knowledge/arcanum12th-documents/documents/what-covid-19-taught-me-or-how-magic-and-creating-courses-helped-me-survive-at-the-height-of-the-pandemic/) — school, продвигает
- [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second…](../../sources/knowledge/arcanum12th-documents/documents/what-is-cocoon-the-art-of-dreaming-first-gate/) — school, фрагмент курса
- [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second…](../../sources/knowledge/arcanum12th-documents/documents/what-is-cocoon-the-art-of-dreaming-first-gate/) — school, продвигает
<!-- materials:end -->
