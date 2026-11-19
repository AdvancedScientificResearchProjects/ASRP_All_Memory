---
title: "Course dossier — Body Building / Биомеханика, техника и тренировочный процесс (репо body-building)"
title_ru: "Досье курса — Body Building / Биомеханика, техника и тренировочный процесс (репо body-building)"
type: moc
lang: ru
source: "sources/courses-hub/courses/body-building/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Body Building / Биомеханика, техника и тренировочный процесс (репо body-building)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Практический курс о тренировках: техника базовых движений, мышечная активация, прогрессия нагрузки, гипертрофия, восстановление, индивидуализация (`sources/courses-hub/courses/body-building/README.md:7-11`). Лендинговая формула: «полноценный онлайн-курс по биомеханике, технике и построению тренировочного процесса», «индивидуальный подход вместо массового фитнеса» (`knowledge/source-materials/landing-context.md:7-15`) — помечена как позиционирование, не evidence (`:19-21`). Аудитория: новички и продолжающие в силовых тренировках, русскоязычные.
## Автор и происхождение

- Атрибуция репо: «Created and architected for ASRP by Denis Bachenko» (`.asrp/project.yaml:2`), сгенерировано 2026-09-14 (`.asrp/project.yaml:3`).

- Формулировки курса взяты с сайта школы: `asrp-core/arcanum12th-core/website/lang/ru.json` (`knowledge/source-materials/README.md:7`). Авторских методичек, лекций и платформенных материалов в репо нет — открытый вопрос «есть ли авторские методички по технике, ограничениям, плану» (`knowledge/deep-research/open-questions.md:9-11`).

- Уроки — новый нейтральный текст на публикациях (ACSM, Schoenfeld, Morton, Helms, Behm, WHO) (`knowledge/research/bodybuilding-references.md:10`; `knowledge/deep-research/school-context.md:35`); прямых материалов школы по бодибилдингу в локальном индексе «не найдено» (`school-context.md`, строка таблицы про arcanum12th-documents).

## Структура

- 5 модулей × 2 урока = 10 уроков, все `status: draft` (`README.md:28-32`; `lesson.yaml` ×10). Тексты 48-98 строк, написаны полностью (841 строка суммарно; самый короткий — «Карта курса и цели», 48).

- M1 Введение и безопасность (карта курса и цели; safety и самодиагностика), M2 Биомеханика и техника (базовые движения; ошибки и коррекция), M3 Мышечная активация и гипертрофия (мышечное чувство; объём–интенсивность–прогрессия), M4 Программирование (сплит, частота, восстановление; питание, белок, контроль прогресса), M5 Индивидуализация и план (ограничения и боль; 8-недельный план) (`modules/README.md:15-21`).

- В отличие от соседних курсов нет `course.yaml` — только `arcanum.yaml` с `course_id: 5d4b7b47-…` (`arcanum.yaml:2`); нет `docs/`, нет снимка платформы.

## Статус

- Статус `draft` во всех модулях и уроках; `remote_id` не заполнен (`modules/01-vvedenie-i-bezopasnost/module.yaml:9`, `:3`). Цена/формат не указаны.

- Открытый вопрос: «есть ли опубликованные уроки, ДЗ, видео для course ID» (`open-questions.md:3-5`). По памяти на сайте — нулевая витрина 0/0 (`maps/clusters/education.md:57-58`), т.е. курс не запущен.

- Safety: курс «не является медицинской/физиотерапевтической/реабилитационной услугой», перечислены стоп-правила (боль, онемение, одышка) (`knowledge/safety/training-safety.md:3-8`).

## Связи с экосистемой ASRP

- [[arcanum12th-education]] — платформа/сайт школы как источник лендинга (`knowledge/source-materials/README.md:7`).

- [[asrp-media]] — единственная ASRP-связь по контенту: интервью с проф. Д. Эрлахером «Training athletes in their sleep: lucid dream induction, VR» (MEDIA-001), использовано как контекст моторного обучения и mental practice для M2/M5 (`knowledge/deep-research/sources.yaml:189-195`; `research-brief.md:107-110`); оговорка: переноса навыка без дневной практики не обещать.

- Курс lucid-dreams — тот же интервью Эрлахера (MEDIA-009) используется там для M4 (`sources/courses-hub/courses/lucid-dreams/knowledge/source-materials/asrp-media.md:24`).

- [[body-food-system]] — НЕТ связи: несмотря на «Body» в названии, модуль M4.2 «Питание, белок и контроль прогресса» даёт общую рамку (белок на каждый приём пищи) и прямо отрицает лечебную диету (`modules/04-programmirovanie-trenirovok/lessons/02-pitanie-belok-i-kontrol-progressa/content.md:11-14`, `:75`); генетика/микробиом не упоминаются (grep «Body Food|микробиом» — 0). Курсы lucid-dreams и extrasensory в заголовках на Body Food System ссылаются, этот — нет.

- Связей с [[banchenko-algorithm]], [[daat-crystal]], [[inspira-x]], гиперболическим полем, патентами: нет (grep — 0).

- [[denis-banchenko]] — только атрибуция репо (`.asrp/project.yaml:2`).

## Заявления и оговорки

- Заявлено лендингом (маркетинг): «безопасная прогрессия без травм», «постановка техники от нуля», «индивидуальный подход» (`landing-context.md:13-15`). Безопасность «без травм» — слишком сильная формула; в safety-файле тон осторожнее (`training-safety.md:3-8`).

- Уроки опираются на мета-анализы (напр. по белку, `modules/04-*/lessons/02-*/content.md:21`), научных заявлений от лица ASRP нет.

- Внутреннее расхождение: название курса (Body Building / бодибилдинг) vs содержание (общая силовая подготовка/гипертрофия без соревновательной специфики); в repo нет слова «женщин» (grep по репо — 0), тогда как в памяти курс назван «Bodybuilding for Women».

## Расхождения с памятью

- Память: «Bodybuilding for Women» в нулевой витрине 0/0 (`maps/clusters/education.md:57-58`). В репо ни `women`, ни «женщин» нет; курс в README назван «Body Building / Биомеханика, техника и тренировочный процесс» (`README.md:3`). Либо подзаголовок на сайте добавлен отдельно, либо «for Women» — особенность витринного названия; в репо не подтверждено.

- Память помещает курс среди «нулевых»; репо показывает 10 готовых черновиков — разрыв «репо ≫ публикация».

## Что не прочитано

Читались: README, modules/README, arcanum.yaml, landing-context, source-materials/README, safety (начало), open-questions, research-brief (фрагмент), M4.2 (grep и начало); остальные 9 уроков — только заголовки/размеры; `sources.yaml`, `bodybuilding-references.md`, `.asrp/commands/*`; submodules (asrp.media-documents, arcanum12th-documents) отсутствуют в sparse-клоне.
