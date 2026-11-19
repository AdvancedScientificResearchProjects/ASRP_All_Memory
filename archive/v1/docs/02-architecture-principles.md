---
title: "Архитектура: «мозг» ≠ «материалы», layout, git"
type: moc
lang: ru
status: draft
updated: 2026-11-19
---

# Архитектура: «мозг» ≠ «материалы», layout, git

> ⚠️ **Исторический проектный бриф (НЕ канон).** Актуальный протокол — [`AGENTS.md`](../AGENTS.md), вход — [`index.md`](../index.md).

> Часть брифа ASRP Second Memory. Индекс: [README.md](README.md).

---

## 2b. Архитектурные принципы (из ресёрча — ТРИАНГУЛЯЦИЯ трёх независимых источников)

Три источника независимо сошлись на одной модели: (1) ресёрч по consumption-стороне LLM,
(2) ваш собственный прецедент `wirebee-memory`, (3) внешний ресёрч по PKM / agent-consumable KB.

### Главный принцип: «Мозг» ≠ «Материалы»
Разделить два слоя, которые мы раньше смешивали:
- **Слой МОЗГА (superproject, редактируется постоянно)** — курируемый навигационно-смысловой слой,
  который ВСЕГДА влезает в контекст агента. Живёт в самом `asrp.memory`, НЕ в субмодулях.
- **Слой МАТЕРИАЛОВ (submodules, «холодное хранилище»)** — гигабайты контента (то, что в §3–§6a).
  Агент туда спускается по запросу, не читает целиком.

⚠️ КРИТИЧНО (все три источника): курируемый слой НЕЛЬЗЯ держать в субмодулях — иначе detached-HEAD
и кросс-репо коммиты каждый день. «Мозг» — в родительском репо, «материалы» — в субмодулях.

### Ревизованный канонический layout
```
asrp.memory/                    # SUPERPROJECT = «мозг»
├── llms.txt                    # входная дверь для агента (генерируется): H1+блокквот-саммари+H2-ссылки
├── AGENTS.md (→ CLAUDE.md)     # СХЕМА + рабочие процессы Ingest/Query/Lint. МИНИМАЛЬНО (см. ниже)
├── index.md                    # курируемый мастер-каталог (стиль wirebee/Karpathy), генерируется из frontmatter
├── memory-policy.md            # ЛИФТ из wirebee: что входит / conflict rule / trust order
├── _taxonomy.md                # закрытый словарь type + namespaced-теги
├── decisions/                  # ADR (ЛИФТ из wirebee): ADR-0001 зачем память, ADR-000X lifecycle
├── maps/                       # MOC (Maps of Content): ecosystem-map, research-map, по кластерам
├── materials/                  # glossary.md, links.md, canonical-docs-map.md (ЛИФТ из wirebee)
├── stubs/                      # markdown-саммари бинарников (PDF/PPTX/контракты) — см. ниже, КРИТИЧНО
├── sources/                    # ← ЗДЕСЬ субмодули (весь контент из §3–§6a):
│   ├── ecosystem-map/  knowledge/  courses/  research-hub/  website-content/  press/  partnerships/  legal/
└── scripts/                    # генерация index.md + llms.txt, lint схемы, обход субмодулей
```
(Дерево субмодулей `sources/*` — детально в §3 ниже; §3 = слой материалов внутри этого «мозга».)

### Конвенции для AI-consumption (внешний ресёрч)
- **Index-first, НЕ RAG/вектор.** При объёме < ~500–1000 документов курируемый индекс дешевле, прозрачнее
  и точнее вектор-поиска. У ASRP статей/фрагментов курсов уже сотни — держать порог в уме; при перерастании
  добавить RAG/MCP-слой ПОВЕРХ (Mem0/Zep-класс), не вместо.
- **`AGENTS.md` минимальный.** Исследование ETH Zurich/LogicStar: переинструктирование раздувает reasoning-токены
  до +22% без прироста точности, а авто-генеренный дублирующий CLAUDE.md СНИЖАЕТ успех на 2–3%. Только схема
  + 3 процесса (Ingest / Query / Lint) + правила именования. Симлинк `CLAUDE.md → AGENTS.md`.
- **Бинарники ⇒ markdown-стабы (КРИТИЧНО для ASRP).** Агент НЕ читает надёжно `.pptx`/`.pdf`/`.tex`.
  На каждый дек (`presentations`), контракт (`asrp.contracts` .tex), research-PDF — markdown-саммари в `stubs/`
  с ссылкой на бинарь в субмодуле. Без стаба бинарь невидим для агента.
- **YAML frontmatter (единая закрытая схема):** `title`/`title_ru`, `type` (закрытый словарь:
  paper|article|course|presentation|contract|partnership|press|concept|moc), `source` (провенанс — путь/URL,
  обязателен для контрактов/прессы), `lang`, `tags` (namespaced: `topic/…`,`org/…`,`status/…`), `related` (wikilinks), `updated`.
- **Bilingual EN/RU:** одна канон-версия (EN для тулинга) + `translation_of`; метаключи/теги ТОЛЬКО на английском
  (переводится лишь тело + `title_ru`); lint помечает устаревшие пары по датам `updated`.
- **Генерация индекса из frontmatter в CI** (это легитимно, в отличие от галлюцинированного CLAUDE.md):
  валидация схемы → регенерация `index.md`+`llms.txt` → проверка битых wikilink/сирот → флаг устаревших EN/RU-пар.
- **Опционально Johnny Decimal** для стабильных адресов папок + **MOC/wikilinks** для графа связей (папки 1:1, MOC many:many).

### Шаблон из `wirebee-memory` (ваш прецедент — лифтить почти дословно)
6 durable-бакетов: `decisions/` (ADR), `investigations/` (ресёрч по теме), `materials/` (карты/глоссарий),
`work-log/` (датировано, append-only), `conversations/`, `commits/` (указатели, не диффы). Плюс:
- **memory-policy.md** — «What Belongs / What Does NOT (секреты, крупные копии исходников, дубли канона) /
  Write Pattern / After-Work Update Prompt / **Conflict Rule**». Домен-независим — менять только имена репо.
- **Conflict Rule (эпистемологический ключ):** «Память НЕ истинна автоматически. При конфликте память ↔
  исходный код/контракты/прод — сначала проверить канонический источник, потом обновить память результатом.»
- **Trust order:** код > активные доки > ADR > work-log/investigations > исторический архив.
- **Memory lifecycle:** preflight (читать index+нужное) → работа против канона → postflight (обновить наименьший
  релевантный файл). «Не писать память для транзиентных логов.»
- **Добавить измерение, которого нет в wirebee:** org-wide память охватывает МНОГО проектов/кластеров →
  использовать 6 кластеров экосистемы (§1a) как верхний навигационный срез (в `maps/`).

### Git-архитектура (ресёрч — решающие выводы)
- **Субмодули — правильный backbone** для read-mostly агрегатора: пиннинг коммита (провенанс «какую
  версию читал агент»), нет дублирования байт, независимые обновления/права. Их боль (detached-HEAD,
  parallel dev) бьёт по активной разработке, а не по чтению — поэтому здесь они уместны.
  Отвергнуты: subtree/git-subrepo/monorepo (копируют контент в родителя — фатально из-за репо на 2.4 GB).
- **ПРОБЛЕМА ТЯЖЁЛЫХ РЕПО (критично для ASRP).** НЕ встраивать тяжёлые репо как обычные рекурсивные субмодули.
  Тяжёлые репо в составе памяти:
  - `Hyperbolic_Field_SaccharomycesCerevisiae_Study` — **2.4 GB**
  - `Hyperbolic_Field_BloodPlasma_Study` — **948 MB**
  - `arcanum12th.education-backup` — 555 MB (legal/data-dumps — вообще пересмотреть нужность)
  - `extrasensory-course` — 284 MB · `osnova-contract-docs` — 137 MB · `UAP_Reverse_Engineering_Study` — 83 MB
  - **Политика:** для >~100 MB — либо (a) субмодулить лёгкий стаб-репо «abstract + pointer/manifest»,
    а сами байты (датасеты/видео/notebooks) держать вне clone-пути (S3/HF/отдельный remote), либо
    (b) подключать субмодуль с `update = none` (регистрируется, но не клонируется без явного opt-in).
  - LFS+субмодули — ловушка (отдельная метрируемая квота, cap 2 GB/файл, `--filter` не покрывает LFS).
- **Clone-политика (mixed public/private):** `--recurse-submodules` ПАДАЕТ на первом недоступном приватном
  субмодуле. Поэтому: клон НЕ рекурсивный по умолчанию; `update = none` на репо с приватным доступом
  (независимо от папки — типично `legal/`, `partnerships/`) и тяжёлых; **относительные URL** субмодулей
  (`../repo.git`) — наследуют auth и чинят SSH/HTTPS-mismatch; индекс должен **деградировать грациозно** —
  показывать «private / not fetched», а не битые ссылки.
- **Тулинг индекса:** парсить `.gitmodules` + `git submodule foreach` (тянуть title/abstract/SHA) →
  генерить `index.json`/`llms.txt` (для агента) + человекочитаемый сайт (MkDocs/Docusaurus). Регенерация в CI.
  Именно метаданные-слой делает ленивый/частичный fetch пригодным: агент по индексу решает, что тянуть, до байт.
- **Partial clone (когда всё же тянем):** `git clone --filter=blob:none --recurse-submodules
  --also-filter-submodules` + `git sparse-checkout` (без `--also-filter-submodules` фильтр не доходит до
  субмодулей). Прирост ~4-7x.
- **⚠️ Дрейф указателей (pitfall):** родитель пиннит КОММИТ, не ветку → устаревший указатель молча отдаёт
  старое знание. Автоматизировать бамп указателей в CI (scheduled job: обновить pointers → перегенерить индекс).

---
