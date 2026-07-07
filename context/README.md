# ASRP Second Memory — контекст для генерации промпта

> Назначение этого файла: это **контекст-бриф**, который передаётся более умной модели (Fable),
> чтобы она собрала из него **исполняемый промпт**. Этот промпт затем запускается на Sonnet,
> которая физически соберёт репозиторий `asrp.memory` из git-субмодулей.
>
> Даты сбора контекста: 2026-07-07 → 2026-07-08. Организация: `AdvancedScientificResearchProjects` (GitHub).
> Целевой репозиторий: `AdvancedScientificResearchProjects/asrp.memory` (сам этот бриф уже запушен в него).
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
research-hub (3 потока: study-репо + ResearchGate + журнал) · press+social · partnerships · restricted (IP/юр/дампы).

**Ключевые находки ресёрча:** патентный портфель под личным аккаунтом (governance-риск); ASRP — свой
Crossref-издатель (10.66082) + 9-я работа; внутренние DOI ошибочны (нужна верификация по Crossref);
4 US Copyright (не 1); link rot уже съел 4/10 упоминаний (архив срочен); «слепота Grep к субмодулям» = миф.

**Прецедент:** `wirebee-memory` — готовый шаблон (memory-policy, ADR, index, 6 бакетов).

---

## Оглавление (файлы)

- [`01-purpose-and-decisions.md`](01-purpose-and-decisions.md) — Цель, идентичность ASRP, решения владельца
- [`02-architecture.md`](02-architecture.md) — Архитектура: мозг≠материалы, связи, навигация ИИ, git, MCP
- [`03-inventory.md`](03-inventory.md) — Инвентаризация репозиториев + находки (IP, граф)
- [`04-research-hub.md`](04-research-hub.md) — Research-хаб (3 потока) + верифицированный реестр публикаций
- [`05-external-surface.md`](05-external-surface.md) — Внешняя поверхность: сайты, пресса, соцсети, gap-анализ
- [`06-build-plan.md`](06-build-plan.md) — План для Sonnet, открытые вопросы, задача для Fable
- [`07-appendices.md`](07-appendices.md) — Приложения: верифицированные URL/ID, стартовый скелет мозга
- [`../ECOSYSTEM_GRAPH_SEED.md`](../ECOSYSTEM_GRAPH_SEED.md) — онтология-seed (147 сущностей + 256 связей)

> Собрать одним файлом: `cat context/*.md`.
