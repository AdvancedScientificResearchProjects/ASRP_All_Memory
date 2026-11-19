---
title: "Course dossier — Протоколы связи и телеметрия (Communication Protocols & Telemetry)"
title_ru: "Досье курса — Протоколы связи и телеметрия (Communication Protocols & Telemetry)"
type: moc
lang: ru
source: "sources/courses-hub/courses/communication-protocols/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Протоколы связи и телеметрия (Communication Protocols & Telemetry)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Курс о проектировании надёжного обмена данными: от UART/CAN/I2C/SPI и полевых шин до MQTT/CoAP/DDS, схем телеметрии и наблюдаемости (`course.yaml:6`). Аудитория — разработчики embedded/IoT/robotics-систем.
## Автор и происхождение
- Метаданные курса: `sources/courses-hub/courses/communication-protocols/course.yaml:3-9` (id `c16f6ce7-17d8-4c93-a5df-3ea2f2d0d6b6`, `remote_id` пуст, `status: draft`, язык `ru`); описание: «Курс о проектировании надежного обмена данными: от UART/CAN/I2C/SPI и полевых шин до MQTT/CoAP/DDS, схем телеметрии и наблюдаемости» (`sources/courses-hub/courses/communication-protocols/course.yaml:6`).
- Авторство: в `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:2` стоит `asrp_attribution: Created and architected for ASRP by Denis Bachenko, CEO & Founder of Advanced Scientific Research Projects LLC` (написание «Bachenko» отличается от «Banchenko» в памяти); `generated_at` в `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:3` = 2026-09-14. Это атрибуция bootstrap-схемы `asrp.project_bootstrap.v1`, не байлайн уроков. Единственный git-коммит в клоне — «chore: advance submodule pointers» (Triage Agent, 2026-10-15), история автора не видна (shallow).
- Фон: `.asrp/best-practices.md:15` — правило использовать `arcanum12th-cli` только для platform state и publishing; `knowledge/deep-research/README.md:29` — «schema drift and cardinality» (метрики данных, не [[asrp-drift]]).
- Репозиторий — рабочий репо курса для платформы Arcanum12th (`sources/courses-hub/courses/communication-protocols/README.md:5`; в части репо — «на базе CourseKit»), платформа публикации — Arcanum12th (`sources/courses-hub/courses/communication-protocols/README.md:60-73`, команды `arcanum12th plan publish` / `publish apply`).
## Структура
- Модулей: 5, уроков: 10 (по 2 на модуль), все в `sources/courses-hub/courses/communication-protocols/modules/NN-*/lessons/NN-*/content.md`; `modules/README.md` — навигатор.
  - M1 Как мыслить протоколами (2)
  - M2 Платы и полевые шины (2)
  - M3 IoT messaging protocols (2)
  - M4 Robotics/industrial data exchange (2)
  - M5 Телеметрия и observability (2)
- Уроки (written, а не пустые заглушки):
  - 01 Слои, frames, timing, errors и state machines
  - 02 Requirements: latency, bandwidth, reliability, power
  - 03 UART, I2C, SPI: wiring, timing и debug
  - 04 CAN/CAN FD/RS-485: arbitration, termination и faults
  - 05 MQTT topics, QoS, retained messages и sessions
  - 06 CoAP, CBOR и constrained device patterns
  - 07 DDS/RTPS, ROS 2 graph и discovery
  - 08 OPC UA information model и gateways
  - 09 Schema, timestamps, units и data quality
  - 10 Metrics, traces, logs и secure ingestion
- Объём: каждый `content.md` урока 702-779 слов, всего 7389 слов на 10 уроков; модульные `content.md` — по 19-62 слова (это только оглавление/навигация). Урок состоит из шаблонных секций (Что это и зачем / Разбор / Практика / Безопасность), в заголовке — `Status: draft`.
- Не написано/нет: нет `homework/`, `labs/`, `exams/`, `projects/` каталогов; нет `contents/{ru,en}.md` (EN-версий); практика описана текстом внутри урока, без отдельных заданий и проверок.
- Скелет репозитория идентичен у пяти малых курсов (microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, communication-protocols): по 92 файла в sparse-клоне (около 52 рабочих без .git), 5 модулей x 2 урока, одинаковые knowledge/{deep-research,research,safety,source-materials}/ и .asrp/commands/*. Различаются только темы и тексты уроков.
## Статус
- Не опубликован на платформе: `remote_id:` пуст (`sources/courses-hub/courses/communication-protocols/course.yaml:3`), `status: draft` (`sources/courses-hub/courses/communication-protocols/course.yaml:9`), уроки и модули тоже `draft` (`lesson.yaml`, `module.yaml`).
- Цена/формат в репозитории не указаны. В education.md курс числится как «нулевая витрина»/каталожная карточка; студентов в репо нет.
- Полнота: 10 уроков по ~700 слов написаны целиком как учебный текст (draft-черновик), но курс компактный (около 7 тыс. слов) и без практических заданий.
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — курс предназначен для платформы Arcanum12th (публикация через `arcanum12th-cli`) — `sources/courses-hub/courses/communication-protocols/README.md:60-73`.
- [[denis-banchenko]] — приписан как «Created and architected for ASRP» в bootstrap-метаданных — `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:2`.
- [[asrp-tech]] — оргконтур ASRP (ASRP LLC) как владелец/издатель; `default_orchestrators` включают EMBEDDED_SYSTEMS_ORCHESTRATOR — `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:25-29`.
- [[telegram-electronics-md]] — тематическая близость (электроника/интерфейсы); связь в репо не указана.
- Смежные курсы: microelectronics (урок I2C), robotics (ROS 2/DDS), embedded-systems (модуль 10 «Шины и распределённые системы»).
- Связи с аппаратными проектами ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы): не найдено; курс — общеинженерный, не про продукты ASRP.
## Заявления и оговорки
- Методические оговорки: телеметрия оценивается через качество данных (schema, timestamps, units) — урок 09; безопасный ingest — урок 10. Научных заявлений нет.
- Единственное кросс-ссылочное «claim»: в `research` ссылки на стандарты (CAN, MQTT, OPC UA, DDS) — внешние, не проверялись.
## Расхождения с памятью
- education.md:57-58 — «Communication Protocols/Telemetry» в нулевой витрине 0/0; репо: 10 написанных уроков, draft.
- Память не знает, что тема протоколов уже частично покрыта в microelectronics (I2C) и embedded-systems (модуль 10).
## Что не прочитано
- Не читались: тексты уроков, knowledge/research, deep-research sources.
- Submodules/CLI отсутствуют.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Communication Protocols: The Language of Electronic Devices](../../sources/knowledge/arcanum12th-documents/documents/communication-protocols-the-language-of-electronic-devices/) — school, фрагмент курса
<!-- materials:end -->
