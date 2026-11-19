---
title: "Course dossier — Нейроинженерия: Метафизическая активация экстрасенсорного восприятия путем разблокировки малоактивных областей головного мозга (репо extrasensory; EN: Neuroengineering: Metaphysical Activation of Extrasensory Perception)"
title_ru: "Досье курса — Нейроинженерия: Метафизическая активация экстрасенсорного восприятия путем разблокировки малоактивных областей головного мозга (репо extrasensory; EN: Neuroengineering: Metaphysical Activation of Extrasensory Perception)"
type: moc
lang: ru
source: "sources/courses-hub/courses/extrasensory/README.md"
cluster: education
related: ["[[body-food-system]]"]
status: draft
updated: 2026-11-19
---
# Нейроинженерия: Метафизическая активация экстрасенсорного восприятия путем разблокировки малоактивных областей головного мозга (репо extrasensory; EN: Neuroengineering: Metaphysical Activation of Extrasensory Perception)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Двуязычный (RU/EN) курс-репо об «экстрасенсорном восприятии» как авторской системе практики ASRP с явными исследовательскими границами, safety-вратами и «лестницей доказательности» (`sources/courses-hub/courses/extrasensory/README.md:9-11`, `:23-26`). Модель — «нулевой человек → оператор-исследователь, а не медиум» (`knowledge/COURSE_STRUCTURE.md:40`, блок «Method Update»). Аудитория — взрослые читатели платформы Arcanum12th; возраст 18+ и кризисные контакты в курсе отсутствуют (`docs/reviews/2026-10-26/SYNTHESIS.md:36`, `:45`).
## Автор и происхождение

- Источник — видеолекции: «Основы экстрасенсорики» 1–4 (монологи Дениса Банченко) и «Касты» I–XI (интервью Денис × Юлия Химяк, психолог) (`knowledge/COURSE_STRUCTURE.md:26-29`; `knowledge/ANALYSIS.md:15`, `:32`). Транскриптов ~108 613 слов, видео — 15 (COURSE_STRUCTURE:3) либо 16 (`README.md:83`) — внутренняя неточность.

- Соавторская «практическая ось» — Владислава Семилетова (подготовка, Анахата, мандалы, стихии, экзамены) (`knowledge/COURSE_STRUCTURE.md:47`); традиционный digest Малых Арканов — по Мосолову (там же, `:48`). Правки M1-U2 по ревью Т. Буриловой (коммит 62fbcf8) (`docs/reviews/2026-09-07-verification.md:8`).

- Платформа и ID: `id: 563a5377-6652-4c40-887c-90fba98c9c37`, locales ru/en (`course.yaml:3`, `:11-14`). Дерево ведётся ветками `main` + `lang/ru` + `lang/en` (`README.md:33-35`). Размер репо ~16 МБ в sparse-клоне; ревью называет pack ~288 МиБ (`docs/reviews/2026-10-26/SYNTHESIS.md:40`).

## Структура

- 9 модулей, 40 уроков, 40 домашних заданий (`README.md:32`, `:53-63`); по дереву: 40 `lesson.yaml` (find).

- M1 Вступление (1+урок-«предание о происхождении магии»), M2 Касты и эволюция сознания (3), M3 Основа экстрасенсорики (4), M4 Пробуждение сенситивности (4–5), M5 Механика восприятия (3), M6 Таро и стихии (3), M7 Интеграция и групповая практика (3), M8 Практикум Малых Арканов (12), M9 Многомерный мир и единая традиция (4) (`README.md:55-63`; список каталогов `modules/*/lessons`).

- Планируемое: «Высшая школа экстрасенсорики» — 48-недельный трек и мастер-программа, статус «проект» (`knowledge/COURSE_STRUCTURE.md:42-50`; `docs/reviews/2026-09-07-verification.md:39`).

- Исследовательский корпус: 8 областей, 160 источников; инвентарь 16 видео с ASR (`README.md:82-83`).

## Статус

- `DRAFT`; публикация «GATED» планами CLI (`README.md:7`, `:32-37`). Заглушек и TODO в `modules/` — 0 (`docs/reviews/2026-10-26/SYNTHESIS.md:21`).

- Ревью 2026-10-26 (HEAD da93c27): «выпуск в нынешнем виде не рекомендован» (`docs/reviews/2026-10-26/deep/SYNTHESIS.md:3`); критично: заголовок/описание, псевдофизиология под ярлыком mainstream, копирайтные PDF в git (`SYNTHESIS.md:40-43`).

- Метрика по памяти — 1 урок / 5 студентов (`maps/clusters/education.md:55`); локально 40 уроков. Репо в памяти помечено «~284 MB» (education.md:55).

## Связи с экосистемой ASRP

- [[body-food-system]] — «сильнейшая привязка»: Касты VI (питание/вода под генотип), Основы 3–4 (дофамин, омега-3, гаплогруппы); но в 40 уроках генетики/микробиома нет, только в заголовке (`knowledge/COURSE_STRUCTURE.md:130`; `course.yaml:8-9`; `docs/reviews/2026-09-07-verification.md:23`, `:47`).

- [[daat-crystal]] — прямой связи НЕТ (grep «DAAT» — 0). Единственные кристаллы — аналитическая записка к школьному документу «Crystals and… human energy centers», «research bridge» с оговоркой, что гравитационные/гиперболические поля — гипотетичны (`knowledge/documents/materials-analysis/crystals-energy-centers/analysis.md:13`); М1-У2 содержит «пьезо/резонанс кристаллов» как cargo-cult мост (`docs/reviews/2026-09-07-verification.md:27`) и коммерческие ссылки на маркетплейс (там же, `:30`).

- [[hyperbolic-field-theory]] — только в аналитике, не в уроках: «гипер-поля почти не звучат явно» (`knowledge/COURSE_STRUCTURE.md:134`); анализ «Время как лекарство» называет «гиперболически модулированные поля» центральным, но неопределённым механизмом (`knowledge/documents/materials-analysis/time-as-medicine/analysis.md:39`, `:62`).

- [[temporal-desynchronization]] / [[vadim-chernobrov]] — через тот же анализ: «локальная девиация хода времени», Козырев, Чернобров — «спорные или спекулятивные» (`time-as-medicine/analysis.md:33`, `:62`, `:72`).

- [[ivan-savelev]] — claim по Савельеву в M3-U1 («люди как разные виды») не понижен (`docs/reviews/2026-09-07-verification.md:25`).

- [[denis-banchenko]] — главный лектор и автор author-model; интервью «От тёмной стороны силы к свету знаний» (`knowledge/media/materials-analysis/dark-side-to-light-of-knowledge/analysis.md:11`). [[tatyana-burilova]] — ревьюер M1-U2.

- [[banchenko-algorithm]] / lucid-dreams — «Осознанные сны» привязаны к Кастам V–XI и Основам 1/3/4 (мир снов Нецах) (`COURSE_STRUCTURE.md:131`); уроки о дневнике снов — PRACTICE-002 (`knowledge/practices/PRACTICE-002-dream-diary.md`); алгоритма Банченко как метода нет.

- Курсы tarot и breathing-practices — M6/M8 (Таро, Малые Арканы) пересекаются с tarot; дыхательный фрагмент 4.1 вынесен в breathing-practices (`sources/courses-hub/courses/breathing-practices/knowledge/asrp-extrasens-4.1_dyhanie.md:1`); название курса включает «девиацию дыхания и систему Таро» (`course.yaml:10`).

- [[inspira-x]] — нет (grep — 0 в уроках; «inspiration» в M2-U1 — бытовое слово).

## Заявления и оговорки

- Заявлено (маркетинг, `course.yaml:5-10`): нейроинженерия, «разблокировка малоактивных областей мозга», нейротренинг, «высокие технологии» — курс сам называет «разблокировку» мифом (`SYNTHESIS.md:42`).

- Авторская модель: касты, ментал, точка сборки, тонкие тела, демиурги, духи стихий, «вознесение», «война цивилизаций» — внутренняя картина, а не наука (`COURSE_STRUCTURE.md:137`). Три слоя маркировки: `author_model`, `contested`, `mainstream` (`README.md:67-69`).

- Псевдофизиология в голосе системы («загустела кровь», «закон теплопередачи…») — ярлык `mainstream_supported` (`docs/reviews/2026-10-26/SYNTHESIS.md:41`, `:43`); «отрицание экстрасенсорики не случайно» — конспирологический крючок (`docs/reviews/2026-09-07-verification.md:28`).

- Внутренние расхождения: «21 урок»/«7 модулей» в COURSE_STRUCTURE (`:14`, `:38`) vs 40/9 в README; 15 vs 16 видео.

## Расхождения с памятью

- Память: «Extrasensory / Neuroengineering — 1 / 5 · psychophysiological» (`maps/clusters/education.md:55`) — категория «psychophysiological» не соответствует содержанию: курс эзотерический, с маркерами author_model.

- Память: карточка курса ссылается на Body Food System (`education.md:64`) — верно для заголовка и аналитики, не для уроков. Связь с DAAT/гиперболическим полем в памяти не заявлена и репо её тоже не подтверждает.

## Что не прочитано

Уроки (40 × ru/en, ~178 файлов contents) — только структура и цитаты из ревью; транскрипты `knowledge/transcripts/`, `knowledge/research/` (160 источников), `reports/session55|63`, `docs/reviews/2026-10-26/01-13` (кроме SYNTHESIS), `knowledge/documents/denis-drafts/`, `.asrp/`. Папка весит больше (PDF в private-only/ и `Errors/` не клонированы).

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [“For the Chosen Ones” or does “Magic” really exist — Part One](../../sources/knowledge/arcanum12th-documents/documents/for-the-chosen-ones-or-does-magic-really-exist-part-one/) — school, упоминает
- [How to become a successful person or what am I doing wrong](../../sources/knowledge/arcanum12th-documents/documents/how-to-become-a-successful-person-or-what-am-i-doing-wrong/) — school, продвигает
- [“I See You” is an ancient greeting among one of the African peoples, namely the Zulus](../../sources/knowledge/arcanum12th-documents/documents/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/) — school, продвигает
- [Знай свою “Касту” (Know Your “Caste”)](../../sources/knowledge/arcanum12th-documents/documents/know-your-caste/) — school, продвигает
- [Market of Magical forms, objects, and technologies](../../sources/knowledge/arcanum12th-documents/documents/market-of-magical-forms-objects-and-technologies/) — school, упоминает
- [Secret spell known to all USSR citizens from TV screens](../../sources/knowledge/arcanum12th-documents/documents/secret-spell-known-to-all-ussr-citizens-from-tv-screens/) — school, упоминает
- [The Society of 'Magi'—a fragment of the 'Artifacts' course](../../sources/knowledge/arcanum12th-documents/documents/the-society-of-magi-a-fragment-of-the-artifacts-course/) — school, упоминает
- [What is 'Cocoon'— a fragment of the course—'The Art of Dreaming'—'The First Gate' (second…](../../sources/knowledge/arcanum12th-documents/documents/what-is-cocoon-the-art-of-dreaming-first-gate/) — school, упоминает
- [Why would an eagle need binoculars if it won't even look at a hummingbird, or how officia…](../../sources/knowledge/arcanum12th-documents/documents/why-would-an-eagle-need-binoculars-if-it-wont-even-look-at-a-hummingbird/) — school, продвигает
- [You Have the Right](../../sources/knowledge/arcanum12th-documents/documents/you-have-the-right/) — school, продвигает
<!-- materials:end -->
