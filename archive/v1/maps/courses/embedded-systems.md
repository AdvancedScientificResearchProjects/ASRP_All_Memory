---
title: "Course dossier — Программирование встроенных систем (Embedded Systems Programming)"
title_ru: "Досье курса — Программирование встроенных систем (Embedded Systems Programming)"
type: moc
lang: ru
source: "sources/courses-hub/courses/embedded-systems/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Программирование встроенных систем (Embedded Systems Programming)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Двуязычный (EN/RU) «MIT-level» курс по встраиваемым системам «от новичка до сеньора» (`sources/courses-hub/courses/embedded-systems/README.md:5`; `course.yaml:11` — level MIT_advanced_undergraduate_to_graduate, это самоописание, claim). Формат по силлабусу — 16 недель, 24 лабораторные, 4 problem sets, midterm, устный экзамен и capstone (`sources/courses-hub/courses/embedded-systems/SYLLABUS.md:10`). Предпосылки: C, базовая электроника, Linux CLI (`SYLLABUS.md:16-21`). Самый большой курс в школе: 550 файлов, около 1,8 млн слов.
## Автор и происхождение
- `sources/courses-hub/courses/embedded-systems/.asrp/project.yaml:2`: «Created and architected for ASRP by Denis Bachenko, CEO & Founder of ASRP LLC» (написание «Bachenko» vs «Banchenko» в памяти); `generated_at` = 2026-09-14 (`project.yaml:3`). Это bootstrap-атрибуция, не байлайн; уроки генерировались/переписывались агентным конвейером (команды `.asrp/commands/*`, orchestrator EMBEDDED_SYSTEMS_ORCHESTRATOR — `project.yaml:25-29`).
- Внутренний ревью-журнал: `sources/courses-hub/courses/embedded-systems/docs/reviews/2026-09-06-external-review.md:8` — «подготовлено автоматически (Fable 5.1)», 26 коммитов/190 файлов на момент ревью; `docs/reviews/2026-09-07-verification.md:3` — диапазон 52 коммита, 485 файлов, переписывание всех 52 уроков в «v2» (`:27`). Т.е. автор текста уроков — ИИ-конвейер под управлением владельца; человеческие авторы не названы.
- Исходный материал: исследовательские досье в `knowledge/research/` (15 файлов: buran-*, drakon-*, soviet-russian-rtos, global-rtos-gaps, embedded-in-real-vehicles, uap-dod-refs, humor-craft и др.) и `knowledge/research/INTEGRATION-PLAN.md:1` (план вставки модулей 14-15, датирован 2026-07-07). Первоисточник по Буран — препринт Келдыша (`knowledge/research/keldysh-buran-preprint-2026-1.txt`).
- Клон мелкий: единственный коммит — «advance submodule pointers» (Triage Agent, 2026-10-15); реальная история не видна.
## Структура
- 15 модулей, 52 урока (README badge `sources/courses-hub/courses/embedded-systems/README.md:3`; оглавление `README.md:34-119`); все уроки написаны, каждый `content.md` 9,7-18,8 тыс. слов (всего около 520 тыс. слов в 52 content.md; с дублями `contents/{ru,en}.md`, `homework/` — около 1,8 млн слов в репо).
- Модули (уроков):
  - 01 MCU, память и toolchain (2)
  - 02 C/C++ correctness (2)
  - 03 Периферия и драйверы (2)
  - 04 Сборка/тест/отладка (2)
  - 05 Надёжность и питание (2)
  - 06 QNX deep case (2)
  - 07 TRON/T-Kernel (2)
  - 08 Open RTOS platforms (8: FreeRTOS, Zephyr/NuttX/RTEMS, AUTOSAR/OSEK, POSIX PSE51-54, ThreadX, uC/OS-III, RIOT/Contiki-NG, Rust Embassy/Tock)
  - 09 Commercial/certified RTOS (5: VxWorks/INTEGRITY/PikeOS/seL4, certification, ARINC 653, mixed-criticality, SafeRTOS/embOS-Safe)
  - 10 Drivers, buses, distributed (2)
  - 11 Safety, security, verification (2)
  - 12 Capstone (2)
  - 13 Assembly и микроархитектура (2)
  - 14 ДРАКОН (10)
  - 15 «Энергия-Буран» БЦВК (7)
- Не скелет: в отличие от пяти малых курсов (5 модулей x 2 урока, ~700 слов), здесь уроки в 15-25 раз длиннее, у модулей 08/09/14/15 по 5-10 уроков. Скелет `.asrp/`, `knowledge/*` тот же.
- Каждый урок: `content.md` (билингв), `contents/{ru,en}.md`, `lesson.yaml`, `homework/` (`docs/reviews/2026-09-07-verification.md:31`). Методическая лесенка «Hook → Intuition → How it works → Micro-practice → Deeper → Test» (`2026-09-06-external-review.md:12`).
- Пустая «оболочка»: `labs/README.md` (таблица 28 лаб, нет самих заданий), `exams/README.md` (229 слов), `projects/README.md`, `readings/README.md`, `lectures/README.md` (устаревшее «26 уроков в 13 модулях»), `sources/README.md` — только планы/политики. Ни одного .c/CMakeLists/.ld вне блоков кода (`2026-09-06-external-review.md:15-16`).
## Статус
- `course.yaml:3` `remote_id` пуст, `course.yaml:9` `status: draft`; публикация на Arcanum12th была целью последних 52 коммитов (`2026-09-07-verification.md:38`), но признака публикации в репо нет. Цена/формат не указаны; на сайте карточка «0/0» по education.md.
- Контент завершён по лекциям, не завершён по практике: 28 лаб описаны таблицей, нет самих стендов; календарь покрывает 15 лаб и модули 1-12 (`COURSE_CALENDAR.md:7-20`), модули 13-15 вне календаря (`external-review.md:18`).
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — платформа курса; `course.yaml`, `README.md:119` («Проект ASRP / Arcanum12th... arcanum12th.education»).
- [[denis-banchenko]] — архитектор по bootstrap — `sources/courses-hub/courses/embedded-systems/.asrp/project.yaml:2`.
- [[asrp-tech]] / [[asrp-media]] / [[asrp-science]] — в `knowledge/research/asrp-ecosystem.md:94-96`: на asrp.media/asrp.science нет статей по embedded (проверено), курсу «своих» ссылок на ASRP-статьи нет — только карта доменов.
- [[uap-reverse-engineering]] — тематическая связь слабая: `knowledge/research/uap-dod-refs.md` (157 строк) — банк публичных документов DoD по UAP «для юмора и фрейминга» (`INTEGRATION-PLAN.md:1,128`); уроки используют «UAP-сценарии» (`modules/08-.../07-riot-contiki-ng-low-power-set/content.md:365,656`). Курс подчёркивает, что официальные документы НЕ утверждают внеземное происхождение.
- [[jinr-dubna]] — упомянут не напрямую: в microelectronics media-документ Dubna/Area S4; в embedded-systems — нет (grep по Dubna в modules — не проверялся отдельно).
- Аппаратные проекты ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы, DAAT, hyperbolic): прямых упоминаний нет (grep по Inspira|DAAT|hyperbolic|QTDSA|patent|Kapust|Banchenko по репо: только `.asrp/project.yaml` и asrp-ecosystem.md). «Emitter» в уроке RIOT/Contiki — радио-излучатель в шуточном сценарии (`content.md:365`), не продукт ASRP. «Нейро»: «No neurons» — шутка в уроке Буран (`modules/15-.../07-posadka-1988-cvk-i-mif-o-pilote/content.md:298`).
- Другие курсы: microelectronics (база), rtos-embedded-os (сокращённая версия RTOS-части), communication-protocols (модуль 10), security-ssh-debugging (модуль 11), robotics (смежно); `course.yaml:6` связывает со всем набором.
## Заявления и оговорки
- Claims: «MIT-level» (`course.yaml:11`), «от новичка до сеньора» (`README.md:5`) — самоописание, не аккредитация.
- Заявленные результаты обучения не покрыты: «evaluate Chinese RTOS ecosystems» и «Tesla public evidence» (`SYLLABUS.md:43`) — по ревью 0 уроков (`external-review.md:30,120`); embedded Linux PREEMPT_RT заявлен, но уроков нет (`external-review.md:18`); нет теории планирования (RMS/EDF).
- Внутренние несостыковки: SYLLABUS 24 лабы vs календарь 15 vs labs/README 28 (`external-review.md:28-30`); lectures/README «26 уроков/13 модулей» vs 52/15.
- 17 из 52 уроков (33 %) — ДРАКОН и Буран — смещение фокуса (`external-review.md:18`). Исторические утверждения о «Буране» (посадка 1988, «миф о пилоте») опираются на препринт Келдыша, но это нишевый контент, не про ASRP.
- Честные блоки «Contested / Спорно» против overclaiming — по ревью сильная сторона (`external-review.md:18`).
## Расхождения с памятью
- education.md:57 — «Embedded Systems» в «нулевой витрине 0/0» без объёма vs репо: 52 урока, 15 модулей, около 1,8 млн слов, крупнейший курс школы; память недооценивает.
- education.md:3-4 и каталог: «15 course-репо; глубокие силлабусы не вычекнуты» — теперь силлабус есть (`SYLLABUS.md`).
- Память не отмечает: автор текста — ИИ-конвейер (`reviews/*:8`), модули ДРАКОН/Буран/UAP-юмор, а также UAP-справочник внутри инженерного курса — связь с [[uap-reverse-engineering]] только фреймингом, не научной.
## Что не прочитано
- Читались: README, SYLLABUS (начало), COURSE_CALENDAR, labs/README (начало), course.yaml, .asrp/project.yaml, docs/reviews (фрагменты), knowledge/research/asrp-ecosystem.md, INTEGRATION-PLAN (начало), uap-dod-refs (начало).
- Не читались: тексты всех 52 уроков (только wc и 2-3 grep-попадания), contents/{ru,en}.md, homework/, knowledge/deep-research, rtos-comparative-matrix, остальные 13 research-файлов, SUMMARY, CONTRIBUTING/SECURITY/SUPPORT, templates/.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Bits and Bytes Demystified: Understanding How Digital Information Forms](../../sources/knowledge/arcanum12th-documents/documents/bits-and-bytes-demystified-understanding-how-digital-information-forms/) — school, фрагмент курса
<!-- materials:end -->
