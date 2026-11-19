---
title: "Course dossier — ИИ-агенты — от теории к живым системам"
title_ru: "Досье курса — ИИ-агенты — от теории к живым системам"
type: moc
lang: ru
source: "sources/courses-hub/courses/ai-agents/README.md"
cluster: education
status: draft
updated: 2026-11-19
---
# ИИ-агенты — от теории к живым системам

> Досье собрано агентом-харвестером 2026-11-19 по текстовым файлам course-репозитория (читались README, спецификации и часть уроков). Пути вида `sources/courses-hub/courses/…` — вложенный субмодуль, папка может быть пуста. `status: draft`: владельцем не утверждено. Кластер — [education](../clusters/education.md).

## Суть и аудитория
Курс о проектировании AI-агентов: циклы reasoning/action, инструменты, память и RAG, многоагентная координация, evaluation, safety, observability и production-деплой (sources/courses-hub/courses/ai-agents/course.yaml:5-6; README.md:7). Аудитория явно не задана; open-questions.md вопрос про RAG-корпус для практики (knowledge/deep-research/open-questions.md:27).

## Автор и происхождение
- Репо — CourseKit-заготовка для Arcanum12th; автор уроков не указан, архитектура приписана Денису Банченко (.asrp/project.yaml:2); бутстрап сгенерирован 2026-09-14 (project.yaml:3).
- Основа — внешние публикации: ReAct, Toolformer, AutoGen, Generative Agents, Voyager, Reflexion, SWE-agent, документация LangGraph (knowledge/research/ai-agents-course-references.md, REF-001...008).
- Внутренние материалы ASRP/школы — только как «мотивация, примеры и рамка», «avoid treating them as evidence for technical claims» (knowledge/deep-research/school-context.md, раздел Use these as follows); перечислены темы Arcanum12th: Google ADK, MVP LLM-агент на ADK, Docling, Vertex AI, LM Studio (school-context.md, раздел Arcanum12th Context). Сами документы в sparse-клоне отсутствуют.

## Структура
- 5 модулей × 2 урока = 10 уроков (README.md:28-32): 1 Фундаменты агентных систем (105 и 48 строк);
  - модуль 2: Tools, memory и RAG (110, 91);
  - модуль 3: Многоагентная координация (95, 108);
  - модуль 4: Evaluation, safety и governance (97, 95);
  - модуль 5: Живые production-системы (98, 46). Всего 973 строки content.md.
- Module-level content.md — 16-строчный ОБЩИЙ шаблон «Цель / Результат / Source Guidance», идентичный в 5 модулях (modules/01-agent-foundations/content.md:3-16; courses-hub docs/COURSE_READINESS.md:276-279) — уровень модуля не написан.
- Уроки содержательные (не шаблон; подтверждено хабом COURSE_READINESS.md:272-274): практики в виде JSONL-журналов, например HITL-журнал решений (lessons/02-human-in-the-loop-.../content.md:23-29). Homework отсутствуют.
- Запланировано, не сделано: отбор ASRP/media статей, школьных демо (knowledge/source-materials/README.md:7-9); школьные лекции/чеклисты как источник.

## Статус
- course.yaml: status: draft, remote_id пуст; platform course_id 8ca42d7c-962e-40bb-98ae-00bc8cb34ea1 (course.yaml:2; README.md:12). Все 10 уроков draft (lesson.yaml:9). Публикация, цена, формат — в репо не указаны.
- Хаб: «заготовка», 61.4 учебная / 55.0 выгрузка, «в работе» (courses-hub docs/COURSE_READINESS.md:30,271). Именно ai-agents использован как эталон каркаса для сравнения «шаблонности» всех заготовок (COURSE_READINESS.md:99-107) — любопытно: шаблон модулей родился здесь.
- Copyright-аудит: 0 проблемных файлов, «можно публиковать» (courses-hub docs/reviews/2026-09-07-copyright-audit.md:60).

## Связи с экосистемой ASRP
- [[arcanum12th-education]] — платформа (UUID 8ca42d7c-...) — README.md:12
- [[denis-banchenko]] — приписанный архитектор — .asrp/project.yaml:2
- ОТНОШЕНИЕ К ИНЖЕНЕРНОЙ РАБОТЕ ASRP: курс НЕ ссылается на ASRP-проекты (GFS/GMS/DAAT/Inspira/drift/патенты) — grep: 0 попаданий; связь только через .asrp/project.yaml:9-18 (ASRP_Agent_Hierarchy, ASRP_Open_AI_Model_Vault, профиль EDUCATION_COURSE_ORCHESTRATOR, project.yaml:25-28) — то есть курс создаётся и сопровождается той же агентной инфраструктурой ASRP, которую он описывает. Эту инфраструктуру курс не излагает.
- [[uap-course-agent-team]] — родственная практика (мультиагентная сборка курса на opencode/glm) — sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:5; не упомянута в ai-agents; связь — по теме урока 03 «Roles, handoffs, supervisor patterns» (modules/03-.../lessons/01-.../content.md).
- [[uap-reverse-engineering]] — не связан напрямую; общая «evidence-first»-риторика в safety: sandbox/allowlist/logging/human approval/rollback (README.md:58).
- Другие заготовки CourseKit (artifacts, robotics, communication-protocols...) — тот же каркас (COURSE_READINESS.md:271-282).

## Заявления и оговорки
- Научных заявлений о результатах ASRP нет. Safety-рамка курса: «не давать агентам доступ к secrets, платежам, инфраструктуре или внешним действиям без sandbox, allowlist, logging, human approval и rollback» (README.md:58) — нормативное, не измеренное.
- Каждая ссылка снабжена «Caution»: напр. «Prompt traces are not guaranteed faithful reasoning» (references.md REF-001); «Docs are versioned/moving» (REF-008) — честные оговорки.
- Неравномерность: уроки 1.2 и 5.2 (48 и 46 строк) короче остальных (91-110).
- README набран с лишним отступом в 4 пробела (кодблок-артефакт генерации), README.md:3-72.

## Расхождения с памятью
- maps/clusters/education.md:58 включает «AI Agents» в список курсов — совпадает; но в памяти нет сведений об инженерной связи курса с ASRP (Agent Hierarchy / Model Vault / uap-course-agent-team): в репо она лишь инфраструктурная (project.yaml:9-18), не содержательная.
- Нет entity для курса. Хаб называет ai-agents эталоном каркаса (COURSE_READINESS.md:99) — в памяти не отражено.

## Что не прочитано
Тела уроков (прочитан один целиком, остальные — размеры); knowledge/deep-research/sources.yaml, research-brief; .asrp/commands; submodule arcanum12th-documents и asrp.media-documents (не в клоне); платформенный снимок отсутствует.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Building a Resume Matcher with tRPC, NLP, and Vertex AI](../../sources/knowledge/arcanum12th-documents/documents/building-a-resume-matcher-with-trpc-nlp-and-vertex-ai/) — school, фрагмент курса
- [Docling in Working with Texts, Languages, and Knowledge](../../sources/knowledge/arcanum12th-documents/documents/docling-in-working-with-texts-languages-and-knowledge/) — school, фрагмент курса
- [Google ADK and “Startup Technical Guide: AI Agents”: how Google is redefining the way AI…](../../sources/knowledge/arcanum12th-documents/documents/google-adk-and-startup-technical-guide-ai-agents/) — school, фрагмент курса
- [How to Integrate Google ADK with a Custom Interface: A Step-by-Step Guide with Examples](../../sources/knowledge/arcanum12th-documents/documents/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples/) — school, фрагмент курса
- [My Personal Exam: How I Built an MVP LLM Agent on Google ADK](../../sources/knowledge/arcanum12th-documents/documents/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/) — school, продвигает
- [Построение инфраструктуры AI-агентов: три пути от хаоса к масштабируемым системам](../../sources/knowledge/arcanum12th-documents/documents/postroenie-infrastruktury-ai-agentov-tri-puti-ot-haosa-k-masshtabiruemym-sistemam/) — school, фрагмент курса
- [Voice AI systems based on Jambonz: from telephony to human-machine dialogue](../../sources/knowledge/arcanum12th-documents/documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/) — school, фрагмент курса
<!-- materials:end -->
