---
title: "Course dossier — Безопасность, SSH и отладка"
title_ru: "Досье курса — Безопасность, SSH и отладка"
type: moc
lang: ru
source: "sources/courses-hub/courses/security-ssh-debugging/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# Безопасность, SSH и отладка

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).
## Суть и аудитория
Практический курс по безопасному удалённому доступу, диагностике и отладке Linux/embedded-систем «без разрушения состояния устройства» (`course.yaml:6`). Аудитория — инженеры/студенты, администрирующие встраиваемые Linux-устройства.
## Автор и происхождение
- Метаданные курса: `sources/courses-hub/courses/security-ssh-debugging/course.yaml:3-9` (id `7fdc5f29-8bb2-4e61-8314-74bdf2df1bcf`, `remote_id` пуст, `status: draft`, язык `ru`); описание: «Практический курс по безопасному удалённому доступу, диагностике и отладке Linux/embedded-систем без разрушения состояния устройства» (`sources/courses-hub/courses/security-ssh-debugging/course.yaml:6`).
- Авторство: в `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:2` стоит `asrp_attribution: Created and architected for ASRP by Denis Bachenko, CEO & Founder of Advanced Scientific Research Projects LLC` (написание «Bachenko» отличается от «Banchenko» в памяти); `generated_at` в `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:3` = 2026-09-14. Это атрибуция bootstrap-схемы `asrp.project_bootstrap.v1`, не байлайн уроков. Единственный git-коммит в клоне — «chore: advance submodule pointers» (Triage Agent, 2026-10-15), история автора не видна (shallow).
- Фон: `knowledge/deep-research/school-context.md:5` ссылается на локальный путь `/Users/mykhailokapustin/Projects/asrp/courses/security-ssh-debugging-course` (локальное зеркало); `research-brief.md:58` отмечает «version drift» OpenSSH/systemd/GDB — это про версии ПО, не про [[asrp-drift]].
- Репозиторий — рабочий репо курса для платформы Arcanum12th (`sources/courses-hub/courses/security-ssh-debugging/README.md:5`; в части репо — «на базе CourseKit»), платформа публикации — Arcanum12th (`sources/courses-hub/courses/security-ssh-debugging/README.md:60-73`, команды `arcanum12th plan publish` / `publish apply`).
## Структура
- Модулей: 5, уроков: 10 (по 2 на модуль), все в `sources/courses-hub/courses/security-ssh-debugging/modules/NN-*/lessons/NN-*/content.md`; `modules/README.md` — навигатор.
  - M1 Модель угроз и учебный стенд (2)
  - M2 SSH как инженерный канал доступа (2)
  - M3 Отладка Linux и embedded-систем (2)
  - M4 Прошивка, секреты и обновления (2)
  - M5 Инциденты и postmortem (2)
- Уроки (written, а не пустые заглушки):
  - 01 Карта курса, роли и лабораторная среда
  - 02 Активы, угрозы и границы разрешённого тестирования
  - 03 Ключи, агенты, known_hosts и базовый hardening
  - 04 Bastion, port forwarding, jump hosts и аудит сессий
  - 05 GDB, gdbserver, core dumps и символы
  - 06 Логи, strace, journalctl и воспроизводимость сбоя
  - 07 Секреты, конфиги и secure storage
  - 08 Подпись, rollback, OTA и firmware resilience
  - 09 Triage, containment и сбор артефактов
  - 10 Инженерный postmortem и checklists для команды
- Объём: каждый `content.md` урока 619-762 слов, всего 6971 слов на 10 уроков; модульные `content.md` — по 19-62 слова (это только оглавление/навигация). Урок состоит из шаблонных секций (Что это и зачем / Разбор / Практика / Безопасность), в заголовке — `Status: draft`.
- Не написано/нет: нет `homework/`, `labs/`, `exams/`, `projects/` каталогов; нет `contents/{ru,en}.md` (EN-версий); практика описана текстом внутри урока, без отдельных заданий и проверок.
- Скелет репозитория идентичен у пяти малых курсов (microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, communication-protocols): по 92 файла в sparse-клоне (около 52 рабочих без .git), 5 модулей x 2 урока, одинаковые knowledge/{deep-research,research,safety,source-materials}/ и .asrp/commands/*. Различаются только темы и тексты уроков.
## Статус
- Не опубликован на платформе: `remote_id:` пуст (`sources/courses-hub/courses/security-ssh-debugging/course.yaml:3`), `status: draft` (`sources/courses-hub/courses/security-ssh-debugging/course.yaml:9`), уроки и модули тоже `draft` (`lesson.yaml`, `module.yaml`).
- Цена/формат в репозитории не указаны. В education.md курс числится как «нулевая витрина»/каталожная карточка; студентов в репо нет.
- Полнота: 10 уроков по ~700 слов написаны целиком как учебный текст (draft-черновик), но курс компактный (около 7 тыс. слов) и без практических заданий.
## Связи с экосистемой ASRP
- [[arcanum12th-education]] — курс предназначен для платформы Arcanum12th (публикация через `arcanum12th-cli`) — `sources/courses-hub/courses/security-ssh-debugging/README.md:60-73`.
- [[denis-banchenko]] — приписан как «Created and architected for ASRP» в bootstrap-метаданных — `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:2`.
- [[asrp-tech]] — оргконтур ASRP (ASRP LLC) как владелец/издатель; `default_orchestrators` включают EMBEDDED_SYSTEMS_ORCHESTRATOR — `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:25-29`.
- [[asrp-tech]] — потенциально релевантна практика безопасности для ИТ-контура ASRP (SSH/OTA/секреты), но курс не ссылается на реальные системы ASRP.
- Связь с [[memory-policy]]-темой секретов/PII: урок 07 «Секреты, конфиги и secure storage» методологически сходен, но прямой ссылки нет.
- Связи с аппаратными проектами ASRP (Inspira-X, эмиттеры, QTDSA, нейроинтерфейсы): не найдено; курс — общеинженерный, не про продукты ASRP.
## Заявления и оговорки
- Этическая рамка: урок 02 задаёт «границы разрешённого тестирования», `knowledge/source-materials/README.md` — IoT/ICS инциденты «как контекст для угроз, не как инструкцию атаки».
- Нет заявлений о результатах; опора на внешние источники (OpenSSH, systemd, GDB docs).
## Расхождения с памятью
- education.md:57 — Security-SSH-Debugging в нулевой витрине 0/0; репо: 10 написанных уроков, draft.
- Курс про безопасность выглядит инженерным, а в памяти отнесён к education-каталогу без тематики.
## Что не прочитано
- Тексты уроков не читались, только заголовки и wc; knowledge/safety и research не открывались.
- Submodules/CLI отсутствуют.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [RS Latch Explained: How the Simplest Memory Element Works](../../sources/knowledge/arcanum12th-documents/documents/rs-latch-explained-how-the-simplest-memory-element-works/) — school, фрагмент курса
<!-- materials:end -->
