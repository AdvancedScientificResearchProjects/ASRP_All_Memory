---
title: "План для Sonnet, открытые вопросы, задача для Fable"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# План для Sonnet, открытые вопросы, задача для Fable

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md).

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 7. Что должна произвести Sonnet (ожидаемые артефакты) — ФАЗИРОВАННО

**Фаза 1 — «Мозг» (superproject, приоритет):**
1. Инициализировать `asrp.memory` по layout §2b: `index.md` (5-секционный, стиль wirebee), `llms.txt`,
   `AGENTS.md` (минимальный: схема frontmatter + Ingest/Query/Lint) + симлинк `CLAUDE.md`,
   `memory-policy.md` (лифт из wirebee: Belongs/NotBelongs/WritePattern/ConflictRule/TrustOrder),
   `_taxonomy.md` (типы = 16 типов сущностей графа §4c), `decisions/ADR-0001` (зачем память; по образцу wirebee).
2. `maps/` — MOC по 6 кластерам экосистемы (§1a) + `materials/`: `chronology.md` (спарсить с
   asrp.tech/chronology), `glossary.md` (seed §5.2), `channels.md` (§6b), `partnerships-registry.md` (7 партнёров §4a).
3. `scripts/` — генератор index/llms.txt из frontmatter + `.gitmodules`-walker (graceful degradation
   для приватных субмодулей: «private / not fetched», не битые ссылки).

**Фаза 2 — Субмодули (`sources/`):**
4. Добавить субмодули из §3 через `git submodule add` с **относительными URL** (`../<repo>.git`).
   `update = none` для: репо с приватным доступом (типично в `legal/`, `partnerships/`) и тяжёлых
   (>100 MB, список §2b-git).
   Для 2.4 GB/948 MB study-репо — решение владельца (§8): стаб-репо vs `update=none`.
5. Создать новые репо (`asrp.research-hub`, `asrp.press`, `asrp.science-documents`, `*-website-content`)
   через `gh repo create` (private), подключить. README research-хаба = реестр §5.1 (ключ — DOI, не RG-ID).
6. `stubs/` — markdown-саммари на каждый бинарный артефакт: деки `presentations` (по .inspect.ndjson!),
   контракты (.tex), патентные PDF. Без стаба бинарь невидим агенту.

**Правила исполнения:**
7. Не коммитить/пушить без явного разрешения; работать в ветке. Команды идемпотентны.
8. Перед включением оставшихся «⚠️» — проверять дерево. RG-данные тянуть через Crossref/Wayback (RG 403).
9. Прогнать линт: битые wikilinks, сироты, отсутствие `source:` у контрактов/прессы, устаревшие EN/RU-пары.

---

## 8. Открытые вопросы владельцу перед действием

### Уже РЕШЕНО ресёрчем (не спрашивать, справочно):
- Классификация репо: `course-kit`/`asrp-courses`/`kazpatent`/`moldova`/`capsule`/`woolf` = КОД/тулинг → исключены.
  `HiperbolicGenerator` = бинарные .3mf, не текст → исключён из текст-агрегатора.
- Authorship форков (`JOR_PYMC_V3_1`/`PLFM_RADAR`/`Sensorized-Soft-Skin`/`Elephant-choruses`) = `isFork` → исключены.
- `asrp.media-backup` пустой (не источник); контент/пресса живут в `asrp.tech-backup` (`documents_content_*.json`).
- «Слепота Grep к субмодулям» = миф (проверено эмпирически, §2d) → MCP не обязателен из-за субмодулей.
- **Личная копия** `Kapustin2000/arcanum12th-documents` (213 MB, 2024) vs org (37 MB, 2026) — из личного
  аккаунта **ничего не брать**; канон = org-версия, даже несмотря на 6× размер личной копии.

### НАСТОЯЩИЕ развилки для владельца (нужно решение):
1. **Тяжёлые study-репо** (2.4 GB Saccharomyces, 948 MB BloodPlasma): стаб-репо «abstract+pointer» vs
   `update=none`-субмодуль? (влияет на клон-профиль всей памяти).
2. **Патентные репо** под личным `denisbanchenko` (7 шт) — переносить/зеркалировать в org? (governance).
3. **Приоритет 1-й итерации:** какие из НОВЫХ репо (research-hub, press, science-documents, av-archive, books,
   grants, corporate-records, website-content) делаем сразу, а какие во 2-ю волну?
4. **research-хаб** — отдельный репо (текущее решение) vs слой внутри `asrp.memory`.
5. **PII студентов** (EEG/генетика/сны) и неопубликованные онко-наблюдения — подтвердить полный запрет в git.
6. **Имена/неймспейс** новых репо (точки в именах: `asrp.research-hub` vs `asrp-research-hub`).
7. **`asrp.science-documents`**: строить ли пайплайн извлечения журнала (БД тонкая — проверить наполнение сначала).

> 💡 Шаблон структуры: `wirebee-memory` — готовая per-partner «вторая память» (ADR + investigations +
> materials + work-log + memory-policy). Sonnet берёт её как ОБРАЗЕЦ (ADR-0001 = «second-memory-repository»).

> 💡 Шаблон структуры: `wirebee-memory` — уже готовая per-partner «вторая память» (ADR + investigations +
> materials + work-log + memory-policy.md). Sonnet должна взять её как ОБРАЗЕЦ при генерации README/структуры
> и `memory-policy` для `asrp.memory` (ADR-0001 там прямо называется «second-memory-repository»).

---

## 9. Задача для Fable

На основе этого брифа собери **единый исполняемый промпт для Sonnet**, который:
- ставит ДВУХСЛОЙНУЮ задачу: сначала «мозг» (superproject-слой §2b: index/llms.txt/AGENTS.md/policy/maps/stubs),
  затем «материалы» (субмодули §3) — фазировка из §7;
- включает полную раскладку repo→path из §3/§4 как таблицу-маппинг + heavy/private-политику (§2b git);
- переносит конвенции дословно: frontmatter-схему, таксономию типов (= типы графа §4c), Conflict Rule,
  Trust Order, правила clone-degradation;
- включает верифицированный реестр публикаций §5.1 (ключ — DOI; RG недоступен ботам — Crossref/Wayback);
- предписывает сначала задать владельцу вопросы из §8, затем действовать;
- задаёт порядок: мозг → новые репо → субмодули → стабы → линт → без пуша до подтверждения;
- напоминает про относительные URL субмодулей и идемпотентность.
Промпт должен быть самодостаточным (Sonnet не видит этот файл), на русском, с явными шагами и критериями готовности.
