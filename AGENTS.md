# AGENTS.md — канон для любого AI-инструмента

Кросс-инструментальный контракт `asrp.memory`. Минимален намеренно: раздувание инструкций
раздувает reasoning-токены без прироста точности. Только схема + 3 процесса + именование.
`CLAUDE.md` наследует этот файл строкой `@AGENTS.md`.

## Frontmatter (закрытая схема)

Каждый курируемый `.md` начинается YAML-блоком. Метаключи и теги — только на английском.

```yaml
---
title: "..."            # человекочитаемый (EN канон)
title_ru: "..."         # билингвальная пара, если уместно
type: <из словаря ниже>
lang: en|ru
source: "sources/.../file"   # ПРОВЕНАНС — обязателен для press/contracts/publications
ids: {doi: "", rg: "", patent: "", kz_patent: "", pct: "", us_copyright: "", uuid: "", bin: "", registry_url: "", orcid: "", ror: ""}   # стабильные foreign keys (закрытый словарь ключей; enforced в scripts/lint.py)
cluster: education|science|media|rnd|consciousness|commerce
related: ["[[slug-a]]", "[[slug-b]]"]
status: verified|draft|external-unverified
updated: 2026-07-09
---
```

**`type` — закрытый словарь (16 типов графа, см. `_taxonomy.md` / §4c):**
`project` · `channel` · `institution` · `person·external` · `person·team` · `patent` ·
`publication` · `outreach` · `funding-source` · `theory-anchor` · `cluster` · `event` ·
`legal-entity` · `tooling-class` · `accreditation` · `legal-disclosure`.
Навигационные MOC/индекс-файлы используют `type: moc`.

## 3 процесса

- **Ingest.** Новое знание → определи `type` и `cluster` → напиши/обнови наименьший релевантный
  файл (entity-страница или реестр `materials/`) → ключуй по внешнему ID → добавь ≥1 wikilink в MOC
  (нет сирот) → допиши строку в `log.md`. PII студентов / секреты — НИКОГДА (см. `memory-policy.md`).
  Механика (M1 write-path): finding-record → дом → canon-ready patch (аппрув владельцем); skill `ingest`
  удалён из репо в #2 — дизайн см. `investigations/2026-07-14-m1-cheap-ingest-design.md`; `scripts/lint.py` (f) advisory сторожит ADR-0002 «один дом».
  Метод харвеста (map→adversarial-verify + model-routing + PII-граница): `decisions/ADR-0003`.
- **Query.** Вопрос → `index.md` (единая точка входа: таблица «тип вопроса → дом факта → источник», кластеры и разрез «по типу» —
  юрлица/команда достижимы только отсюда, home→clusters их не содержит) → `maps/clusters/<кластер>.md`
  → `maps/entities/<slug>.md`. `maps/home.md` — вторичный обзорный MOC-of-MOCs.
  Bulk-контент → стаб + `sources/<x>` (папка может быть пуста: `git submodule status`, затем
  `git submodule update --init --checkout --depth 1 sources/<x>` — `--checkout` обязателен для `update=none`).
  RU-поиск: стем-усечённые Grep-паттерны + EN-варианты.
- **Lint.** Проверь: frontmatter валиден по схеме · `type` из словаря · нет битых wikilinks/сирот ·
  реестры ключуются по внешним ID · EN/RU-пары не разошлись по `updated`. Свежесть внешних ID (M2):
  `scripts/verify-freshness.py` (CI `freshness.yml`, weekly, read-only; dead → update-patch через `ingest`).

## Именование файлов

- entity-страницы: `maps/entities/<slug>.md`, slug = kebab-case (`hyperbolic-blood-plasma`,
  `denis-banchenko`, `fbhfs-patent`).
- реестры и карты: короткое смысловое имя (`identifiers.md`, `clusters/science.md`).
- ADR: `decisions/ADR-NNNN-<kebab-title>.md`, номер монотонный.
- английские basename; тело/`title_ru` — билингвально.
