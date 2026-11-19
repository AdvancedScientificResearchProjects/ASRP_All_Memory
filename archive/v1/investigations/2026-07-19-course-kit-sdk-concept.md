---
title: "CourseKit → SDK: a direction to capture (2026-07-19)"
title_ru: "CourseKit → SDK: мысль на фиксацию (2026-07-19)"
type: moc
lang: ru
status: draft
related: ["[[arcanum12th-education]]"]
updated: 2026-07-19
---

# CourseKit → SDK — мысль на фиксацию

Не investigation, не verified-факт — быстрая фиксация продуктовой мысли owner'а, чтобы не потерялась.
Источник: github.com/AdvancedScientificResearchProjects/course-kit.

## Что это сейчас

`course-kit` — Python-пакет + CLI (`coursekit new`, `coursekit validate`), генерирующий предсказуемую
структуру course-репозитория (`course.yaml`, `arcanum.yaml`, `modules/`, `knowledge/`) по JSON-схемам
(`schemas/course.schema.json` и т.д.). Явная граница в `.asrp/context.md` репозитория: "CourseKit should
not become a web app by accident"; platform publishing — зона `arcanum12th-cli`, не этого пакета.
Roadmap (`docs/roadmap.md`) уже смотрит в сторону "Later": importers из существующих course-репо,
exporters для LMS/static sites/platform APIs, опциональные web/admin starter apps — но всё это "once the
content layer is stable", не решённое направление.

## Мысль

Owner формулирует вопрос: может ли `course-kit` перерасти из внутреннего content-engine для Arcanum 12th
в нечто более общее — **SDK**, которым другие продукты/экосистемы (не только arcanum12th-core) или даже
внешние потребители могли бы пользоваться для построения курсов/учебного контента по стабильному контракту
(схемы + шаблоны + CLI), а не как приватный tooling-репозиторий одного проекта.

## Открытые вопросы (не решены, требуют owner-ruling)

- SDK для кого: только внутри ASRP-экосистемы (arcanum12th, возможно science-core для учебных материалов)
  или публично distributable (PyPI, открытый repo)?
- Что именно становится публичным API: JSON-схемы (`schemas/`) как контракт, CLI как интерфейс, или оба?
- Совместимо ли с текущей границей "не web app" — SDK per se не противоречит, exporters/web starter apps
  из roadmap "Later" — тоже нет, но требуют явного product-direction решения (сам `context.md` это отмечает).
- Naming/versioning: если это SDK, нужен semver-контракт на schemas/templates, которого сейчас нет.

## Следующий шаг

Не canon, не факт для ingest. Ждёт owner-решения о direction; при готовности — записать как ADR
(в стиле `decisions/ADR-000x-*.md`) или обновить `course-kit`'s `docs/roadmap.md` напрямую в самом
course-kit репозитории.
