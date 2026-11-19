---
title: "Course dossier — Дыхательные практики (репо breathing-practices)"
title_ru: "Досье курса — Дыхательные практики (репо breathing-practices)"
type: moc
lang: ru
source: "sources/courses-hub/courses/breathing-practices/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Дыхательные практики (репо breathing-practices)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория

Safety-aware курс о физиологии дыхания, самонаблюдении, медленном дыхании, HRV/biofeedback и интеграции практики в учёбу/спорт/стресс «без медицинских обещаний» (`sources/courses-hub/courses/breathing-practices/course.yaml:6`). Аудитория — русскоязычные новички платформы Arcanum12th (`course.yaml:7`); по метрике сайта это самый массовый курс школы (127 студентов, `maps/clusters/education.md:53`).
## Автор и происхождение

- Атрибуция репо: «Created and architected for ASRP by Denis Bachenko» (`.asrp/project.yaml:2`), сгенерировано 2026-09-14 (`.asrp/project.yaml:3`); контекст — 2026-07-01 (`.asrp/context.md:3`).

- 10 уроков — новый нейтральный научный текст (Lehrer & Gevirtz 2014 по HRV-biofeedback, Shaffer & Ginsberg 2017 по метрикам HRV, NHS/CDC/WHO) (`knowledge/research/breathing-practices-course-references.md:7-11`; `knowledge/deep-research/sources.yaml:24-33`).

- Единственный авторско-школьный артефакт: файл `knowledge/asrp-extrasens-4.1_dyhanie.md` — «Учебный фрагмент курса дыхания Нихаева», вынесенный из «замечаний Владислава к курсу экстрасенсорики ASRP (фиксация 4.1)» (`knowledge/asrp-extrasens-4.1_dyhanie.md:1-5`). Нихаев/Владислав — имена как в тексте, роли не уточнены.

## Структура

- 5 модулей × 2 урока = 10 уроков, все `status: draft` (`README.md:28-32`). Тексты 35-53 строки, написаны полностью (436 строк суммарно).

- M1 Физиология и baseline (CO₂/O₂/ВНС; baseline-журнал), M2 Safety и противопоказания (red flags и stop rules; гипервентиляция и задержки), M3 Медленное дыхание (назально-диафрагмальное; paced breathing), M4 HRV и biofeedback (основы и резонансное дыхание; протокол сессии и качество данных), M5 Интеграция (учёба/спорт/стресс; индивидуальный план и журнал) (`README.md:28-32`; `lesson.yaml`).

- Модульные `content.md` — 16-строчные заглушки-навигаторы (`modules/*/content.md`, wc: 80 строк на 5 файлов).

- Платформенного снимка (platform-snapshot) в репо нет; «есть ли опубликованный экспорт курса» — открытый вопрос (`knowledge/deep-research/open-questions.md:3-4`).

## Статус

- `status: draft`, `remote_id` пуст (`course.yaml:9`, `:3`). Цена/формат не заявлены.

- Память: на платформе 1 урок / 127 студентов (`education.md:53`) — публикация минимальная, локальный курс на порядок полнее.

- Нет медицинского/клинического ревью курса (открытый вопрос, `open-questions.md:6-7`); внешнего ревью в `docs/` нет.

## Связи с экосистемой ASRP

- [[inspira-x]] — ПРЯМОЙ СВЯЗИ В РЕПО НЕТ: ни одного упоминания Inspira-X/биофидбек-устройства ASRP (grep по `inspira|DAAT|hyperbol|patent` — 0 совпадений). Тематически курс (M4 «HRV и biofeedback», медленное дыхание, коррекция паттерна дыхания) соседствует с продуктом и с [[pub-inspira-x-validation]] («Methodology for Correcting Breathing Patterns via Biofeedback», `maps/publication-lineage.md:37`), но курс опирается на сторонние источники (Lehrer–Gevirtz) и говорит о «пульсометре/часах с HRV», а не об Inspira-X (`modules/04-hrv-biofeedback/lessons/01-hrv-basics-and-resonance-breathing/content.md:19`). Связь «course → product» только предполагаемая, не документирована.

- [[inspira-x-patent]] — не упоминается.

- Курс extrasensory — источник дыхательного фрагмента (`knowledge/asrp-extrasens-4.1_dyhanie.md:1`); extrasensory M4 «Питание, вода, воздух» развивает тот же тезис «воздух → вода → пища» (`sources/courses-hub/courses/extrasensory/README.md:58`; файл `modules/04-probuzhdenie-sensitivnosti/lessons/02-pitanie-voda-vozduh`).

- Курс lucid-dreams — в `open-questions.md:9-10` предложен отдельный трек «сон/осознанные сны», не реализован.

- [[arcanum12th-education]] — платформа; [[asrp-media]] — «wellness-материалы» как лексический источник (`knowledge/source-materials/README.md:9`).

- [[denis-banchenko]] — только атрибуция репо.

## Заявления и оговорки

- Из школьного фрагмента (маркетингово-эзотерический слой, НЕ в уроках): дыхание — «первый и самый быстрый канал набора энергии», «набор и качество энергии» (`knowledge/asrp-extrasens-4.1_dyhanie.md:3`, `:17-18`, `:76`) — утверждение автора, не физиология.

- Тот же фрагмент: «человек неделями обходится без еды…» — бытовая оценка без источника (`:10-11`).

- Уроки наоборот: HRV — «шумный сигнал, а не диагноз», разделены проверяемый факт и гипотеза (`knowledge/deep-research/research-brief.md:19`; `modules/04-hrv-biofeedback/lessons/01-*/content.md:15`). Явный запрет: задержки, гипервентиляция, интенсив при беременности, ССЗ, панике (`README.md:58`).

- Внутреннее противоречие: репо-ассоциированный авторский фрагмент (энергия, пранаяма) и научно-осторожные уроки — два разных голоса; в курс фрагмент не включён.

## Расхождения с памятью

- Память: «Breathing Practices — 1 / 127 · somatic» (`maps/clusters/education.md:53`). Репо: 10 уроков, 5 модулей — расхождение метрик «сайт» vs «репо», не ошибка.

- Память связывает продуктовый кластер Inspira-X с курсами лишь опосредованно; репо подтверждает: общего у курса и Inspira-X только тема дыхания/biofeedback.

## Что не прочитано

Полностью прочитаны: README, course.yaml, дыхательный фрагмент 4.1; уроки — начала M2.1, M4.1, M4.2 (grep), остальные только заголовки; `deep-research/research-brief.md` — частично; `sources.yaml`, `school-context.md` частично; `.asrp/commands/*`.
