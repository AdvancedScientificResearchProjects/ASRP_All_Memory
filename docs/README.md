---
title: "ASRP Second Memory — проектный бриф (исторический документ)"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# ASRP Second Memory — проектный бриф (исторический документ)

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md). Пути, счётчики и команды в `docs/` отражают состояние на момент проектирования: `.claude/skills/*` и `.claude/agents/*` удалены; команда инициализации субмодулей без `--checkout` не работает для `update=none`; реестры в [`07-research-hub.md`](07-research-hub.md), [`10-appendices.md`](10-appendices.md) заменены `materials/identifiers.md`.

> ⚠️ **Статус: архив/rationale, не текущее состояние.** Память уже собрана (см. корневой
> [`README.md`](../README.md)) — этот бриф зафиксирован на этапе проектирования (2026-07-07 → 2026-07-09)
> и передавался модели Fable для генерации исполняющего промпта Sonnet. Он остаётся как **источник
> обоснований** (почему выбрана такая архитектура, что было решено и почему) — по Trust Order
> `memory-policy.md` это уровень «investigations», НЕ живой канон. При конфликте с текущим состоянием
> `sources/`/`.gitmodules`/`maps/entities/` — верить текущему состоянию, не этому файлу.
>
> Даты сбора контекста: 2026-07-07 → 2026-07-08. Организация: `AdvancedScientificResearchProjects` (GitHub).
> `gh` CLI авторизован (аккаунт Kapustin2000, scope repo/read:org, протокол ssh).

---

---

## TL;DR (executive summary для Fable)

**Что строим:** `asrp.memory` — двухслойный репозиторий. (1) **«Мозг»** — курируемый markdown в суперпроекте
(index/maps/materials/decisions), всегда доступен агенту, ~2K токенов оверхеда. (2) **«Материалы»** — ~30-40
git-субмодулей контента под `sources/`, большинство `update=none` (ленивая подгрузка). Мозг живёт в
суперпроекте (правишь постоянно), материалы — в субмодулях (пиннятся по коммиту).

**Навигация ИИ:** curated-index + Grep/Read на старте (без MCP, без эмбеддингов — подтверждено ресёрчем и
позицией Claude Code). MCP/векторы — только фаза 2/3 по триггерам (RU-морфология, смысловой поиск по bulk).

**Связи:** entity-страницы (генерятся из `asrp_kumu.json` — 147 сущностей/256 рёбер) + wikilinks + frontmatter +
внешние ID (DOI/патент/UUID) как стабильные ключи.

**7 классов памяти:** ecosystem-map (keystone) · knowledge (статьи/презентации/Obsidian) · courses ·
research-hub (3 потока: study-репо + ResearchGate + журнал) · press+social · partnerships · legal (IP/юр/дампы).

**Ключевые находки ресёрча:** патентный портфель под личным аккаунтом (governance-риск); ASRP — свой
Crossref-издатель (10.66082) + 9-я работа; внутренние DOI ошибочны (нужна верификация по Crossref);
4 US Copyright (не 1); link rot уже съел 4/10 упоминаний (архив срочен); «слепота Grep к субмодулям» = миф.

**Прецедент:** `wirebee-memory` — готовый шаблон (memory-policy, ADR, index, 6 бакетов).

---

## Оглавление (файлы)

- [`01-purpose-and-decisions.md`](01-purpose-and-decisions.md) — Цель, идентичность ASRP, решения владельца
- [`02-architecture-principles.md`](02-architecture-principles.md) — Архитектура: «мозг» ≠ «материалы», layout, git
- [`03-links-model.md`](03-links-model.md) — Модель связей — как материалы линкуются
- [`04-navigation.md`](04-navigation.md) — Навигация ИИ: слои доступа, протокол, MCP, RU-поиск
- [`05-submodule-layer.md`](05-submodule-layer.md) — Слой материалов — структура субмодулей (sources/)
- [`06-inventory.md`](06-inventory.md) — Полная инвентаризация репозиториев + находки
- [`07-research-hub.md`](07-research-hub.md) — Research-хаб (3 потока) + реестр публикаций
- [`08-external-surface.md`](08-external-surface.md) — Внешняя поверхность: сайты, пресса, соцсети, gap
- [`09-build-plan.md`](09-build-plan.md) — План для Sonnet, открытые вопросы, задача для Fable
- [`10-appendices.md`](10-appendices.md) — Приложения: URL/ID, стартовый скелет мозга
- [`../ECOSYSTEM_GRAPH_SEED.md`](../ECOSYSTEM_GRAPH_SEED.md) — онтология-seed (147 сущностей + 256 связей)

> Собрать одним файлом: `cat docs/*.md`.
