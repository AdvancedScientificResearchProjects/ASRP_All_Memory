---
title: "Course dossier — Финслерова геометрия"
title_ru: "Досье курса — Финслерова геометрия"
type: moc
lang: ru
source: "sources/courses-hub/courses/finsler-geometry/README.md"
cluster: education
related: ["[[hyperbolic-field-theory]]"]
status: draft
updated: 2026-11-19
---
# Финслерова геометрия

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).

## Суть и аудитория
Курс по строгой дифференциальной геометрии Финслера: от норм Минковского и метрики Финслера до геодезических, связности Черна, flag curvature, моделей Рандерса/Цермело и современных приложений (sources/courses-hub/courses/finsler-geometry/course.yaml:5-6; README.md:7-9). Аудитория в репо НЕ определена: «математики, физики, инженеры или продвинутые студенты ASRP?» — открытый вопрос (knowledge/deep-research/open-questions.md:5).

## Автор и происхождение
- Репо — заготовка CourseKit для Arcanum12th (README.md:5); .asrp/project.yaml:2 приписывает архитектуру Денису Банченко (CEO ASRP; атрибуция бутстрапа). Авторы лекций не названы.
- Дата инициализации: 2026-06-28 (knowledge/source-materials/platform-course.md:6). Уроки написаны ассистентами по внешним источникам: ссылки REF FIN-* на Chern (1996), Bao-Chern-Shen (2000), Shen (2001), Javaloyes-Sanchez, Randers (1941) (modules/01.../lessons/01-why-finsler-geometry/content.md:5-16; knowledge/research/finsler-geometry-references.md).
- Школьных материалов по Финслеру не найдено: «initial local search did not find a Finsler-specific ... school lesson in the already-cloned ASRP documents» (knowledge/deep-research/school-context.md:25-28). То есть происхождение — внешняя математическая литература, не ASRP-публикации.

## Структура
- 5 модулей по 2 урока = 10 уроков (README.md:28-32; modules/README.md): 1 Основания: нормы Минковского и Finsler metric (36 и 114 строк)
  - модуль 2: Геодезические, spray, вариационная картина (47, 46 строк);
  - модуль 3: Connections, curvature, non-Riemannian tensors (41, 48);
  - модуль 4: Randers/Zermelo и приложения (45, 48);
  - модуль 5: Research workflow и вычисления (43, 106 — финальный проект: вычислительный notebook, lessons/02-final-project-computational-notebook/content.md:1-12).
- Module-level content.md — по 17 строк, авторский текст по теме (по замеру хаба, не шаблон: courses-hub docs/COURSE_READINESS.md:163-164).
- Всего 659 строк content.md. Homework: 0 из 10 уроков (COURSE_READINESS.md:165); platform-snapshot отсутствует (school-context.md:9-10).
- Запланировано: live export через arcanum12th-cli, `knowledge/platform-snapshot/` (platform-course.md:10-15); решения по проверкам/доказательствам/глоссарию — открыты (open-questions.md:19-28).

## Статус
- course.yaml: status: draft, remote_id пуст; но есть платформенный UUID c41fafce-46da-4e29-a2ae-d433290ef362 и платформенный URL arcanum12th.education/ru/courses/... (course.yaml:2-3; README.md:11-14; platform-course.md:3-4) — публичная страница курса использовалась «как identity/context», локального снимка нет (platform-course.md:6-8). Опубликован ли контент — по репо не установить; цены нет.
- Все уроки draft (lesson.yaml:9). Хаб: «заготовка», 71.4 учебная / 55.0 выгрузка, «в работе» (courses-hub docs/COURSE_READINESS.md:25,161).

## Связи с экосистемой ASRP
- [[hyperbolic-field-theory]] — ПРЯМОЙ СВЯЗИ В РЕПО КУРСА НЕТ: grep по Pavlov/Павлов/Kokarev/Кокарев/hyperbolic/гиперболи/FBHFS/patent — 0 попаданий. Курс идёт в обратную сторону: запрещает переносить Finsler-язык на «неподтверждённую физику, космологию или сознание» — knowledge/safety/finsler-geometry-safety.md:3-6; modules/04.../02-applications-with-epistemic-boundaries/content.md:5,21,42. Вероятная смысловая близость (финслерова геометрия как математический язык, к которому апеллирует гипотеза H-поля) — только на стороне памяти (maps/entities/hyperbolic-field-theory.md:«Что»), не доказана репо курса.
- [[arcanum12th-education]] — платформа курса, UUID c41fafce-... — README.md:11-14
- [[denis-banchenko]] — приписанный архитектор репо — .asrp/project.yaml:2
- Хаб-курсы ASRP: Arcanum12th/ASRP.media документы как submodule для «consciousness-space metaphors and author language» (knowledge/source-materials/README.md:8) — единственное место, где автор допускает поиск «метафор пространства-сознания» рядом с Финслером; без результата (school-context.md:25-28).
- Близкие курсы: ai-agents и др. заготовки CourseKit той же структуры (5 модулей × 2 урока; courses-hub COURSE_READINESS.md:25-30).

## Заявления и оговорки
- Научных заявлений о результатах ASRP нет. Единственная «физическая» часть — историческая отсылка к Рандерсу 1941 (асимметричная метрика в 4-пространстве ОТО) с пометкой «исторический мост, а не текущий физический консенсус»; Lorentz-Finsler отличаются от положительно определённого случая (modules/04.../02-.../content.md:19).
- Журнал claims со статусами theorem/analogy/historical/speculation (там же:25-32) — обязательная эпистемическая гигиена.
- Оговорка: приложения из Antonelli-Ingarden-Matsumoto «need modern verification before course claims» (references.md, строка FIN-ANTONELLI...). 
- Внутренних противоречий не найдено; уроки 01 модулей 1-4 заметно короче (36-48 строк) уроков 02 модуля 1 и 5 (106-114) — неравномерная глубина.

## Расхождения с памятью
- maps/clusters/education.md:58 перечисляет «Финслерова геометрия (RU-only)» как курс — совпадает (course.yaml:8 default_language: ru).
- maps/entities/hyperbolic-field-theory.md говорит «гиперболическая (финслерова) геометрия поля, восходящая к работам Д. Павлова и С. Кокарева» — репо курса не содержит упоминаний Павлова/Кокарева/гиперболических полей; курс не обосновывает и не использует теорию H-поля. Связь «финслерово = H-поле» остаётся только в памяти/публикациях ASRP (не в курсе). Рекомендация: пометить как claim ASRP-публикаций, а не как факт курса.
- Нет entity для курса; нет claim-строк о курсе в memory.

## Что не прочитано
Тела модулей 2-5 прочитаны выборочно (урок 4.2, 1.1, начало 3.1 и 5.2); knowledge/deep-research/sources.yaml и research-brief; .asrp/commands и best-practices; submodule knowledge/arcanum12th-documents (не в клоне); CLI.
