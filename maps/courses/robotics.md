---
title: "Course dossier — Робототехника (системное проектирование роботов)"
title_ru: "Досье курса — Робототехника (системное проектирование роботов)"
type: moc
lang: ru
source: "sources/courses-hub/courses/robotics/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Робототехника (системное проектирование роботов)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Курс по системному проектированию роботов: механика, сенсоры, управление, ROS 2, SLAM, планирование, симуляция и safety-case (`course.yaml:6`). Подразумеваемая аудитория — студенты с базой в программировании и электронике; уровень в репо не указан.
## Автор и происхождение
- Метаданные курса: `sources/courses-hub/courses/robotics/course.yaml:3-9` (id `ec80c44e-93cc-482c-963e-48497f9c5418`, `remote_id` пуст, `status: draft`, язык `ru`); описание: «Курс по системному проектированию роботов: механика, сенсоры, управление, ROS 2, SLAM, планирование, симуляция и safety-case» (`sources/courses-hub/courses/robotics/course.yaml:6`).
- Авторство: в `sources/courses-hub/courses/robotics/.asrp/project.yaml:2` стоит `asrp_attribution: Created and architected for ASRP by Denis Bachenko, CEO & Founder of Advanced Scientific Research Projects LLC` (написание «Bachenko» отличается от «Banchenko» в памяти); `generated_at` в `sources/courses-hub/courses/robotics/.asrp/project.yaml:3` = 2026-09-14. Это атрибуция bootstrap-схемы `asrp.project_bootstrap.v1`, не байлайн уроков. Единственный git-коммит в клоне — «chore: advance submodule pointers» (Triage Agent, 2026-10-15), история автора не видна (shallow).
- Источники: уроки ссылаются на внешние REF-001..REF-008 (ROS 2, Gazebo, MoveIt, Nav2, Springer Handbook of Robotics) — `modules/01-robot-system-model/lessons/01-*/content.md` (раздел «Разбор»); карта материалов школы — `knowledge/source-materials/README.md`.
- Репозиторий — рабочий репо курса для платформы Arcanum12th (`sources/courses-hub/courses/robotics/README.md:5`; в части репо — «на базе CourseKit»), платформа публикации — Arcanum12th (`sources/courses-hub/courses/robotics/README.md:60-73`, команды `arcanum12th plan publish` / `publish apply`).
## Структура
- Модулей: 5, уроков: 10 (по 2 на модуль), все в `sources/courses-hub/courses/robotics/modules/NN-*/lessons/NN-*/content.md`; `modules/README.md` — навигатор.
  - M1 Системная модель робота (2)
  - M2 Кинематика и управление (2)
  - M3 Сенсоры и perception (2)
  - M4 ROS 2 и симуляция (2)
  - M5 SLAM, planning и safety (2)
- Уроки (written, а не пустые заглушки):
  - 01 Механика, электроника, compute и software stack
  - 02 Safety envelope, modes и минимальный robot charter
  - 03 Frames, transforms, FK/IK
  - 04 PID, trajectory tracking и actuator limits
  - 05 Encoders, IMU, cameras, LiDAR и calibration
  - 06 Filtering, feature extraction и uncertainty
  - 07 Nodes, topics, services, actions и launch (ROS 2)
  - 08 Gazebo/MoveIt workflow и simulation-to-hardware gap
  - 09 Localization, mapping и navigation stack
  - 10 Planning, failure modes и field test protocol
- Объём: каждый `content.md` урока 640-764 слов, всего 6869 слов на 10 уроков; модульные `content.md` — по 19-62 слова (это только оглавление/навигация). Урок состоит из шаблонных секций (Что это и зачем / Разбор / Практика / Безопасность), в заголовке — `Status: draft`.
- Не написано/нет: нет `homework/`, `labs/`, `exams/`, `projects/` каталогов; нет `contents/{ru,en}.md` (EN-версий); практика описана текстом внутри урока, без отдельных заданий и проверок.
- Скелет репозитория идентичен у пяти малых курсов (microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, communication-protocols): по 92 файла в sparse-клоне (около 52 рабочих без .git), 5 модулей x 2 урока, одинаковые knowledge/{deep-research,research,safety,source-materials}/ и .asrp/commands/*. Различаются только темы и тексты уроков.
## Статус
- Не опубликован на платформе: `remote_id:` пуст (`sources/courses-hub/courses/robotics/course.yaml:3`), `status: draft` (`sources/courses-hub/courses/robotics/course.yaml:9`), уроки и модули тоже `draft` (`lesson.yaml`, `module.yaml`).
- Цена/формат в репозитории не указаны. В education.md курс числится как «нулевая витрина»/каталожная карточка; студентов в репо нет.
- Полнота: 10 уроков по ~700 слов написаны целиком как учебный текст (draft-черновик), но курс компактный (около 7 тыс. слов) и без практических заданий.
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — курс предназначен для платформы Arcanum12th (публикация через `arcanum12th-cli`) — `sources/courses-hub/courses/robotics/README.md:60-73`.
- [[denis-banchenko]] — приписан как «Created and architected for ASRP» в bootstrap-метаданных — `sources/courses-hub/courses/robotics/.asrp/project.yaml:2`.
- [[asrp-tech]] — оргконтур ASRP (ASRP LLC) как владелец/издатель; `default_orchestrators` включают EMBEDDED_SYSTEMS_ORCHESTRATOR — `sources/courses-hub/courses/robotics/.asrp/project.yaml:25-29`.
- [[communication-protocols]] (курс) — модуль ROS 2 и модуль DDS/ROS 2 graph в communication-protocols пересекаются (`communication-protocols/modules/04-robotics-industrial-data`).
- Нейроинтерфейсы/нейроуправление: в уроках не упомянуты; `knowledge/deep-research/research-brief.md:7` говорит о SLAM как «вероятностной оценке состояния под drift, latency» — «drift» здесь про дрейф сенсоров, не про [[asrp-drift]].
- Связи с аппаратными проектами ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы): не найдено; курс — общеинженерный, не про продукты ASRP.
## Заявления и оговорки
- Заявлений о результатах нет; методические оговорки: «симуляционная достоверность не равна физической валидации», E-stop должен быть аппаратным (`modules/01-robot-system-model/lessons/01-*/content.md`, абзацы «Software stack»/«Главная идея»).
- Название `title: Робототехника` (`course.yaml:5`) — RU-only; уроки смешивают RU и EN-термины (Frames, PID, SLAM), EN-версий нет.
## Расхождения с памятью
- education.md:57-58 — Robotics в «нулевой витрине (0/0)»; репо: 10 написанных уроков (около 6,9 тыс. слов), но draft без remote_id — расхождение «пусто vs написано» в сторону памяти, которая не знает объёма.
- Память не отмечает, что скелет курса общий с четырьмя другими «малыми» курсами.
## Что не прочитано
- Не читались: knowledge/deep-research/sources.yaml (~560 строк), research-references, safety, большинство уроков (читан только урок 1).
- Submodules и CLI отсутствуют в клоне.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Understanding the I²C Bus: Principles, Wiring, and Communication Basics](../../sources/knowledge/arcanum12th-documents/documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/) — school, фрагмент курса
<!-- materials:end -->
