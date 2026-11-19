---
title: "Course dossier — Основы микроэлектроники и цифровой логики (Electronics and Microelectronics / Электроника и микроэлектроника)"
title_ru: "Досье курса — Основы микроэлектроники и цифровой логики (Electronics and Microelectronics / Электроника и микроэлектроника)"
type: moc
lang: ru
source: "sources/courses-hub/courses/microelectronics/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Основы микроэлектроники и цифровой логики (Electronics and Microelectronics / Электроника и микроэлектроника)

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Вводный практический курс для новичка: от безопасной работы с макетной платой и мультиметром до цифровой логики, NE555, I2C и финального мини-проекта (`README.md:7-9`). Аудитория не указана явно; по содержанию — начинающие без базы, питание только низковольтное (`README.md:58`).
## Автор и происхождение
- Метаданные курса: `sources/courses-hub/courses/microelectronics/course.yaml:3-9` (id `c9af9eab-e4cb-44d8-bb5f-03cfdba94e28`, `remote_id` пуст, `status: draft`, язык `ru`); описание: «Курс по цифровой логике, CMOS, timing, памяти, интерфейсам, измерениям и связи микроэлектроники с embedded systems» (`sources/courses-hub/courses/microelectronics/course.yaml:6`).
- Авторство: в `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:2` стоит `asrp_attribution: Created and architected for ASRP by Denis Bachenko, CEO & Founder of Advanced Scientific Research Projects LLC` (написание «Bachenko» отличается от «Banchenko» в памяти); `generated_at` в `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:3` = 2026-09-14. Это атрибуция bootstrap-схемы `asrp.project_bootstrap.v1`, не байлайн уроков. Единственный git-коммит в клоне — «chore: advance submodule pointers» (Triage Agent, 2026-10-15), история автора не видна (shallow).
- Источники: `knowledge/source-materials/README.md:9-15` перечисляет 7 «школьных» документов Arcanum12th (SCHOOL-001 «Electronics and Microelectronics» как главный, bits/bytes, RS latch, communication protocols, I2C bus, QNX/SEAPI profiling, TRON) и 2 медиа-документа ASRP.media (Dubna/Area S4, «You have - match!»), подключаемых как submodules `knowledge/arcanum12th-documents`, `knowledge/asrp.media-documents` (README.md:43-44) — в клоне они не присутствуют.
- Репозиторий — рабочий репо курса для платформы Arcanum12th (`sources/courses-hub/courses/microelectronics/README.md:5`; в части репо — «на базе CourseKit»), платформа публикации — Arcanum12th (`sources/courses-hub/courses/microelectronics/README.md:60-73`, команды `arcanum12th plan publish` / `publish apply`).
## Структура
- Модулей: 5, уроков: 10 (по 2 на модуль), все в `sources/courses-hub/courses/microelectronics/modules/NN-*/lessons/NN-*/content.md`; `modules/README.md` — навигатор.
  - M1 Введение и инструменты (2 урока)
  - M2 Компоненты и сигналы (2)
  - M3 Цифровая логика (2)
  - M4 Таймеры и интерфейсы (2)
  - M5 Отладка и проект (2)
- Уроки (written, а не пустые заглушки):
  - 01 Что такое микроэлектроника
  - 02 Макетная плата и измерения
  - 03 Резисторы, конденсаторы, диоды
  - 04 Транзисторы и ключи
  - 05 Биты, байты и уровни сигнала
  - 06 RS-триггер и память
  - 07 NE555 и генераторы
  - 08 I2C и протоколы связи
  - 09 Логический анализатор
  - 10 Финальный проект
- Объём: каждый `content.md` урока 721-894 слов, всего 8123 слов на 10 уроков; модульные `content.md` — по 19-62 слова (это только оглавление/навигация). Урок состоит из шаблонных секций (Что это и зачем / Разбор / Практика / Безопасность), в заголовке — `Status: draft`.
- Не написано/нет: нет `homework/`, `labs/`, `exams/`, `projects/` каталогов; нет `contents/{ru,en}.md` (EN-версий); практика описана текстом внутри урока, без отдельных заданий и проверок.
- Скелет репозитория идентичен у пяти малых курсов (microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, communication-protocols): по 92 файла в sparse-клоне (около 52 рабочих без .git), 5 модулей x 2 урока, одинаковые knowledge/{deep-research,research,safety,source-materials}/ и .asrp/commands/*. Различаются только темы и тексты уроков.
## Статус
- Не опубликован на платформе: `remote_id:` пуст (`sources/courses-hub/courses/microelectronics/course.yaml:3`), `status: draft` (`sources/courses-hub/courses/microelectronics/course.yaml:9`), уроки и модули тоже `draft` (`lesson.yaml`, `module.yaml`).
- Цена/формат в репозитории не указаны. В education.md курс числится как «нулевая витрина»/каталожная карточка; студентов в репо нет.
- Полнота: 10 уроков по ~700 слов написаны целиком как учебный текст (draft-черновик), но курс компактный (около 7 тыс. слов) и без практических заданий.
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — курс предназначен для платформы Arcanum12th (публикация через `arcanum12th-cli`) — `sources/courses-hub/courses/microelectronics/README.md:60-73`.
- [[denis-banchenko]] — приписан как «Created and architected for ASRP» в bootstrap-метаданных — `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:2`.
- [[asrp-tech]] — оргконтур ASRP (ASRP LLC) как владелец/издатель; `default_orchestrators` включают EMBEDDED_SYSTEMS_ORCHESTRATOR — `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:25-29`.
- [[telegram-electronics-md]] — тематическая близость (электроника), но связь в репозитории не указана — только общая тема, не evidence.
- [[jinr-dubna]] — в карте материалов упомянут медиа-документ «Dubna, Area S4, EG&G and reverse engineering» как контекст M5 — `sources/courses-hub/courses/microelectronics/knowledge/source-materials/README.md:21`.
- [[uap-reverse-engineering]] — тот же media-материал (reverse engineering) — `sources/courses-hub/courses/microelectronics/knowledge/source-materials/README.md:21`; связь косвенная, документ внешний.
- [[asrp-media]] — media-слой (submodule asrp.media-documents) как «медийный контекст», optional — `sources/courses-hub/courses/microelectronics/knowledge/source-materials/README.md:17-22`.
- Другие курсы: embedded-systems (course.yaml:6 описывает «связь микроэлектроники с embedded systems»); communication-protocols (урок I2C пересекается с модулем 02 того курса).
- Связи с аппаратными проектами ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы): не найдено; курс — общеинженерный, не про продукты ASRP.
## Заявления и оговорки
- Заявлений о научных результатах нет; курс чисто учебный. Единственное «claim»-описание — `course.yaml:6`: «цифровая логика, CMOS, timing, памяти, интерфейсам, измерениям».
- Расхождение внутри репо: `course.yaml:6` обещает CMOS, timing, память; фактические уроки CMOS и timing не выделяют (M1-M5 — breadboard, RC/диоды, транзисторы-ключи, NE555, I2C, logic analyzer). CMOS в заголовках отсутствует.
- Курс заявлен «Основы микроэлектроники», а по сути — базовая электроника + цифровая логика на макетке.
## Расхождения с памятью
- education.md:56 — «Fundamentals of Microelectronics & Digital Logic — 1 / 0» (1 урок, 0 студентов, по сайту) vs репо: 10 уроков в 5 модулях (`modules/`); память считает метрики сайта, а не репо. Значит: «1 урок» — карточка платформы, не объём репо.
- education.md:57 помещает Microelectronics отдельно от «нулевой витрины», тогда как по статусу (draft, remote_id пуст) он такой же неопубликованный, как остальные пять.
- Память не фиксирует: курс написан (около 8 тыс. слов), есть `knowledge/safety/electronics-lab-safety.md`.
## Что не прочитано
- Тексты уроков прочитаны выборочно (структура, wc); knowledge/deep-research/sources.yaml и research/references не читались целиком.
- Submodules knowledge/arcanum12th-documents, asrp.media-documents, clis/arcanum12th-cli отсутствуют в клоне — содержание ссылок не проверено.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Electronics and Microelectronics](../../sources/knowledge/arcanum12th-documents/documents/electronics-and-microelectronics/) — school, фрагмент курса
- [TRON - Япония, 1980‑е: рождение ОС, опередившей своё время](../../sources/knowledge/arcanum12th-documents/documents/tron-yaponiya-1980-e-rozhdenie-os-operedivshey-svoe-vremya/) — school, упоминает
- [Understanding the I²C Bus: Principles, Wiring, and Communication Basics](../../sources/knowledge/arcanum12th-documents/documents/understanding-the-i-c-bus-principles-wiring-and-communication-basics/) — school, упоминает
<!-- materials:end -->
