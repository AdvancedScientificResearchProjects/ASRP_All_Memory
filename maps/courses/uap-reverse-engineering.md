---
title: "Course dossier — UAP Reverse Engineering: Engineering Course on Observation, Forensics, Propulsion Hypotheses and Technical Reconstruction / Реверс-инжиниринг UAP: инженерный курс по наблюдению, форензике, движительным гипотезам и технической реконструкции"
title_ru: "Досье курса — UAP Reverse Engineering: Engineering Course on Observation, Forensics, Propulsion Hypotheses and Technical Reconstruction / Реверс-инжиниринг UAP: инженерный курс по наблюдению, форензике, движительным гипотезам и технической реконструкции"
type: moc
lang: ru
source: "sources/courses-hub/courses/uap-reverse-engineering/README.md"
cluster: education
related: ["[[uap-course-agent-team]]", "[[uap-reverse-engineering]]"]
status: draft
updated: 2026-11-19
---
# UAP Reverse Engineering: Engineering Course on Observation, Forensics, Propulsion Hypotheses and Technical Reconstruction / Реверс-инжиниринг UAP: инженерный курс по наблюдению, форензике, движительным гипотезам и технической реконструкции

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).

## Суть и аудитория
Двуязычный (EN/RU) инженерный курс: UAP трактуются как неидентифицированные наблюдения и инженерная исследовательская задача — дисциплина доказательств, сенсорная форензика, аэрокосмические ограничения, патенты, лабораторные нулевые тесты, воспроизводимое досье (sources/courses-hub/courses/uap-reverse-engineering/README.md:8-14). Позиционируется как вершина «лестницы пререквизитов»: допуск только после других курсов ASRP (sources/courses-hub/courses/uap-reverse-engineering/AGENTS.md:14). Курс прямо не утверждает внеземное происхождение (README.md:147).

## Автор и происхождение
- Создан «лично основателем и CEO Денисом Банченко для ASRP», © 2025–2026 ASRP (sources/courses-hub/courses/uap-reverse-engineering/AGENTS.md:3; agents/README.md:3). Репо — CourseKit, бутстрап .asrp/project.yaml:2 (генерация, имя в атрибуции написано «Bachenko»).
- Построен командой opencode-агентов (см. ниже) по проверенному контуру качества от prp-happiness-formula-course (14 агентов) и Oncology-команды (16 агентов) (agents/README.md:13-15). Стандарт уроков — .asrp/enhanced-standard.md (1205 строк по AGENTS.md:26).
- Дата первого этапа команды: 2026-08-04 («Initial 14-agent team», agents/improvement-log.md:14); расширение консилиума 2026-08-05 (agents/README.md:104; agents/registry.yaml:12-13). Контекст репо «обновлён 2026-07-01» (.asrp/context.md:3).
- Связь с исследованием UAP_Reverse_Engineering_Study: в самом репо курса явной ссылки на study (research-hub/studies/...) НЕ найдено (grep по UAP-FRAG/studies/research-hub: 0 попаданий). Косвенно: SYLLABUS "ASRP UAP study — local research base, protocols and archives" (README-уровень таблицы в knowledge/research/uap-reverse-engineering-references.md:17); knowledge/research/archive-taxonomy-synthesis.md:7 — «учебная переработка трёх аналитических документов исследовательского архива ASRP» (кросс-архивный синтез Лазар/Чернобров/Дубна, трёхкатегорная таксономия, сравнение ECP-«конвейеров»). Это курс-потомок материала исследования; со стороны памяти пара заявлена как sources/research-hub/studies/uap-reverse-engineering/README.md:390 (в моём клоне файла нет, цитирую по maps/entities/uap-reverse-engineering.md).

## Структура
- 6 модулей, 14 уроков (по 4+2+2+2+2+2): SUMMARY.md:6-40; 14 lesson.yaml; контент уроков 124-228 строк (всего 2362 строки в 14 content.md).
  1) Evidence Safety Frame (4 урока: что такое UAP; шкала доказательности; статистика незнания; безопасность/право/экспортный контроль);
  2) Observation Sensor Forensics (2); 3) Flight Dynamics Constraints (2); 4) Reverse Engineering Method (2); 5) Materials Signatures (2); 6) Research Program Capstone (2).
- Лекции: 8 (lectures/README.md:32 и далее; Тесла/Браун, инерционные движители, EMDrive, Pais, сверхпроводники, Element 115); лабораторные: 16 + матрица статья/патент (labs/README.md); экзамены-шлюзы: exams/EXAM_GATES.md.
- SYLLABUS: 14 недель, 2 лекции + 1 лаба в неделю (SYLLABUS.md:12); календарь COURSE_CALENDAR.md:24-37 (недели 11-12 — ECP/перципиенты).
- Запланировано, но не существует: «OCW Expansion Map» из 8 модулей, в т.ч. «07 ECP and Extended Cognition», «08 Reverse-Engineering Studio» (modules/README.md:27-38) — реально 6 модулей, модуль 07 — фантом (подтверждено docs/COURSE_READINESS.md:238-241 в courses-hub).
- Папки assignments/, projects/, readings/, knowledge/ — в основном README-заглушки (assignments/README.md, projects/README.md, readings/README.md).

## Статус
- course.yaml: status: draft, id: pending-platform-course-id, remote_id пуст (sources/courses-hub/courses/uap-reverse-engineering/course.yaml:2-9); README.md:20 тоже «pending-platform-course-id» — на платформе Arcanum12th курс не опубликован; цены/формата продажи в репо нет.
- Все 6 module.yaml и 14 уроков — draft. Готовность по замеру хаба: «черновик», 64.5 учебная / 21.2 выгрузка (courses-hub docs/COURSE_READINESS.md:29); 0 домашних заданий, вместо них 16 лаб (там же :246-249).
- В copyright-аудите хаба: единственный курс с блокером публикации — PDF стороннего доклада (HAL5, 2018) 2.4 МБ без лицензии (courses-hub docs/reviews/2026-09-07-copyright-audit.md:26,74); репо PRIVATE.
- Название курса расходится в трёх местах: course.yaml:5, SYLLABUS.md:4-6 («History, Evidence, Materials, Propulsion and Extended Cognitive Perception»), .asrp/context.md:9 («исследование, сенсорная форензика и реконструкция аэрокосмических систем»).

## Команда агентов (uap-course-agent-team): сколько агентов
Репо даёт ТРИ числа в разных местах, и они не сводятся к одному без пояснения:
- **52** — текущая заявленная численность: agents/README.md:5 («52-agent consilium»), agents/registry.yaml:13 (total_agents: 52, last_audit 2026-08-05). Арифметика: разделы A-G в agents/README.md:43-100 = 7+5+4+2+3+4+6 = 31 агент, плюс «Consilium batch — 21 new agents» (README.md:104; registry.yaml:308) = 52. Т.е. 52 согласуется само с собой.
- **24** — устаревший заголовок «The roster / Состав (24 agents)» (agents/README.md:41): перед ним перечислено 31, так что 24 — остаток более ранней версии; также «24 families» — число семейств источников краулера (README.md:32), не агентов. Страница памяти смешала эти значения.
- **14** — исходная команда на старте: «Initial 14-agent team» (agents/improvement-log.md:14, 2026-08-04); «14 agents» также у образца prp-happiness-formula-course (agents/README.md:14).
- Дополнительно: в agents/registry.yaml фактически перечислено 34 записи (`- id:`; тиры A6/B4/C22/D1/E1, 31 active/1 archived — по моему подсчёту), 21 агент консилиума дан лишь списком имён (registry.yaml:310-315). «Живые» файлы лежат в .opencode/agent/ (README.md:6) — в sparse-клоне их нет, поэтому реальное число файлов НЕ проверено.
- Вывод: по репо корректно «52 по реестру/каталогу (31 + 21), стартовая версия 14; 24 — устаревший заголовок». Memory-страница entity уже содержит все три числа (frontmatter 52; «14-agent»; «Состав (24)»).
- Происхождение/модели: роли на glm-5.2 и glm-5-turbo (agents/README.md:46-52), оркестратор uap-orchestrator, критик ≥8/10 для выпуска (README.md:33,52).

## Связи с экосистемой ASRP
- [[uap-reverse-engineering]] — курс-потомок/пара исследования: переработка архивных аналитических документов в учебный материал — sources/courses-hub/courses/uap-reverse-engineering/knowledge/research/archive-taxonomy-synthesis.md:7
- [[uap-course-agent-team]] — команда, строящая курс (52 по реестру) — sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:5; agents/registry.yaml:13
- [[denis-banchenko]] — автор/создатель, директор — AGENTS.md:3
- [[arcanum12th-education]] — платформа курса (platform: Arcanum12th, не опубликован) — README.md:19-21
- [[bob-lazar]], [[jinr-dubna]] — Element 115/Лазар/Дубна в лекции 08 и неделе 6 — lectures/README.md:32; COURSE_CALENDAR.md:29
- [[vadim-chernobrov]] — LAB-10 «Frolov/Chernobrov time-rate audit», «ASRP Chernobrov archive» — labs/README.md:79
- [[asrp-too-pnir-kazakhstan]], [[asrp-llc-florida]] — юрлица в AGENTS.md (БИН/Sunbiz; префикс DOI 10.66082) — AGENTS.md:24
- [[asrp-too-pnir-kazakhstan]] — агент russia-eurasia-research-analyst покрывает «собственный KZ/PCT портфель ASRP» — agents/README.md:90
- ECP/DAAT/Inspira-X — экспериментальная ветка с собственной командой слепоты/рандомизации (подкоманда из 5 агентов) — agents/registry.yaml:281-283 (см. [[daat-crystal]], [[inspira-x]] как контекст)
- Другие курсы: пререквизиты embedded/RTOS (prerequisite-bridge-architect, agents/README.md:60); эталон качества — embedded-systems (52 урока; .asrp/enhanced-standard.md:998).

## Заявления и оговорки
- Заявлено (marketing/claim): «rigorous like MIT OCW, structurally daring like a DARPA programme» (AGENTS.md:19-20).
- ECP-сессия признана в курсе уровнем L0 «авторская модель ASRP», генератор гипотез, не доказательство; дефекты: контаминация, нет слепоты, нет контроля (knowledge/research/archive-taxonomy-synthesis.md:18,26); evidence-policy.md:27-29. Это согласуется со study (слепота нарушена у 2 из 3).
- Курс — честный по тону: патент ≠ работающее устройство, симметричные запретные формулировки (credulous/cynical) в EXAM_GATES.md:9-16.
- Внутренние расхождения: фантомный модуль 07/08 (modules/README.md:37); 3 названия курса; roster 24 vs 31 vs 52; «14 недель» против 6 модулей×~2 урока (14 уроков на 14 недель — совпадение числа, но 2 лекции+лаба в неделю = 42 занятия, написано 14 уроков + 8 лекций + 16 лаб).
- Лабы: по хабу лишь 2 из 16 имеют библиографию с DOI (courses-hub COURSE_READINESS.md:248-249).

## Расхождения с памятью
- maps/entities/uap-course-agent-team.md: «Метаданные» «52 agents» (:17), текст «14-agent» (:22), «Состав (24)» (:28) — список из 24 имён (4+4+4+2+3+4+3) соответствует первой версии каталога, не 31/52. Репо: 52 текущее (agents/README.md:5; registry.yaml:13), 14 начальное (improvement-log.md:14), 24 — стейл-заголовок (README.md:41).
- maps/clusters/education.md:74-77: «14-агентная команда» — устарело относительно реестра (52).
- maps/clusters/education.md:103: «UAP — 15-й репо, карточки на сайте нет» — по репо курс draft, pending-platform-course-id (course.yaml:3) — согласуется.
- Entity uap-course-agent-team указывает как каталог «agents/README.md» и план `docs/uap-course-build/CURRICULUM-MASTER-PLAN.md` — план лежит в workspace root, в репо курса его нет (AGENTS.md:33).
- Entity говорит «Bound by ratified enhanced-standard (1205 lines)» — совпадает (AGENTS.md:26).

## Что не прочитано
Тела лекций (8), 16 лабораторных (читаны только индекс и несколько строк), 14 content.md уроков (только заголовки/размеры), knowledge/engineering/patents (в sparse-клоне отсутствует), .opencode/agent/*.md и tools/ingest (не в клоне), docs/ (atlas/audit), .asrp/enhanced-standard.md (1205 строк), sources/.
