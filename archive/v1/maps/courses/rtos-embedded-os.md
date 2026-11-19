---
title: "Course dossier — RTOS и встраиваемые операционные системы"
title_ru: "Досье курса — RTOS и встраиваемые операционные системы"
type: moc
lang: ru
source: "sources/courses-hub/courses/rtos-embedded-os/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# RTOS и встраиваемые операционные системы

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Курс по архитектуре RTOS, планированию задач, синхронизации, памяти, драйверам и проверке real-time поведения на embedded-платформах (`course.yaml:6`). Аудитория — разработчики с базой C/микроконтроллеров; явно не указана.
## Автор и происхождение
- Метаданные курса: `sources/courses-hub/courses/rtos-embedded-os/course.yaml:3-9` (id `c827c08d-429a-40ff-8443-0dafaa19c935`, `remote_id` пуст, `status: draft`, язык `ru`); описание: «Курс по архитектуре RTOS, планированию задач, синхронизации, памяти, драйверам и проверке real-time поведения на embedded-платформах» (`sources/courses-hub/courses/rtos-embedded-os/course.yaml:6`).
- Авторство: в `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:2` стоит `asrp_attribution: Created and architected for ASRP by Denis Bachenko, CEO & Founder of Advanced Scientific Research Projects LLC` (написание «Bachenko» отличается от «Banchenko» в памяти); `generated_at` в `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:3` = 2026-09-14. Это атрибуция bootstrap-схемы `asrp.project_bootstrap.v1`, не байлайн уроков. Единственный git-коммит в клоне — «chore: advance submodule pointers» (Triage Agent, 2026-10-15), история автора не видна (shallow).
- Фон: `knowledge/deep-research/school-context.md:4` ссылается на локальный путь `/Users/mykhailokapustin/Projects/asrp/courses/rtos-embedded-os-course` — т.е. репо правили и локально на машине владельца памяти (PII-путь, не цитировать дальше). `.asrp/context.md:9-17` называет репо «production repository» курса.
- Репозиторий — рабочий репо курса для платформы Arcanum12th (`sources/courses-hub/courses/rtos-embedded-os/README.md:5`; в части репо — «на базе CourseKit»), платформа публикации — Arcanum12th (`sources/courses-hub/courses/rtos-embedded-os/README.md:60-73`, команды `arcanum12th plan publish` / `publish apply`).
## Структура
- Модулей: 5, уроков: 10 (по 2 на модуль), все в `sources/courses-hub/courses/rtos-embedded-os/modules/NN-*/lessons/NN-*/content.md`; `modules/README.md` — навигатор.
  - M1 Модель real-time системы (2)
  - M2 Планировщик и задачи (2)
  - M3 Синхронизация и priority inversion (2)
  - M4 Память, ISR и драйверы (2)
  - M5 RTOS-экосистемы и проверка (2)
- Уроки (written, а не пустые заглушки):
  - 01 Hard/soft real-time, latency и jitter
  - 02 Задачи, deadline, period и измеримые требования
  - 03 Preemptive scheduling, priorities и context switch
  - 04 Timers, tickless mode и измерение latency
  - 05 Mutex, semaphore, queue и event flags
  - 06 Priority inheritance, deadlock и design review
  - 07 Static allocation, stacks и heap policy
  - 08 Interrupts, deferred work и driver boundaries
  - 09 FreeRTOS, Zephyr, CMSIS-RTOS2: выбор и tradeoffs
  - 10 Trace, tests и evidence для real-time claims
- Объём: каждый `content.md` урока 636-776 слов, всего 7220 слов на 10 уроков; модульные `content.md` — по 19-62 слова (это только оглавление/навигация). Урок состоит из шаблонных секций (Что это и зачем / Разбор / Практика / Безопасность), в заголовке — `Status: draft`.
- Не написано/нет: нет `homework/`, `labs/`, `exams/`, `projects/` каталогов; нет `contents/{ru,en}.md` (EN-версий); практика описана текстом внутри урока, без отдельных заданий и проверок.
- Скелет репозитория идентичен у пяти малых курсов (microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, communication-protocols): по 92 файла в sparse-клоне (около 52 рабочих без .git), 5 модулей x 2 урока, одинаковые knowledge/{deep-research,research,safety,source-materials}/ и .asrp/commands/*. Различаются только темы и тексты уроков.
## Статус
- Не опубликован на платформе: `remote_id:` пуст (`sources/courses-hub/courses/rtos-embedded-os/course.yaml:3`), `status: draft` (`sources/courses-hub/courses/rtos-embedded-os/course.yaml:9`), уроки и модули тоже `draft` (`lesson.yaml`, `module.yaml`).
- Цена/формат в репозитории не указаны. В education.md курс числится как «нулевая витрина»/каталожная карточка; студентов в репо нет.
- Полнота: 10 уроков по ~700 слов написаны целиком как учебный текст (draft-черновик), но курс компактный (около 7 тыс. слов) и без практических заданий.
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — курс предназначен для платформы Arcanum12th (публикация через `arcanum12th-cli`) — `sources/courses-hub/courses/rtos-embedded-os/README.md:60-73`.
- [[denis-banchenko]] — приписан как «Created and architected for ASRP» в bootstrap-метаданных — `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:2`.
- [[asrp-tech]] — оргконтур ASRP (ASRP LLC) как владелец/издатель; `default_orchestrators` включают EMBEDDED_SYSTEMS_ORCHESTRATOR — `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:25-29`.
- Прямых ссылок на UAP/ASRP-проекты нет (UAP-справочник есть только в embedded-systems, не здесь).
- Курс пересекается по теме с embedded-systems (модули 06-09: QNX, TRON, FreeRTOS/Zephyr, certified RTOS) — тот же автор-контур, но RTOS-курс компактнее (10 vs 52 уроков) и без QNX/TRON/DRAKON.
- Связи с аппаратными проектами ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы): не найдено; курс — общеинженерный, не про продукты ASRP.
## Заявления и оговорки
- Методическая оговорка: урок 10 называет «evidence для real-time claims» (trace, тесты) — призыв не верить маркетинговым заявлениям о latency (`modules/05-rtos-products-verification/lessons/02-*/content.md`).
- Никаких собственных результатов/патентов; сравнение FreeRTOS/Zephyr/CMSIS-RTOS2 — обзорное.
## Расхождения с памятью
- education.md:57 — «RTOS/Embedded OS» в нулевой витрине 0/0; репо: 10 написанных уроков, draft.
- Память не отмечает дублирование тем: embedded-systems уже покрывает RTOS в 15 модулях (модули 06-09), а этот курс — отдельная короткая версия.
## Что не прочитано
- Читались course.yaml, структура, wc и .asrp-метаданные; тексты уроков — только по заголовкам и wc.
- Submodules/CLI отсутствуют.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Profiling Autopilot Systems on QNX with Intel SEAPI: QNX – Remarkable Present or Brillian…](../../sources/knowledge/arcanum12th-documents/documents/profiling-autopilot-systems-on-qnx-with-intel-seapi-qnx-remarkable-present-or-brilliant-future/) — school, фрагмент курса
- [TRON - Япония, 1980‑е: рождение ОС, опередившей своё время](../../sources/knowledge/arcanum12th-documents/documents/tron-yaponiya-1980-e-rozhdenie-os-operedivshey-svoe-vremya/) — school, фрагмент курса
<!-- materials:end -->
