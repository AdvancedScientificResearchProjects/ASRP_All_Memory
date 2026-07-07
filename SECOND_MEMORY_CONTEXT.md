# ASRP Second Memory — контекст для генерации промпта

> Назначение этого файла: это **контекст-бриф**, который передаётся более умной модели (Fable),
> чтобы она собрала из него **исполняемый промпт**. Этот промпт затем запускается на Sonnet,
> которая физически соберёт репозиторий `asrp.memory` из git-субмодулей.
>
> Даты сбора контекста: 2026-07-07 → 2026-07-08. Организация: `AdvancedScientificResearchProjects` (GitHub).
> Целевой репозиторий: `AdvancedScientificResearchProjects/asrp.memory` (сам этот бриф уже запушен в него).
> `gh` CLI авторизован (аккаунт Kapustin2000, scope repo/read:org, протокол ssh).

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

## Оглавление
- §1-1a Цель, идентичность ASRP, 6 кластеров · §2 Решения владельца
- §2b Архитектура (мозг≠материалы, layout, AI-конвенции, git) · §2c Модель связей · §2d Навигация ИИ (+MCP, RU-поиск)
- §3 Дерево субмодулей · §4 Инвентаризация всех репо (вход/код/форки/legacy) + находки (§4b IP, §4c граф)
- §5 Research-хаб (3 потока, верифиц. реестр публикаций) · §6 Website/press/social · §6c Gap-анализ (новые репо+сбор)
- §7 План для Sonnet (фазы) · §8 Открытые вопросы владельцу · §9 Задача для Fable
- §П1 Верифицированные URL/ID · §П2 Стартовый скелет мозга (шаблоны файлов)

---

## 1. Цель

Собрать **вторую память** ASRP — единый репозиторий-агрегатор `asrp.memory`, который через
**git-субмодули** объединяет весь **контент и знание** организации (не операционный код).
Смысл: одно дерево, из которого человек или AI-агент может читать всё накопленное знание холдинга,
сохраняя при этом раздельную приватность каждого источника (субмодули = отдельные репо со своими правами).

Прецедент именования уже есть: в организации существует `wirebee-memory`.

---

## 1a. Официальная идентичность ASRP (для README памяти)

**ASRP (Advanced Scientific Research Projects)** — US-based исследовательская группа на стыке
исследований сознания и передовых технологий. Модульная экосистема: образование, наука, медиа,
R&D/deep-tech, технологии сознания, коммерция. Профиль лаборатории на ResearchGate:
`researchgate.net/lab/Advanced-Scientific-Research-Projects-Denis-Banchenko`.
Профиль основателя: Denis Banchenko. Публичный сайт: asrp.tech. Все публикации — CC BY-NC-ND 4.0.

**Направления (RG lab):** Quantum Computation & Energy Interfaces; Ancient Civilizations & Cryptoscience;
Education & Cognitive Frameworks; Reverse Engineering & Cybernetics; Full-Stack & Embedded Systems;
Artificial Intelligence & Robotics; Aerospace Systems & UAP; Science & Epistemology; Biomedical
Engineering; Cybersecurity.

**6 ключевых кластеров экосистемы** (из `ASRP_ecosystem_marketing`) — рекомендуемый верхнеуровневый
принцип организации памяти:
1. 🎓 **Education** — платформа Arcanum12th, Telegram-бот, курсы, сертификация.
2. 🔬 **Science** — рецензируемый журнал (asrp.science), исследовательские репозитории, портфель ИС
   (6 патентов KZ + 1 PCT + 1 US copyright).
3. 📰 **Media** — официальное СМИ (asrp.media).
4. ⚙️ **R&D / Deep Tech** — UAP reverse engineering, hyperbolic field studies, forecasting (GFS),
   нейроинтерфейсы, биомед, AI.
5. 🎨 **Consciousness Technology** — ASRP.art, ASRP.drift, Global Mental System (GMS), ASRP.dance.
6. 💱 **Commerce & Lifestyle** — ASRP.exchange, ASRP.fashion, Kapusta.money, Body Food System.

> Существует интерактивный граф экосистемы (147 сущностей, 245 связей): `asrp-graph.surge.sh/preview.html`,
> исходники в `ASRP_ecosystem_marketing/graph/` (`asrp_kumu.json`). Это готовая карта связей —
> кандидат на «оглавление» второй памяти.

---

## 2. Принятые решения (зафиксированы с владельцем)

1. **Охват:** «Контент + знание». Входит: редакционный контент, курсы, презентации, исследования,
   патенты, извлечённый контент сайтов. Договоры и сырые дампы БД — **включаем, но в изолированный
   приватный слой** `restricted/`.
2. **Чувствительные слои** (договоры, патенты, дампы БД): размещаются как **приватные субмодули
   внутри** дерева `asrp.memory`, в отдельной ветке `restricted/`. Дерево единое, доступ управляется
   на уровне каждого репо.
3. **Исследования — отдельный HUB.** Создаётся отдельный репозиторий-хаб под исследования
   (рабочее имя `asrp.research-hub`), куда владелец **вручную сгрузит исследования с ResearchGate**
   для последующего анализа. Существующие public research-репо организации подключаются в этот хаб.
   Хаб, в свою очередь, подключается к `asrp.memory` субмодулем под `research/`.
4. **Контент сайтов — отдельные репозитории.** Тексты/видео/медиа с сайтов извлекаются в **новые
   content-репозитории** (напр. `asrp.tech-website-content`) и подключаются субмодулями под
   `website-content/`. На этом этапе — только спроектировать структуру; извлечение может идти отдельной итерацией.
5. **Внешние форки исключаются.** Биоакустика/робототехника R&D — это зеркала чужого open-source,
   не собственная память ASRP. В `asrp.memory` не входят.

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
│   ├── ecosystem-map/  knowledge/  courses/  research-hub/  website-content/  press/  partnerships/  restricted/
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
  - `arcanum12th.education-backup` — 555 MB (restricted/data-dumps — вообще пересмотреть нужность)
  - `extrasensory-course` — 284 MB · `osnova-contract-docs` — 137 MB · `UAP_Reverse_Engineering_Study` — 83 MB
  - **Политика:** для >~100 MB — либо (a) субмодулить лёгкий стаб-репо «abstract + pointer/manifest»,
    а сами байты (датасеты/видео/notebooks) держать вне clone-пути (S3/HF/отдельный remote), либо
    (b) подключать субмодуль с `update = none` (регистрируется, но не клонируется без явного opt-in).
  - LFS+субмодули — ловушка (отдельная метрируемая квота, cap 2 GB/файл, `--filter` не покрывает LFS).
- **Clone-политика (mixed public/private):** `--recurse-submodules` ПАДАЕТ на первом недоступном приватном
  субмодуле. Поэтому: клон НЕ рекурсивный по умолчанию; `update = none` на приватных (`restricted/`,
  `partnerships/`) и тяжёлых; **относительные URL** субмодулей (`../repo.git`) — наследуют auth и чинят
  SSH/HTTPS-mismatch; индекс должен **деградировать грациозно** — показывать «restricted / not fetched»,
  а не битые ссылки.
- **Тулинг индекса:** парсить `.gitmodules` + `git submodule foreach` (тянуть title/abstract/SHA) →
  генерить `index.json`/`llms.txt` (для агента) + человекочитаемый сайт (MkDocs/Docusaurus). Регенерация в CI.
  Именно метаданные-слой делает ленивый/частичный fetch пригодным: агент по индексу решает, что тянуть, до байт.
- **Partial clone (когда всё же тянем):** `git clone --filter=blob:none --recurse-submodules
  --also-filter-submodules` + `git sparse-checkout` (без `--also-filter-submodules` фильтр не доходит до
  субмодулей). Прирост ~4-7x.
- **⚠️ Дрейф указателей (pitfall):** родитель пиннит КОММИТ, не ветку → устаревший указатель молча отдаёт
  старое знание. Автоматизировать бамп указателей в CI (scheduled job: обновить pointers → перегенерить индекс).

---

## 2d. НАВИГАЦИЯ ИИ — как агент ходит по базе (из ресёрча Claude Code docs, 2026-07)

### Слои доступа и токен-бюджеты (что где лежит и когда грузится)
| Слой | Содержимое | Когда грузится | Бюджет |
|---|---|---|---|
| `CLAUDE.md` (= `@AGENTS.md` + Claude-специфика) | Идентичность репо, 6-8 правил, **навигационный протокол**, инструкция lazy-init субмодулей, указатель на `index.md`. Карта, не территория | Каждая сессия | ≤100 строк ≈ **1-1.2K токенов** |
| `.claude/skills/memory-nav/SKILL.md` | Полная процедура поиска/init/fan-out, grep-рецепты (в т.ч. RU-стемминг), по-доменные подсказки в `reference/` | Метаданные всегда (~100 ток), тело — по триггеру | **~100 всегда / ~2-3K по триггеру** |
| `index.md` (генерится из frontmatter в CI) | Мастер-каталог: каждый source+map, конкретные 1-3-предложные описания, пути, флаги доступа/размера, init-статус | Шаг 1 любого вопроса | **2-4K токенов** |
| `llms.txt` | Генерируемое зеркало index.md (spec llmstxt.org) — для НЕ-Claude инструментов | Редко (interop) | 1-2K |
| `maps/*.md` (MOC) | По-доменные списки связей с аннотациями; `home.md` = MOC-of-MOCs | Шаг 2 | 300-800 ток каждый |
| стабы субмодулей | Абстракт+ключевые пути+размер+доступ+команда init | Шаг 3 | ~150-300 каждый |
| `sources/<sub>/CLAUDE.md` | Локальные конвенции источника | Лениво, ПОСЛЕ init, при чтении файлов там | ≤50 строк |
| `.claude/agents/kb-researcher.md` | Read-only fan-out субагент | На спавн (свой контекст) | родитель платит ~1-2K за саммари |

**Постоянный оверхед: ~1.5-2K токенов (<1% окна). Типовой вопрос: ~6-14K. Fan-out: ~2K/субагент, но вне окна родителя.**

### Навигационный протокол (пошагово — прописать в CLAUDE.md и memory-nav skill)
1. **Старт сессии:** CLAUDE.md (@AGENTS.md) грузит протокол; регистрируется skill `memory-nav`.
2. **Вопрос** → читать `index.md` (НЕ грепать вслепую по дереву — индекс сужает пространство).
3. **Выбрать домен** → читать `maps/<domain>.md` (MOC).
4. **MOC → источник** → читать его стаб (материализован ли субмодуль, как достать).
5. **Если папка пустая** → `git submodule status` → `git submodule update --init --depth 1 --filter=blob:none sources/<name>` (пред-разрешено в settings).
6. **Внутри источника:** Grep/Glob по концепту (для RU — стем-усечённые паттерны + EN-варианты); Read только совпавшее; локальный CLAUDE.md подгрузится сам.
7. **Широкий/кросс-доменный вопрос** → спавнить 2-4 `kb-researcher` параллельно, каждый возвращает ≤2K-саммари с цитатами путей.
8. **Ответ с цитатами путей**; долговременные выводы → в коммит `log.md`, НЕ в чат.

### Решающие выводы ресёрча (документировано в Claude Code docs)
- **Субдиректорные CLAUDE.md ленивы** — грузятся при заходе в папку. НО: неинициализированный субмодуль =
  пустая папка без файла → предзагрузочное описание ОБЯЗАНО жить в стабе суперпроекта. `@import` — НЕ ленив
  (платится каждую сессию, макс 4 хопа) → НЕ импортировать index в CLAUDE.md.
- **Пустой субмодуль — failure mode №1:** агент решит «тут пусто». Подтверждено issues Claude Code
  (#17293 плагины, #27156 worktree не делают init). Митигация: SessionStart-хук с `git submodule status` +
  правило в CLAUDE.md «пустая папка ≠ нет контента, сделай init». ⚠️ Миф «Claude grep пропускает субмодули»
  (#7852) НЕ подтверждён — ripgrep рекурсит в субмодули по умолчанию; реальная проблема — именно пустые папки.
- **Один skill `memory-nav`, НЕ 35 доменных** (35×100 ток метаданных = 3.5K впустую + путаница триггеров).
  Домены — в Level-3 reference-файлах ОДНОГО скилла.
- **НЕ авто-генерить CLAUDE.md/index LLM-ом** — исследование ETH/LogicStar: авто-доки снижают успех на 2-3%
  и +20% стоимость, когда доки уже есть. Индекс — рукой или из реального frontmatter, не галлюцинацией.
- **Fan-out субагентов:** оркестратор + параллельные воркеры дают +90.2% на research-eval Anthropic ценой ~15x
  токенов; выигрывает на breadth-first read-heavy; проигрывает на sequential/write-heavy.
- **Cross-session память = сам репо (committed artifacts), НЕ auto-memory.** `log.md` (append-only журнал
  ingest/изменений) + `decisions/` в git — видны команде, не протухают. Auto-memory (нативная, v2.1.59+,
  `~/.claude/.../memory/MEMORY.md`, первые 200 строк/25KB) — только для личных навигационных привычек.
  Периодический consolidate/lint против протухания. (Опция для custom-агентов: API memory tool `memory_20250818`.)

### Поиск по RU-контенту (ресёрч EN/RU)
- **grep/ripgrep для RU:** case-folding Unicode работает; но морфология — слабость (греп `настройка` не ловит
  `настройки/настройке`). Митигация в skill: грепать **стем-усечённые** паттерны (`настройк`) + EN-варианты.
- **Индекс — не сейчас, а фаза 3.** До ~500-1000 док curated-index+grep выигрывает у векторов (дешевле,
  прозрачнее). Если строить — **гибрид в одном embedded-хранилище**: LanceDB (`ru_stem` BM25 + BGE-M3/
  multilingual-e5-large dense + RRF). RusBEIR: лексика и dense выигрывают на разных типах запросов.
  Избегать: FTS5-only без RU-стемминга; RU-only эмбеддеров (FRIDA — «англ. качество неизвестно») для
  билингвального корпуса; отдельных по-язычных индексов (доки смешивают языки).

### Фазовая модель retrieval — когда вводить MCP / векторы / граф
Не строить лишнего заранее. Эскалация по мере роста:

| Фаза | Триггер | Слой поиска |
|---|---|---|
| **1 (СТАРТ)** | сейчас, до ~500-1000 курируемых заметок | ТОЛЬКО curated `index.md`+MOC + Grep/Read. Никакого MCP, никаких эмбеддингов. Позиция самого Claude Code + Карпатти. |
| **2** | grep по концептуальным запросам жжёт токены; bulk-контент субмодулей надо искать «по смыслу» | +ОДИН семантический/BM25 MCP, scoped ТОЛЬКО на bulk-субмодули (curated-слой остаётся на grep). Кандидаты: `claude-context` (код), obsidian-notes-rag/sqlite-vec (проза). |
| **3** | билингвальный смысловой поиск, RU-морфология критична | гибрид в одном embedded-хранилище: LanceDB `ru_stem` BM25 + BGE-M3 dense + RRF |
| **4** (может не понадобиться) | сложные запросы по связям «кто с кем/что из чего» | граф поверх wikilinks+frontmatter — но `asrp_kumu.json` уже даёт это дёшево; полноценный граф-слой скорее избыточен |

**Эвристика «grep vs semantic» (прописать в routing CLAUDE.md):**
- **Grep/Read** → ключевые слова, известные символы/ID, структурные паттерны, малый curated-слой.
- **Semantic MCP** → концептуальные «где мы обсуждаем X», запросы по всему bulk-корпусу.

**⚠️ Failure mode (важно): агенты ИГНОРИРУЮТ MCP, когда доступен grep** — модель по привычке жмёт встроенный
grep даже при наличии лучшего семантического инструмента. Митигация: не уповать на прозу-инструкцию, а
ФОРСИТЬ маршрутизацию через `PreToolUse`-хук (перехват grep) или mandatory-skill. Плюс: **не вешать много MCP** —
7 серверов ≈ 67K токенов определений (⅓ окна!); держать поисковую поверхность в ~1-2 инструмента (index, search).

**Прецеденты архитектуры (подтверждают наш дизайн):** Karpathy LLM-Wiki (raw/ + wiki/ + index.md, `qmd` как
опциональное дополнение, НЕ замена markdown); Noah Brier «Claude Code as Second Brain» (Obsidian ~1500 заметок,
PARA, навигация файлами без индекса); meta-repo/virtual-monorepo паттерны (тонкий top-слой над многими репо,
`repos.yaml` + `AGENTS.md` + dated session-logs). Наш `asrp.memory` = meta/spine-репо; субмодули = bulk-листья.
⚠️ Публичного кейса «прод-wiki компании через Claude Code с submodules+search-MCP» НЕ существует — мы первопроходцы.

### MCP-слой: вердикт по готовым решениям и дизайн тонкого custom-MCP
**Готовые серверы — ни один не является submodule-aware И RU-aware.** Вердикты:
- `basic-memory` (AGPL-3.0, markdown+SQLite+hybrid) — ближайший, НО хочет свой формат заметок
  (`[category]` observations, типизированные `[[link]]`) + AGPL — риск для org. Пилот только на curated-слое.
- `docs-mcp-server` (MIT, `file://` скан локальных папок, 90+ форматов, опц. эмбеддинги) — кандидат на
  BULK/субмодульный слой (готовый способ закрыть невидимость субмодулей).
- **Отклонить:** Anthropic reference `memory` (свой JSONL-граф, игнорит markdown), `cognee` (тяжёлый ECL +
  своя БД), `mem0-mcp` (archived, cloud), obsidian-mcp-серверы (требуют живой Obsidian-процесс).

**Resources vs Tools: экспонировать ВСЁ как TOOLS, не resources.** Поддержка MCP-resources в Claude Code
ненадёжна (dynamic templates «closed/not-planned» #4110, HTTP-resources недоступны #11292); roots
депрекейтнуты (RC 2026-07-28). Tools = agent-controlled + через ToolSearch стоят ~0 токенов до вызова.
Держать 4-6 инструментов (7 MCP-серверов ≈ 67K токенов определений).

**Дизайн тонкого custom-MCP (если строим — фаза 2), 4 ядра + 2 опции:**
```
search_kb(query, scope?=curated|bulk|all, lang?=en|ru|auto, mode?=lexical|semantic|hybrid, limit?=20)
   → [{path, submodule, lang, score, line, snippet}]   # свой rg по всему дереву вкл. субмодули; лемматизация RU; возвращает УКАЗАТЕЛИ, не payload
get_document(path, submodule?, lines?)  → {path, frontmatter, content}   # дотягивается внутрь субмодулей + резолвит стабы бинарников
list_map(moc?)  → [{path, title, type, tags, summary, wikilinks_out[]}]  # оглавление из index/MOC без grep-сканов
get_backlinks(note, depth?=1)  → {inbound[], outbound[]}   # обход графа wikilinks БЕЗ граф-БД (90% ценности графа)
git_context(path, mode=log|blame, limit?)   # опц.: «почему/когда факт добавлен»
sync_index()   # опц.: инкрементальный реиндекс на git pull / submodule update
```
Бэкенд RU/гибрид: LanceDB (встроенный Snowball `ru_stem` + BM25+dense) ИЛИ SQLite FTS5 + `fts5-snowball`;
эмбеддеры FRIDA(MIT)/USER-bge-m3/BGE-M3. Server-instructions ≤2KB (ToolSearch читает их для маршрутизации).

### ✅ РАЗРЕШЕНО ЭМПИРИЧЕСКИ (2026-07-08): «слепота к субмодулям» — миф
Два ресёрч-потока разошлись (поток «MCP/KB» ссылался на #7852 «Grep пропускает субмодули» как обязательный
триггер MCP; поток «git-serving» называл это неподтверждённым). Проверено прямым тестом (parent-репо +
инициализированный субмодуль с маркером):
| Инструмент | Видит содержимое инициализированного субмодуля? |
|---|---|
| `git grep` (git-native) | ❌ пропускает — ИСТОЧНИК МИФА (его спутали с поведением инструментов) |
| `rg` (движок Grep-инструмента Claude Code) | ✅ находит |
| `grep -r`, `find`, `rg --files` (аналог Glob) | ✅ находят |
| неинициализированный субмодуль (`deinit`) | пустая папка → ничего (ожидаемо) |
- **Вывод:** ripgrep (на котором построен Grep) рекурсит в инициализированные субмодули нормально.
  Единственная реальная проблема — ПУСТЫЕ неинициализированные папки, что закрыто lazy-init воркфлоу (§2d выше).
- **Следствие для архитектуры:** MCP НЕ обязателен из-за субмодулей. Триггеры MCP остаются только: RU-морфология
  и смысловой поиск по bulk-корпусу (фаза 2/3). На старте — чистый curated-index + Grep/Glob, без MCP.
- ⚠️ Оговорка: тест выполнен через raw `rg`/`grep` (в этой сессии сам Grep-инструмент был отключён харнессом),
  но движок — ripgrep, поведение однозначно. Рекомендуется 30-секундное подтверждение самим Grep-инструментом
  в целевой среде Claude Code перед финальным решением.

### Внешние подтверждения «grep достаточно на старте» (не строить лишнего)
- Amazon «Keyword search is all you need» (AAAI 2026): agentic keyword-search достигает **94.5% faithfulness
  RAG без векторной БД**. LlamaIndex: семантика окупается лишь на миллионах док. GraphRAG-Bench: граф часто
  ХУЖЕ ванильного RAG, помогает только на настоящих multi-hop (+5-20 пт) ценой ~3x времени/~2x токенов →
  граф-слой откладывать до измеренных multi-hop провалов, которые не решает обход wikilinks.

## 2c. МОДЕЛЬ СВЯЗЕЙ — как материалы линкуются между собой

### Механизм линковки (5 уровней)
1. **Entity-страницы как хабы связей** (`maps/entities/<slug>.md`) — по одной на проект/человека/патент/
   публикацию/партнёра. Всё, что касается сущности, сходится на её странице. **Генерируются из
   `asrp_kumu.json`** (147 сущностей / 256 типизированных рёбер — граф УЖЕ является машиночитаемым
   хранилищем связей; не рисовать связи заново, а импортировать).
   → **ГОТОВЫЙ SEED УЖЕ ИЗВЛЕЧЁН:** `ECOSYSTEM_GRAPH_SEED.md` (в этом же репо, рядом с брифом) — все 147
   сущностей по типам + все 256 связей в формате `from --[тип]--> to`. Это буквальный исходник для
   генерации `maps/entities/*` и `related:`-линков. Sonnet: читать его, не парсить JSON заново.
2. **Wikilinks `[[slug]]`** в теле курируемых заметок — граф для Obsidian/агента.
3. **Frontmatter-связи:** `related: ["[[…]]"]`, `source:` (провенанс), `translation_of:` (EN↔RU),
   `part_of:` (кластер).
4. **Внешние ID как стабильные foreign keys:** DOI, RG-ID, номера патентов, mention-UUID, BIN/Sunbiz —
   сводный реестр `materials/identifiers.md` (seed = П1). Ссылка по ID переживает переименования файлов.
5. **Указатели в субмодули:** стаб/entity-страница → `sources/<path>` + init-статус + размер.

**Правила:** каждая заметка → ≥1 MOC (нет сирот); связи типизированы словами графа (co-author,
scientific base for, covers, validates, feeds data to…); битые wikilinks ловит линт (§7.9).

### Карта УЖЕ НАБЛЮДАЕМЫХ связей (собрано за сессию — seed для entity-страниц)

**Хаб «Hyperbolic Field / FBHFS» (самый связанный узел экосистемы):**
патент KZ 2025/1095.1 (`denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent`) → научная база для
продуктов **DAAT Crystal** и **ASRP.fashion** (типизировано в графе) → 5 study-репо
(`BloodPlasma` ← воспроизведено Ovseannicova, «sole analyst»; `Agricultural`; `Saccharomyces`;
`DAAT_Crystal`; `Emitter_Programs`) → деки `04_Hyperbolic_Field_Platform`, `05_Blood_Plasma`,
`06_Saccharomyces` в `presentations` → hardware: `HiperbolicGenerator` (.3mf эмиттеры) + `QTDSA`
(биохрональная линия) → пресса: samaraonline24 «Пирамиды Гизы» → аутрич: **Cortical Labs**
(вход через BloodPlasma-репо) и **Stanford/Nolan** (гипотеза темпоральной десинхронизации) →
внешняя теория: 3D-time framework (World Scientific DOI в whitepaper README).

**Хаб «GFS/GMS»:** US Copyright TXu002114560 (**2018** — GFS запротоколирован за 7 лет до всего) →
патенты GFS (KZ 2025/1096.1, репо) + GMS → публикация №3 (DOI 10.33140/JIBF.03.01.03 + 3 версии) →
код `gfs-*` (вне памяти, но линкуется) → событие Theta EuroCon Berlin 09.2025 → Habr 947040 +
Medium-близнец Капустина → данные: `arcanum12thbot` «feeds dreams + biosensor» (ребро графа) →
расчёты: Kapusta.money → методы: Banchenko-Technology Set (публикации №5, №7).

**Хаб «Lucid dreaming»:** публикации №6 (Blokhin Cell + Kapustin AI Model), №7, №8 →
`lucid-dreams-course` → интервью в `asrp.media-documents` (Dorokhov, Karkotis, Raduga, Schredl…) →
зеркала на Medium @lorddenisbanchenko → mentions №1/2/5 (экономика снов, биоритмы, рынок ОС) →
ru-Wikipedia «Алгоритм Банченко» → бот-интерпретация снов → Udemy-курс → tproger-статьи Капустина.

**Хаб «Inspira-X»:** патент KZ 2025/0914.1 (репо) → публикация №1 (10.66082/asrp-2026-001, self-published)
→ `breathing-practices-course` → ребро графа «bundle component (respiratory biosensor)» → DAAT-стек.

**Хаб «UAP»:** `UAP_Reverse_Engineering_Study` → `uap-reverse-engineering-course` → дек `07_UAP` →
аутрич NSWC IHD (Cardillo) → форк `JOR_PYMC_V3_1` (вне памяти, но исторический контекст) →
статья про элемент-115 на asrp.media → Nexus 2013 (региональный контекст, НЕ упоминание).

**Хаб «Таро/эзотерика»:** `tarot-course` → приложение `TARO` → книги на Litres →
US Copyright TXu002122428 (2018) → `artifacts-course` → фрагменты в `arcanum12th-documents`.

**Люди (мульти-роли — критично для entity-страниц):**
- **Bilovodenko** — ТРОЙНАЯ роль: CRO + со-автор публикаций + патрон ($10K на /patrons);
- **Grivtsova** — партнёр (центр «Стратегия» на /collaborations) + со-автор + именной метод (публикация №4);
- **Ovseannicova** — CBE + первый автор Inspira-X + воспроизводитель BloodPlasma + личный TikTok;
- **Kapustin** — CTO + именной метод (Dream Match AI Model) + автор tproger/Habr/Medium + личный GitHub
  с копиями arcanum12th; **Banchenko** — центр всего: публикации, патенты (личный GitHub!), книги,
  АиФ-авторство, Udemy, ORCID 0000-0002-1286-2981.

**Партнёрства ↔ материалы:** OSNOVA (`osnova-contract-docs` ↔ /collaborations) · Grivtsova/Strategy
(договор? ↔ публикация №4 ↔ /collaborations) · Neiry (EEG ↔ возможно `capsule` SDK — проверить) ·
Woolf (репо `woolf` ↔ /collaborations) · Wirebee (`wirebee-memory`+`contract-docs`, но НЕ на публичной
странице — расхождение, отразить в реестре).

**Кросс-слойное правило трёх поверхностей (§5.3):** одна научная работа живёт в трёх местах
(study-репо ↔ RG/DOI ↔ статья журнала/дек) — реестр research-хаба сшивает их за счёт DOI-ключа;
той же логикой: один продукт = патент ↔ исследование ↔ курс ↔ дек ↔ страница сайта ↔ соцканал.

---

## 3. Слой материалов — структура субмодулей (`sources/`)

```
asrp.memory/
├── README.md                     # карта/индекс второй памяти + описание слоёв
├── .gitmodules                   # все субмодули
│
├── ecosystem-map/                → ASRP_ecosystem_marketing    # KEYSTONE: таксономия, портфель ИС,
│                                 #   список публикаций, граф экосистемы, монетизационный нарратив
│
├── knowledge/                    # редакционный контент платформ (public/private per repo)
│   ├── media-documents/          → asrp.media-documents
│   ├── arcanum12th-documents/    → arcanum12th-documents
│   ├── banchenko-workspace/      → DENIS_BANCHENKO_WORKSPACE   (Obsidian vault)
│   └── presentations/            → presentations               (.pptx деки + брендбук)
│
├── courses/                      # образовательные материалы (школа 12thArcanum + ASRP education)
│   ├── ai-agents/                → ai-agents-course
│   ├── artifacts/                → artifacts-course
│   ├── body-building/            → body-building-course
│   ├── breathing-practices/      → breathing-practices-course
│   ├── communication-protocols/  → communication-protocols-telemetry-course
│   ├── embedded-systems/         → embedded-systems-programming-course
│   ├── extrasensory/             → extrasensory-course
│   ├── finsler-geometry/         → finsler-geometry-course
│   ├── lucid-dreams/             → lucid-dreams-course
│   ├── microelectronics/         → microelectronics-course
│   ├── robotics/                 → robotics-course
│   ├── rtos-embedded-os/         → rtos-embedded-os-course
│   ├── security-ssh-debugging/   → security-ssh-debugging-course
│   ├── tarot/                    → tarot-course
│   ├── uap-reverse-engineering/  → uap-reverse-engineering-course
│   ├── tarot-reference/          → TARO                         (справочник по картам таро)
│   └── _catalog/                 → asrp-courses                 (агрегатор курсов; ПРОВЕРИТЬ: контент vs тулинг)
│
├── research/                     # ИССЛЕДОВАНИЯ — подключается отдельный хаб
│   └── hub/                      → asrp.research-hub            (НОВЫЙ репо, см. §5)
│
├── website-content/              # извлечённый контент сайтов (НОВЫЕ репо, см. §6)
│   ├── tech/                     → asrp.tech-website-content    (создать)
│   ├── science/                  → asrp.science-website-content (создать)
│   ├── media/                    → asrp.media-website-content   (создать)
│   └── arcanum12th/              → arcanum12th-website-content  (создать)
│
├── press/                        → asrp.press                  # НОВЫЙ репо: внешние СМИ + лог аутрича (§6a)
│                                 #   press-mentions/ (сторонние публикации о ASRP)
│                                 #   outreach-log/   (собственный аутрич: LinkedIn, кейсы контактов)
│
├── partnerships/                 # B2B-сотрудничество с компаниями (private submodules, §4a)
│   ├── wirebee/
│   │   ├── memory/               → wirebee-memory              # per-partner "вторая память" (ADR, investigations)
│   │   └── contract-docs/        → wirebee-contract-docs       # вклад ASRP, инженерия, контракты
│   └── osnova/
│       └── contract-docs/        → osnova-contract-docs        # contracts/governance/records/reference
│
└── restricted/                   # ЧУВСТВИТЕЛЬНОЕ — приватные субмодули, изолированный слой
    ├── contracts/                # собственные договоры ASRP (партнёрские — в partnerships/)
    │   ├── asrp/                 → asrp.contracts
    │   └── sub/                  → sub-contracts
    ├── patents/                  # см. §4b — основной IP-портфель живёт ВНЕ организации!
    │   ├── atlant/               → Atlant_Patents
    │   ├── reverse-engineering/  → patents-reverse-engineering
    │   └── kazpatent/            → 7 репо под ЛИЧНЫМ аккаунтом denisbanchenko (§4b)
    └── data-dumps/               # сырые дампы БД / бэкапы
        ├── documents/            → documents
        └── education-backup/     → arcanum12th.education-backup
```

---

## 4. Полная инвентаризация репозиториев (ground truth)

### 4.0 ВХОДИТ — ecosystem-map/ (KEYSTONE, проверено содержимое)
- **ASRP_ecosystem_marketing** (public) — НЕ маркетинговый инструмент, а сводная карта знания
  организации: таксономия 6 кластеров, портфель исследований и патентов, полный список публикаций
  (`whitepaper/README.md`), интерактивный граф экосистемы (`graph/asrp_kumu.json`, 147 сущностей),
  команда/руководство, юр. лица, монетизационный нарратив (EN/RU). Это естественный «корень»/оглавление
  второй памяти. Подключить субмодулем в `ecosystem-map/`.

### 4.1 ВХОДИТ в `asrp.memory` — knowledge/ (редакционный контент)
Проверено содержимое:
- **asrp.media-documents** — статьи медиа-платформы. На каждую статью: `content.en.md` + `content.ru.md`
  + `images/*/metadata.yaml` + `metadata.yaml`. Чистый билингвальный редакционный контент.
- **arcanum12th-documents** — фрагменты курсов/эзотерический контент (EN/RU) + сырые дампы в `data/raw/*.json`.
- **DENIS_BANCHENKO_WORKSPACE** — Obsidian-хранилище (`.obsidian/`, `content/documents/*_ru.md`, каталоги медиа).
  Фактически уже готовый «второй мозг».
- **presentations** — готовые `.pptx` деки (Master, Research Portfolio, Investor, по каждому исследованию)
  + `brand/asrp-presentation-brand-system.md` + агент-стратег.

### 4.2 ВХОДИТ — courses/ (курсы школы 12thArcanum + ASRP education)
`ai-agents-course`, `artifacts-course`, `body-building-course`, `breathing-practices-course`,
`communication-protocols-telemetry-course`, `embedded-systems-programming-course`, `extrasensory-course`,
`finsler-geometry-course`, `lucid-dreams-course`, `microelectronics-course`, `robotics-course`,
`rtos-embedded-os-course`, `security-ssh-debugging-course`, `tarot-course`, `uap-reverse-engineering-course`,
`TARO` (справочник таро).
- РЕШЕНО (проверено деревом): `asrp-courses` и `course-kit` — это ТУЛИНГ, НЕ контент. Исключить.
  - `course-kit` — CLI генерации/валидации курсов (`coursekit/cli.py`, schemas, `.tpl` шаблоны).
  - `asrp-courses` — «ASRP Courses Hub»: 270 MB это `processed_videos/`/`covers/` + видео-пайплайн
    (Whisper/ffmpeg). ВАЖНО: сам контент курсов там подключён 13 git-СУБМОДУЛЯМИ (`course-repos/`,
    список в `courses.tsv`). Т.е. `asrp-courses` — это уже мини-агрегатор курсов через субмодули
    (второй внутренний прецедент паттерна). Для памяти подключаем сами course-репо напрямую (см. выше),
    а не `asrp-courses` (чтобы не тянуть видео-артефакты и тулинг).

### 4.3 ВХОДИТ — research/ (через отдельный хаб, §5)
Решающий критерий — `isFork=false` (собственное исследование ASRP), проверено через `gh repo list`.

**Собственные исследования ASRP (public, fork:false) — точно входят:**
- `Hyperbolic_Field_Agricultural_Study` — поля → прорастание/рост растений (EN/RU)
- `Hyperbolic_Field_BloodPlasma_Study` — коагуляция плазмы крови; KZ 2025/1095.1 Patent; ASRP.drift
- `Hyperbolic_Field_SaccharomycesCerevisiae_Study` — модуляция поля на дрожжах, биохронал (~2.4 GB)
- `Hyperbolic_Field_DAAT_Crystal_Study` — взаимодействие человека с DAAT-кристаллами, когнит./физиол. тесты
- `UAP_Reverse_Engineering_Study` — реверс-инжиниринг UAP-технологий
- `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA` — массив сенсоров отклонения времени (hardware)
- `Axionetic_Sensing_Reactions_Platform_in_Art` — объективизация состояний сознания в искусстве

**Приватное исследование ASRP (fork:false, private) — входит:**
- `Hyperbolic_Field_Emitter_Programs` — аудио-программы/сигналы/протоколы для эмиттеров поля

**⭐ НОВОЕ из графа (2026-07-08) — исследования, которых НЕТ среди GitHub-репо (только в графе/на сайте):**
- `Hyperbolic Field Plants Study`, `Hyperbolic Field Fish Caviar Study` — заявлены как проекты, но
  отдельных репо в org не найдено. → В реестр research-хаба внести как «планируется/нет репо» (TODO-строки).
- **Theory-anchors (5)** — научный каркас, кандидаты в `maps/entities/` и глоссарий: Temporal-desynchronization
  hypothesis · Three-Dimensional Time framework · Channel-19/21 taxonomy · Hyperbolic Dispersion Materials
  for Cancer Detection · Quantum Resistant Ledger. Связаны рёбрами `underpins`/`formal backbone for`.
- **Research-lineage фигуры (external):** Vadim Chernobrov (уфология), Bob Lazar (element-115/S-4) —
  контекстные якоря UAP-линии, НЕ члены команды. В entity-страницах пометить как external context.
- **Outreach-таргеты (institution):** Boeing, Koniku, Neurable, Paradromics, Michael J. Fox Foundation,
  Saatchi, JINR Dubna, LANL/DoE, Cortical Labs, Stanford, NSWC IHD, VA. → слой `outreach-log/` (§6a).
- **Patrons ≈$165k совокупно** (граф уточняет сумму) — 6 именованных: Alexander Ovsyannikov (lead),
  Burilova, Shishkin, Mutsalkhanova-Yushchenko, Bilovodenko, Grivtsova. → `materials/patrons.md`.
- **Юрлицо-владелец IP:** ASRP ТОО ПНИР (KZ, BIN ***REMOVED***) держит ВЕСЬ патентный портфель
  (8 патентов); ASRP LLC Florida держит US Copyright. Рёбра `owns`/`files at` в seed.

**⚠️ Прототип, не исследование:** `ASRP_WebAR_MiniScene` (public, fork:false, но 0KB, пустой testbed
для визуализации DAAT-кристаллов). По умолчанию НЕ в research-хаб; можно в отдельный prototypes-слой.

**ИСКЛЮЧЕНО из research (оказались `isFork=true` — адаптированный чужой код, НЕ собственное исследование):**
`JOR_PYMC_V3_1` (байесовская JOR-модель аномального полёта, UAP-смежная, но форк), `PLFM_RADAR`,
`Sensorized-Soft-Skin`, `Elephant-choruses-context-convergence`. См. §4.6.
- ⚠️ `HiperbolicGenerator` (private, .3mf модели эмиттеров) — не форк; уточнить: research-asset (в хаб) vs производственный файл.

### 4a. ВХОДИТ — partnerships/ (B2B-сотрудничество, private submodules, проверено содержимое)
Отдельный класс: цельная память по каждой компании-партнёру (шире, чем договоры).
- **Wirebee** (телефония / voice-AI платформа):
  - `wirebee-memory` — **прецедент паттерна**: per-partner «вторая память» с ADR (в т.ч.
    `ADR-0001-second-memory-repository`), investigations (jambonz/netsapiens/ultravox/smart-queue),
    materials (glossary, platform-map, links), work-log. Использовать как шаблон структуры для asrp.memory.
  - `wirebee-contract-docs` — запись вклада ASRP: contribution logs, engineering stack analysis,
    телефония, контракты, артефакты (`archive/wirebee-data/`).
- **Osnova**: `osnova-contract-docs` — contracts/ · governance/ · records/ · reference/ · templates/ · OSNOVA_ARCHIVE/.
- ⚠️ Код партнёрств НЕ входит: `wirebee-core`, `wirebee-phone-platform` (операционный код).
- РЕШЕНО (проверено деревом): `moldova` = продукт Roboved (LEGO EV3 сенсоры, STM32-прошивки, roboved.ru) —
  КОД, исключить. `capsule-public-v1.3.0` = публичный C/C++ SDK нейроинтерфейса/EEG-гарнитуры «Capsule»
  (CNFB.h, CEmotions.h, Doxygen) — SDK стороннего/партнёрского устройства, КОД, исключить.
  `woolf` = свалка вендоренных внешних проектов (langchain-main, terraform-main…) — КОД, исключить.
- **Публичный реестр партнёрств (asrp.tech/collaborations, 7 позиций)** — партнёрский слой памяти должен
  покрыть ВСЕ: Neiry (EEG) · Medical Center «Strategy»/Grivtsova · Rebis · Woolf University · OSNOVA GmbH ·
  Tesla for Business · DARPA (BAA). Репо-доки есть только у OSNOVA и Wirebee (Wirebee, кстати, на публичной
  странице НЕ значится); для остальных — записи в реестре `partnerships/README.md` без субмодулей.

### 4b. НАХОДКА: IP-портфель под личным аккаунтом `denisbanchenko` (7 public репо, вне организации!)
Обнаружено через граф экосистемы. Полная документация патентных заявок — официальная переписка с
Казпатентом, стадии экспертизы, юрдокументы — лежит НЕ в org, а под личным аккаунтом:

| Репо (github.com/denisbanchenko/…) | Патент | Размер |
|---|---|---|
| `Kazpatent_Fractal_Biomedical_System_Patent` | KZ 2025/1095.1 — FBHFS (база DAAT Crystal + fashion + plasma study) | 2 MB |
| `Kazpatent_Inspira-X_Respiratory_Analysis_Patent` | KZ 2025/0914.1 (№ 399693) | 2.9 MB |
| `Kazpatent_Global_Forecasting_System_Patent` | KZ 2025/1096.1 — GFS (Kapusta rating substrate) | 18 MB |
| `Kazpatent_Biophotonic_Neurodiagnostic_System_Patent` | KZ 2025/1097.1 | 20 MB |
| `Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent` | KZ 2025/0592.1 + **PCT 412362** | 5.6 MB |
| `Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent` | KZ 413554 — ASRP.drift | 32 MB |
| `Kazpatent_Body_Food_System_Patent` | (KZ заявка; связан с US Copyright TXu002116250) | 735 KB |

- Подключить все 7 субмодулями в `sources/restricted/patents/kazpatent/` (или в отдельный `ip/`-слой —
  репо публичные, так что `restricted/` не обязателен; решить с владельцем).
- ⚠️ Губернанс-вопрос владельцу: перенести/зеркалировать эти репо в организацию? Личный аккаунт —
  единая точка отказа для ключевого IP-портфеля.
- **US Copyright — КОРРЕКЦИЯ (верифицировано через официальный API publicrecords.copyright.gov):
  регистраций ЧЕТЫРЕ, а не одна** (внутренние доки заявляют «1 US Copyright»):
  - TXu002114560 — «Global Foresight System» (Banchenko, 27.08.2018 — GFS запротоколирован ещё в 2018!)
  - TXu002116250 — «Body Food System» (08.09.2018)
  - TXu002122428 — «The short divination tarot course for beginners» (23.10.2018 — связан с книгами/TARO)
  - VAu001586295 — картина «Bearer of Souls» (2024; claimant ASRP LLC, контакт info@asrp.art; рег. 04.01.2026)
- **Kazpatent/PCT внешне НЕ верифицируются:** KZ-заявки до гранта не публикуются в открытых реестрах;
  PCT под «Banchenko» в Google Patents нет (нормально при 18-мес. лаге публикации с 2025). Единственный
  источник документации — 7 репо `denisbanchenko` выше → их сохранность критична вдвойне.
- **Юрлицо Florida (Sunbiz L17000209665, сверено с copyright-записью):** members: Banchenko
  (Playa del Carmen, Мексика), Kapustin (Берлин), Ovseannicova (Кишинёв); агент сменён 06.2025.

**Губернанс: знание рассеяно по 3+ аккаунтам (проверено):**
| Аккаунт | Что там | Статус |
|---|---|---|
| `AdvancedScientificResearchProjects` (org) | основной корпус (~165 репо) | канон |
| `denisbanchenko` (личный) | **7 патентных репо** (полный Kazpatent-портфель) | НЕ в org — единая точка отказа |
| `Kapustin2000` (личный) | 8 arcanum12th-репо (не форки, независимые копии, private) | вероятные дубли, НО: личный `arcanum12th-documents` = **213 MB (2024-12)** vs org 37 MB (2026-06) — личная копия в 6× больше и может содержать контент/медиа, которых нет в org-версии. Сверить перед списанием |
⚠️ Задача для памяти: зафиксировать канонический источник по каждому пересечению; личные патентные репо —
зеркалировать/переносить в org (решение владельца).

### 4c. Граф экосистемы как структурная модель памяти (`graph/asrp_kumu.json`)
Проанализирован: **147 типизированных сущностей / 256 типизированных связей, полностью билингвальный**
(label/labelRu, description/descriptionRu), с registry-URL. Таксономия сущностей:
`project`(26) · `channel`(24) · `institution`(21) · `person·external`(11) · `person·team`(10) · `patent`(9) ·
`publication`(8) · `outreach`(8) · `funding-source`(7) · `theory-anchor`(5) · `cluster`(5) · `event`(4) ·
`legal-entity`(3) · `tooling-class`(3) · `accreditation`(2) · `legal-disclosure`(1).
- **Юрлица (с номерами):** ASRP LLC Florida #L17000209665 (filed 2017-10-10, операционная/коммерческая);
  ASRP ТОО ПНИР Казахстан BIN ***REMOVED*** (Байконур, 27.01.2024, ДЕРЖИТ патентный портфель);
  ASRP UK entity (reinstatement в процессе).
- **Использовать этот JSON как seed машиночитаемого слоя памяти:** из него генерируются entity-страницы
  в `maps/` (MOC по кластерам/проектам/людям/патентам) и кросс-линки. Это готовая онтология —
  не изобретать таксономию заново, а переиспользовать типы сущностей графа в frontmatter `type:`.

### 4.4 ВХОДИТ — restricted/ (приватные субмодули, изолировано)
- Договоры (собственные ASRP): `asrp.contracts`, `sub-contracts`
  (партнёрские `*-contract-docs` перенесены в partnerships/ — они шире, чем юр. документы)
- Патенты: `Atlant_Patents`, `patents-reverse-engineering`
  - ⚠️ `kazpatent` (Python) — вероятно тулинг подачи в KZ-патент, не контент. По умолчанию исключить.
- Дампы БД / бэкапы: `documents` (дампы arcanum12th.education + asrp.media + промпты агентов),
  `arcanum12th.education-backup`
  - ⚠️ Прочие бэкапы (`asrp.tech-backup`, `asrp.media-backup`, `asrp.shop-backup-`, `capsule-public-v1.3.0`)
    — уточнить нужность; по умолчанию НЕ включать (это дампы кода/БД, не знание).

### 4.5 НЕ входит — операционный код (websites/apis/bots/tools/SDK)
Все `*-website`, `*-api`, `*-api-graphql`, `*-core`, `*-cli`, `*-bot`, `*-mcp`, `*-mobile`, `*-admin-web`,
`*-author-web`, `*-studio`, движки и инструменты. В частности:
`asrp.tech-api`, `asrp.science-api`, `asrp.science-api-graphql`, `asrp.media-api`, `asrp.market-api`,
`arcanum12th-api`, `crossref-service`, `email-service`, `media-service`, `video-uploader-engine`,
`graphql-schema-watcher`, `services`, `packages`, `editor`, `ai-journalist`, `telegram-tma-boilerplate`,
`asrp-ui-library`, `agent-landing-builder`, `content-orchestrator-cursor`, `content-orchestrator-agentic`,
`ASRP_marketing_engine` (движок, НЕ путать с `ASRP_ecosystem_marketing` — тот входит, см. §4.0),
`lang-agent-core`, `lumus-ai`, `docgen`, `docling`,
`developer-bridge`, `github-sdk`, `presfeed-scrapper`, `pressfeed-scrapper`, `geo-data`, `dev-envs`,
`gfs-model`, `gfs-mcp`, `gfs-api`, `gfs-website`, `gfs-telegram-bot`, `Neuro_Play_SDK`, `asrp.science-llm`,
`agent-project-manager`, `asrp.monitoring`, `woolf`, `moldova`, `OmniVoice-Studio`, `arcanum12th-automation`,
`arcanum12th-core`, `arcanum12th.education` (само приложение), `arcanum12th-telegram-bot`, `12thArcanumBot`,
все `wirebee-*` (кроме contract-docs), все `*-website` (Vue-приложения), `asrp.synchromodel`, `asrp.media`(пусто),
`asrp.partner-telegram-bot`, `asrp.science-telegram-bot`, `crystal-oscillator`, `patents-reverse-engineering`(если код).

### 4.6 НЕ входит — внешние форки (R&D зеркала open-source, `isFork=true`)
Биоакустика/робототехника/аудио: `avex`, `aves`, `NatureLM-audio`, `naturelm-audio-demo`, `birdnet-go`,
`orca_core`, `orcahand_description`, `IsaacLab_team1`, `rwr_system`, `faive_gym_oss`, `drasdic_api`,
`voxaboxen`, `beans-zero`, `BEBE`, `biodenoising`, `biodenoising-datasets`, `srl_il`, `ispa`, `vqace_mpc`,
`biodcase_2025_task1_public`, `fewshot`, `OmniVoice-Studio`, `leaflet_color_markers`.
UAP/hardware-смежные форки (адаптированы под R&D, но НЕ собственное исследование): `JOR_PYMC_V3_1`,
`PLFM_RADAR`, `Sensorized-Soft-Skin`, `Elephant-choruses-context-convergence`.
> Полный набор: все public-репо с `isFork=true` (проверено `gh repo list --visibility public --json isFork`).

### 4.7 НЕ входит — legacy 2017–2018 (архив «Атлант»/СПб)
`geotron`, `geotron_cameras`, `ecology`, `atlant_inception`, `atlant_inception_3D_models`, `atlantida`,
`camerton`, `portal`, `client-application`, `eco`, `cds_adapter`, `get_from_cameras_and_write_loop`,
`monitor_for_simicon`, `the_engine_of_sites_on_the_clojur`, `gos_tech_nadzor`, `restaurants`,
`Smart_city_of_St_Petersburg`, `asrpukatlant`, `photo_video_fixation`, `photo_video_fixation_new`,
`EISLO_ANDROID_APP`, `leaflet_color_markers`.
(⚠️ `Atlant_Patents` — исключение: патенты могут быть ценны, вынесены в restricted/patents/.)

---

## 5. Research-хаб (`asrp.research-hub`) — агрегатор ТРЁХ потоков

Создать НОВЫЙ репозиторий `AdvancedScientificResearchProjects/asrp.research-hub` (private по умолчанию),
подключить к `asrp.memory` субмодулем под `research/hub/`. Хаб сводит три источника научного знания ASRP:

```
asrp.research-hub/
├── README.md                 # единый реестр: canonical work ↔ репо ↔ RG ↔ asrp.science article
├── studies/                  # ПОТОК 1: собственные GitHub-исследования (субмодули, §4.3)
│   ├── hyperbolic-agricultural/    → Hyperbolic_Field_Agricultural_Study
│   ├── hyperbolic-blood-plasma/    → Hyperbolic_Field_BloodPlasma_Study
│   ├── hyperbolic-saccharomyces/   → Hyperbolic_Field_SaccharomycesCerevisiae_Study
│   ├── hyperbolic-daat-crystal/    → Hyperbolic_Field_DAAT_Crystal_Study
│   ├── hyperbolic-emitter-programs/→ Hyperbolic_Field_Emitter_Programs   (private)
│   ├── uap-reverse-engineering/    → UAP_Reverse_Engineering_Study
│   ├── qtdsa/                      → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA
│   └── axionetic-art/              → Axionetic_Sensing_Reactions_Platform_in_Art
├── researchgate/             # ПОТОК 2: публикации RG (метаданные + копии; PDF на RG/OSF, CC BY-NC-ND 4.0)
│   └── <по canonical work, seed из §5.1>
└── journal/                  # ПОТОК 3: статьи журнала asrp.science
    └── documents/            → asrp.science-documents   (НОВЫЙ репо, извлечь из БД, см. §5.4)
```

- `README.md` — единый реестр исследований: canonical topic, авторы, версии/RG-ID, DOI, статус,
  ссылка на репо-исследование, ссылка на статью в asrp.science. Одна работа = одна строка,
  три «поверхности» (репо / RG / журнал) сшиваются в ней.
- ⚠️ Открытый вопрос: хаб — отдельный репо (текущее решение, владелец сказал «отдельный hub») vs слой внутри памяти.

### 5.1 Канонический список публикаций — ВЕРИФИЦИРОВАНО через Crossref/Wayback (2026-07-07)
Внешний ресёрч верифицировал и ИСПРАВИЛ внутренние данные (`whitepaper/README.md` содержит ошибки в DOI!).
**Ключевать реестр по DOI (Crossref), НЕ по RG-ID** — ResearchGate отдаёт 403 на все автоматические
запросы; рабочий пайплайн извлечения: **Crossref REST API + Wayback Machine + сайты журналов** (не RG).

**⭐ ОТКРЫТИЕ: ASRP — собственный Crossref-издатель.** DOI-префикс **10.66082** («ASRP Science»,
registrant: Advanced Scientific Research Projects LLC). Это инфраструктурный актив журнала asrp.science.

| # | Канонический topic | Журнал / DOI (верифицировано) | RG ID (справочно) | Дата |
|---|---|---|---|---|
| 1 | **Clinical Validation of Inspira-X** | **ASRP Science (self-published), DOI 10.66082/asrp-2026-001** | 404163473 | 2026 |
| 2 | **BCI Systems & Neural Interfaces review** | без DOI (Technical Report) | 396126506 | Oct 2025 |
| 3 | **GMS/GFS architectural whitepaper** | *J. of Investment, Banking and Finance* 3(1), **DOI 10.33140/JIBF.03.01.03** (Opast) · OSF preprint 10.31219/osf.io/yq5wt | 388438082 (+384668260, 384706504) | Jan 2025 |
| 4 | **Grivtsova stress diagnostics** | *AJMCRR*, **DOI 10.58372/2835-6276.1206** · OSF 10.31219/osf.io/trbq5 | 394039715 (+382592608, 383412731) | Aug 2024 |
| 5 | **Forecasting via Banchenko-Technology** | ***Japan Journal of Research***, **DOI 10.33425/2690-8077.1119** (sciencexcel) | 381995064 (+381550885, 381675683) | Jul 2024 |
| 6 | **Dream-synchronisation methodology** | OSF preprint **10.31219/osf.io/mgpxn**; журнальная версия — RG 378492219 | 378492219 (+377492383) | Jan 2024 |
| 7 | **Banchenko-Market funding (blockchain/NFT)** | ***Moscow Economic Journal***, **DOI 10.55186/2413046X_2023_8_8_414** | 378492156 | Aug 2023 |
| 8 | **Lucid dreaming induction (Banchenko Algorithm)** | *Journal of Brain and Nerves* vol 8, **DOI 10.15761/JBN.1000134** (OAText) | 370913525 | Mar 2023 |
| 9 | ⭐ **НЕ БЫЛО В СПИСКЕ: «Reincarnation as an Object of Interdisciplinary Research…»** (Banchenko, Ovseannicova, Kapustin, Zmiienko, Khorev, Savelev, Semiletau) | **ASRP Science, DOI 10.66082/asrp-2026-002** (self-published) | — | 2026 |
| 10 | ⭐ доп. OSF-препринт: **«Banchenko Business Model» (NFT-funding вариант)** | OSF **10.31219/osf.io/3k7tn** | — | Jun 2024 |

**Исправления к внутренним докам (важно для памяти — internal docs САМИ ошибаются):**
- DOI 10.17605/OSF.IO/P9KHU (заявлен внутренними доками как DOI GMS/GFS-СТАТЬИ) — это OSF-project-DOI
  (резолвится через doi.org на osf.io/p9khu, но НЕ зарегистрирован в Crossref как статья);
  реальный журнальный DOI статьи — 10.33140/JIBF.03.01.03. В реестре хранить оба с корректными типами.
- DOI 10.33425/2690-8077.1119 принадлежит Forecasting-статье в *Japan Journal of Research*, НЕ Inspira-X/AJMCRR.
→ Урок для памяти: Conflict Rule работает — внешняя верификация нашла ошибки в собственных README.

**RG-статистика (Wayback-снапшоты):** Банченко — 14 публикаций · 3 859 reads · 10 цитирований (проф.
аффилиации: ASRP London UK с 2007! + Байконур с 12.2023, институт: МАИ); Капустин — 12 публ. · 3 321 reads ·
6 цит.; Гривцова — 6 публ. · 2 297 reads. Lab-страница НЕ извлекается (403, нет архивных снапшотов).

### 5.2 Ключевые концепции/методы (глоссарий для реестра)
- **Banchenko-Market** — глобальный рынок осознанных сновидений и трансцендентальных состояний сознания.
- **Mental Object** — устойчивый нейронный паттерн, извлечённый из состояния сознания, классифицированный
  AI и токенизированный на quantum-resistant ledger.
- **Neurointerface** (намеренно не «BCI») — перенос состояний сознания между биологическими субъектами.
- **GMS** (Global Mental System) / **GFS** (Global Forecasting System) — мета-кластер экономики сознания.
- Фундаментальные методы: Banchenko Dream Synchronization Mnemonics; Blokhin Dream Network Concept;
  Kapustin Dream Match Search AI Model; Grivtsova stress diagnostics; Banchenko-Technology Set.

### 5.3 Трёхпоточный маппинг (ядро реестра README хаба)
Каждая каноническая работа сшивается по трём поверхностям. Sonnet должна построить эту таблицу
и вынести пробелы (нет репо / нет статьи в журнале / не выгружено с RG) в TODO реестра.

| Canonical work | Поток 1: репо-исследование | Поток 2: RG ID | Поток 3: asrp.science article |
|---|---|---|---|
| Inspira-X (дыхание/биофидбек) | (нет прямого репо; ↔ breathing-practices-course) | 404163473 | ? проверить в журнале |
| BCI / Neural Interfaces review | — | 396126506 | ? (technical report) |
| GMS/GFS whitepaper | ↔ `gfs-*` (код, вне памяти) | 388438082 | ? |
| Grivtsova stress + GFS | — | 394039715 | ? |
| Forecasting (Banchenko-Technology) | — | 381995064 | ? |
| Dream synchronisation | — | 378492219 | ? |
| Banchenko-Market (funding) | — | 378492156 | ? |
| Lucid dreaming induction | ↔ `lucid-dreams-course` | 370913525 | ? |
| Blood Plasma coagulation | ↔ `Hyperbolic_Field_BloodPlasma_Study` | (в составе hyperbolic) | ? |
| UAP reverse engineering | ↔ `UAP_Reverse_Engineering_Study` | — | ? |

### 5.4 Поток 3 — журнал asrp.science (НОВЫЙ репо `asrp.science-documents`)
- **Проблема:** у журнала НЕТ контент-репо (в отличие от `asrp.media-documents` / `arcanum12th-documents`).
  Статьи хранятся в БД, отдаются через `asrp.science-api` / `asrp.science-api-graphql`. Сайт `asrp.science-website`
  содержит только UI-компоненты (`ArticleCard.vue` и т.п.), не сам контент.
- **Решение:** создать НОВЫЙ репо `asrp.science-documents` по образцу `asrp.media-documents`
  (на статью: `content.en.md` + `content.ru.md` + `metadata.yaml` + изображения), извлечь контент из БД
  через API/GraphQL или дамп. Подключить в хаб под `journal/documents/`.
- **Полезное:** `asrp.science-llm` содержит пайплайн (`app/tools/pdf_tools.py`, `TRANSLATE-RESEARCH.md`)
  и PDF в `assets/` — можно переиспользовать для извлечения/перевода статей. Сам `asrp.science-llm` — код, вне памяти.
- ⚠️ Извлечение статей журнала — отдельная итерация; на этом шаге спроектировать структуру + создать репо-заглушку.

---

## 6. Контент сайтов (`website-content/`)

- Спроектировать НОВЫЕ репо под извлечённый контент: `asrp.tech-website-content`,
  `asrp.science-website-content`, `asrp.media-website-content`, `arcanum12th-website-content`
  (и при необходимости market/art/gfs/donate).
- Источники извлечения (Vue-приложения, код НЕ входит): `asrp.tech-website`, `asrp.science-website`,
  `asrp.media-website`, `arcanum12th-website`, `asrp.market-website`, `asrp.art-website`, `gfs-website`,
  `asrp.donate-website-`, `asrp.author-profile-website`.
- На данной итерации: только спроектировать раскладку и создать пустые репо-заглушки + подключить субмодулями.
  Само извлечение текстов/видео — отдельная последующая задача.

---

## 6a. Упоминания в СМИ + лог аутрича (`asrp.press`)

Отдельный класс «внешней памяти» — как ASRP отражается во внешнем мире. Создать НОВЫЙ репо
`AdvancedScientificResearchProjects/asrp.press` (private по умолчанию), подключить под `press/`.

**Структура:**
- `press-mentions/` — сторонние публикации о ASRP (третьи лица). Каждая запись: заголовок, издание,
  дата, URL, язык, скриншот/копия текста (на случай удаления оригинала), к какому продукту относится.
- `outreach-log/` — собственный аутрич и публичные сигналы: LinkedIn-посты, кейсы контактов.

**Источники — УТОЧНЕНО веб-краулом 2026-07-07 (media-backup пустой, НЕ источник):**
1. **ВАЖНАЯ КОРРЕКЦИЯ МОДЕЛИ:** блок «О нас говорят» на asrp.tech/about — это **10 статей** (не 7),
   и ссылки ведут НЕ на внешние издания, а на **самохостящиеся mention-страницы asrp.media**
   (`asrp.media/{en,ru}/mentions/<uuid>`, пейволл после интро, версии EN/ES/UK/DE/FR/RU).
   Полный список с UUID зафиксирован веб-краулом (10 позиций: Экономика сновидений bca4a48c-…,
   Синхронизация биоритмов 75137d67-…, Качество сна 2cc80a0a-…, Инвестор 0e306fae-…, Рынок ОС
   20820d89-…, Два кейса инвестиций f51c12c3-…, Пет-проект 45085cc0-…, 4 технологии 22c8800c-…,
   Сон и код 6b889aa4-…, Биржа 0718ed9c-…; даты выборочно: 06.2024, 10.2023, 09.2023).
   → Значит контент mentions УЖЕ в БД asrp.media — извлекается тем же пайплайном, что и статьи
   (`documents_content_*.json` в `asrp.tech-backup` — 7.2 MB текстов, проверено). В `press-mentions/`
   хранить: реестр (кто внешнее издание-первоисточник, если есть, — напр. newsSamara) + тексты из БД.
2. **Outreach-материал** — секция «Outreach Dynamics» в `ASRP_ecosystem_marketing/README.md`: 3 кейса
   (NSWC IHD / Cardillo, Cortical Labs, Stanford / Nolan Lab) + LinkedIn-треки. → в `outreach-log/`.
3. `if24.ru/person/denis-banchenko` — внешний экспертный профиль с колонками (настоящее внешнее упоминание).

**Верифицированные ВНЕШНИЕ публикации (веб-ресёрч 2026-07-07) — seed для `press-mentions/`:**
| Издание | Материалы | Примечание |
|---|---|---|
| **tproger.ru** | 5+ статей: «Сон и код», «От пет-проекта до научного исследования», «4 технологии будущего», «Как нейросети помогают изучать ОС» (06.2023), «ОС и VR: тренировки швейцарской олимпийской сборной» (12.2024), «Пет-проекты, которые выстрелят в 2025» (экспертная вставка Банченко) | В осн. авторские Капустина (byline «CTO, ASRP») |
| **astanahub.com** | кросс-посты tproger-статей | |
| **samara.aif.ru** | «Будущее за снами. Зачем спецслужбы изучают ОС» (22.02.2022, авторская Банченко — у него есть авторская страница АиФ с биографией) · «Ключи к подсознанию» (17.11.2021, интервью, со скептическими контр-голосами Дорохова/РАН) | Наиболее «настоящая» пресса |
| **samaraonline24.ru** | «Гиперболические поля и пирамиды Гизы…» (06.08.2025, Марина Куцина) | = вероятный «newsSamara» из tech-backup |
| **habr.com** | «Мой первый AI & Blockchain хакатон: создание GFS на Theta EuroCon» (17.09.2025, Капустин; EN-близнец на Medium) | |
| **ru.wikipedia.org** | статья «Осознанные сновидения», секция с описанием «Алгоритма Банченко» (ссылка на JBN-статью 2023) | ⚠️ COI/notability-риск удаления — мониторить |
| **nexusmagazine.com** | «UFO Sightings Over Kazakhstan» — Vol 20 №6, **2013, автор Paul Stonehill** | НЕ связано с ASRP (предшествует); в реестре пометить как «контекст региона», не упоминание |

**⚠️ КРИТИЧЕСКИЙ ВЫВОД — link rot уже произошёл:** 4 из 10 mention-титулов НЕ находятся живыми нигде
(«Экономика сновидений», «Синхронизация биоритмов», «Товары и услуги на рынке ОС», «Биржа»).
Самохостящиеся копии на asrp.media — возможно ЕДИНСТВЕННЫЕ выжившие. → Архивный слой press-mentions
обязан хранить ПОЛНЫЕ копии текстов (не только URL), и это надо сделать скоро.

**Негативные результаты (ценно для реестра — пометить «lost/unverifiable»):** нулевое независимое
англоязычное покрытие (весь EN-след самиздат: Medium/LinkedIn/платные OA-журналы); нулевое критическое/
разоблачающее покрытие (ближайшее — скептические голоса внутри АиФ-статьи 2021); vc.ru/RBC/Lenta/Dzen/
Pikabu — ничего.

**Контекст-флаг для реестра публикаций (§5.1):** OAText, Opast, Science Excel часто числятся в списках
pay-to-publish изданий; наиболее мейнстримный журнал портфеля — Московский экономический журнал (ВАК).
Фиксировать в метаданных реестра тип издания — это часть честной внутренней картины.

**⭐ `asrp.tech/chronology` — датированная летопись 2017→2026 (наивысшая ценность для памяти):**
все регистрационные номера, DOI, RG-ID, вехи с датами: LLC Florida 10.10.2017 (#L17000209665) →
KZ ТОО Байконур 27.01.2024 → 5 Kazpatent-заявок 2025 → Tesla Business Program 22.08.2025 →
**NCI grant application 75N91025R00005** → GFS @ Theta Hackathon Berlin 11.09.2025 → DARPA BAA 16.09.2025 →
Cortical Labs переговоры → 2026: **OSF prereg osf.io/Jgt3h**, Stanford/Nolan, US Navy NSWC IHD, BCI report,
Inspira-X validation, UK reinstatement. → Спарсить в `materials/chronology.md` памяти как канон-таймлайн.

**`asrp.tech/collaborations` — 7 публичных партнёров (сшивается со слоем partnerships/!):**
Neiry (EEG, neiry.ru) · Medical Center «Strategy»/Grivtsova · Rebis (rebis.site) · **Woolf University**
(← в org есть репо `woolf`!) · **OSNOVA GmbH** (← `osnova-contract-docs`!) · Tesla for Business · DARPA (BAA).
→ Реестр partnerships/ должен покрыть все 7, а не только wirebee/osnova.

**Смежные структурные страницы (для materials/ и maps/):** /patents (7 позиций — сверено с графом),
/patrons (именованные доноры с суммами, 6 уровней), /team (7-8 человек с ORCID/RG-ссылками),
/investors (6 non-equity моделей), /transparency (KZ/US юрдокументы), /events (5 событий),
/projects (17), /researches (9 программ с GitHub-ссылками). ROR-профиль организации: `03v7hjb52`.

**Мёртвые домены (контент существует ТОЛЬКО как project-страницы asrp.tech):** asrp.art (ECONNREFUSED),
asrp.shop (TLS error), asrp.market (NXDOMAIN), asrp.exchange (NXDOMAIN). `asrp.tech/gfs-model/` — 404.
**asrp.science реально тонкий:** печатный выпуск Issue 07/2025 упомянут, ISSN не найден, публичного
списка статей нет → извлечение журнала (§5.4) может дать мало; проверить БД прежде чем строить пайплайн.
**arcanum12th.education:** 14 курсов в каталоге, у всех 0 уроков публично; маркетинговые цифры
(250K студентов, 1800 курсов) противоречат каталогу — в память класть каталог, не маркетинг.

⚠️ Разделять: press-mentions = что пишут О НАС третьи лица; outreach-log = что публикуем МЫ. Не смешивать.
⚠️ Часть outreach-материала чувствительна (переговоры, оборонка) — репо private по умолчанию.

## 6b. Соц-каналы и видео-архив (`channels/` внутри asrp.press или отдельный `asrp.social-archive`)

Инвентарь каналов — ground truth из `ASRP_ecosystem_marketing/README.md` («Distribution Channels», 2026-Q2):

| Платформа | Хэндлы | Охват (внутр. данные) | Уникальный контент? |
|---|---|---|---|
| TikTok | `@asrp.tech` (главный), `@asrp.media`, `@asrp.science`, `@asrp.art`, `@arcanum12th`, `@ovseannikova` | 6 014 подп. / 51.4K лайков (главный) | видео (фан-аут, в осн. деривативы) |
| YouTube | `@ASRPtech` (главный, с янв 2018!), `@ASRPart`, `@ASRPmedia`, `@ASRPfashion`, `@Arcanum12th` | 447 подп. · **22 видео** · 27K просмотров | ⭐ ДА — long-form видео/лекции/коллабы (Enigma), нигде больше не живут |
| Telegram | `@ASRPtech` (анонсы), `@electronics_MD` (технический) | — | анонсы + инженерные апдейты |
| LinkedIn | 2 company pages (`ADVANCED SCIENTIFIC RESEARCH PROJECTS LLC`) + проектные группы | 50+ подп. | ⭐ ДА — B2B long-form, кейсы аутрича (Cortical Labs/NSWC/Stanford) |
| Facebook | `facebook.com/asrp.tech` («ASRP. AI technologies») | активен | кросс-пост |
| X (Twitter) | `@ASRPtech` | активен | анонсы |
| Instagram | `@asrp.media` | активен (login-gated) | кросс-пост |

**Выводы для памяти:**
- Ценность НЕ равномерна: **YouTube long-form (22 видео с 2018) и LinkedIn-посты — первичный контент**,
  остальное — авто-фан-аут (Vidrush/DOHOO-конвейер: 1 ассет → ≈11 единиц на ≈10 платформах) = деривативы.
  Архивировать первоисточники, НЕ деривативы.
- В память: (a) `channels.md` — канонический реестр всех хэндлов (конвенция: идентичность = концепт, не хэндл:
  `@asrp.tech`(TikTok)=`@ASRPtech`(YT/TG)); (b) архив LinkedIn-постов (→ `outreach-log/`);
  (c) метаданные YouTube-видео (титул/дата/URL/описание), сами видео — по ссылке, не байтами.
- Планируемые (ещё не запущены): каналы `asrp.drift`, `asrp.exchange`, `asrp.fashion`, `kapusta.money`,
  `body_food_system`, `inspira-x`; платформы Pinterest/Matador/VK. Реестр должен это отражать как roadmap.

**Верификация извне (веб-ресёрч 2026-07-07) + НОВЫЕ находки, которых нет во внутренней таблице:**
- **Medium — два аккаунта, разная ценность:**
  - `medium.com/@lorddenisbanchenko` (27 фолловеров, ~10 статей, спит с мая 2023) — ЗЕРКАЛА интервью
    asrp.media → дедуплицировать против сайта, канон = asrp.media.
  - `medium.com/@kapustinomm` (13 фолловеров, ~10 статей, АКТИВЕН до июня 2026) — ⭐ УНИКАЛЬНЫЕ инженерные
    write-ups (GFS build @ Theta EuroCon Hackathon Berlin 09.2025, Docling, voice AI, Google ADK) —
    первоисточник, нигде не зеркалится полностью.
- **Udemy:** `udemy.com/user/denis-banchenko` — 180 студентов, 2 курса, рейтинг 4.7 (35 отзывов) —
  внешняя платформа курсов (lucid dreaming, артефакты/амулеты) → слой courses/ должен ссылаться.
- **⭐ КНИГИ (новый класс контента):** изданные книги Дениса Банченко (таро/эзотерика) на Litres,
  Knigogid, LitPortal («Денис Юрьевич Банченко»). Связано с репо `TARO`. → добавить `books/`-полку
  в реестр (метаданные + ссылки; сами тексты — по правам).
- **if24.ru/person/denis-banchenko** — экспертный профиль, колонки на RU-инновационном портале (→ press).
- **Верифицировано:** LinkedIn company `asrptech` = 65 фолловеров, 8 сотрудников, St. Petersburg FL;
  TG `@asrpmedia` = 112 подп. (с 04.2023), `@asrptech` = 29 подп.; боты `arcanum12thbot` (OpenAI-интерпретация
  снов), `@ASRPROMOS`. asrp.media заявляет **100+ статей на 13 языках**. Лицензия СМИ Казахстана
  KZ20VPY00087939. GitHub org: 36 публичных репо, 5 фолловеров (UAP-study — 10★).
- **Мёртвые/не найдены:** asrp.art domain (connection refused), Wirebee (нулевой публичный след),
  вторая LinkedIn-компания (asrpmedia) не подтверждена.
- **Дедуп-правило для памяти:** уникальны GitHub + сайты + Medium Капустина + Udemy; Telegram/соцсети —
  в осн. ре-анонсы сайтов (хранить канон, не копии).

---

## 6c. GAP-АНАЛИЗ: знание без дома — что ещё собрать и какие репо создать

### A. Новые репозитории (сверх уже запланированных research-hub / press / science-documents / website-content)

| Репо | Слой | Что внутри | Источник данных |
|---|---|---|---|
| `asrp.grants` | restricted/ | Заявки на гранты/программы: **NCI 75N91025R00005**, DARPA BAA (регистрация+заявки), AstanaHub pitch, Tesla Business Program (аккредитация). Тексты заявок = переиспользуемое знание для будущих подач | головы команды + почта + порталы |
| `asrp.corporate-records` | restricted/ | Юрлица: Sunbiz FL (L17000209665, reinstatement 2025), KZ ТОО (BIN ***REMOVED***, налоговые/декларации с /transparency), UK reinstatement, медиа-лицензия KZ20VPY00087939, **4 US Copyright сертификата** (§4b), ROR 03v7hjb52 | asrp.tech/transparency + реестры + почта |
| `asrp.av-archive` | knowledge/ | Аудио/видео-первоисточники: **7 подкастов .wav** (about_ASRP/gms/gfs/arcanum12th/media/science — найдены в tech-backup!), интервью-видео (`gritsenko-banchenko.mp4`+), 22 YouTube-мастера (с 2018), видео событий (GFS hackathon). Байты → внешнее хранилище/`update=none`, в репо — манифест+метаданные | `asrp.tech-backup/media/` + YouTube + личные архивы |
| `asrp.books` | knowledge/ | Полка изданных книг: Litres/Knigogid (таро/эзотерика Банченко), таро-курс TXu002122428 (2018). Метаданные+обложки+тексты по правам | Litres + личные архивы |
| зеркала 7 Kazpatent-репо | restricted/patents/ | губернанс-перенос из `denisbanchenko` в org (§4b) | fork/transfer |
| (опц.) `asrp.brand` | knowledge/ | Брендбук (есть в `presentations/brand/`), логотипы, диаграммы. Альтернатива: оставить в мозге `materials/brand.md` | presentations + marketing repo |

### B. Действия по сбору (extraction, не репо) — приоритизировано
1. **СРОЧНО (link rot):** извлечь тексты mentions+статей из `asrp.tech-backup` `documents_content_*.json`
   (7.2 MB) — 4 из 10 упоминаний уже мертвы во внешнем интернете.
2. Достать подкасты/видео из `asrp.tech-backup/media/` → av-archive (единственная известная копия).
3. **Wayback-снапшоты всех живых сайтов СЕЙЧАС** (chronology, patents, team, patrons, collaborations) —
   защита от следующей волны rot; затем регулярно (cron).
4. LinkedIn: ручной экспорт постов и outreach-тредов (боты блокируются) → `outreach-log/`.
5. ResearchGate: ручной PDF-экспорт + периодические Wayback-снапшоты профилей (RG 403 ботам;
   статистика reads/citations меняется — снапшотить с датой).
6. YouTube: метаданные всех видео (yt-dlp --skip-download) + мастера, если есть локально.
7. Udemy: экспорт материалов 2 курсов (платформенный риск — контент на чужой платформе).
8. Официальные PDF: Sunbiz-выписки, US Copyright records (API работает), сертификаты.
9. Wikipedia-watch: секция «Алгоритм Банченко» в ru-wiki (COI-риск удаления) — снапшот + мониторинг.
10. БД журнала asrp.science: проверить реальное наполнение ДО построения пайплайна §5.4.

### C. Явно НЕ собирать в git / отдельное решение владельца
- **Персональные данные студентов** (EEG, генетика, КГР, дневники снов из бота/платформы) — GDPR/этика:
  в git НЕ класть; в memory-policy прописать явный запрет; хранение — только защищённые БД с указателем-манифестом.
- **Неопубликованные онкологические наблюдения** (pending IP, из marketing README) — только по явному
  решению владельца, только restricted.
- Секреты/токены/креды — стандартный запрет (уже в memory-policy шаблоне wirebee).

## 7. Что должна произвести Sonnet (ожидаемые артефакты) — ФАЗИРОВАННО

**Фаза 1 — «Мозг» (superproject, приоритет):**
1. Инициализировать `asrp.memory` по layout §2b: `index.md` (5-секционный, стиль wirebee), `llms.txt`,
   `AGENTS.md` (минимальный: схема frontmatter + Ingest/Query/Lint) + симлинк `CLAUDE.md`,
   `memory-policy.md` (лифт из wirebee: Belongs/NotBelongs/WritePattern/ConflictRule/TrustOrder),
   `_taxonomy.md` (типы = 16 типов сущностей графа §4c), `decisions/ADR-0001` (зачем память; по образцу wirebee).
2. `maps/` — MOC по 6 кластерам экосистемы (§1a) + `materials/`: `chronology.md` (спарсить с
   asrp.tech/chronology), `glossary.md` (seed §5.2), `channels.md` (§6b), `partnerships-registry.md` (7 партнёров §4a).
3. `scripts/` — генератор index/llms.txt из frontmatter + `.gitmodules`-walker (graceful degradation
   для restricted: «restricted / not fetched», не битые ссылки).

**Фаза 2 — Субмодули (`sources/`):**
4. Добавить субмодули из §3 через `git submodule add` с **относительными URL** (`../<repo>.git`).
   `update = none` для: приватных (restricted/, partnerships/) и тяжёлых (>100 MB, список §2b-git).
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

### НАСТОЯЩИЕ развилки для владельца (нужно решение):
1. **Тяжёлые study-репо** (2.4 GB Saccharomyces, 948 MB BloodPlasma): стаб-репо «abstract+pointer» vs
   `update=none`-субмодуль? (влияет на клон-профиль всей памяти).
2. **Патентные репо** под личным `denisbanchenko` (7 шт) — переносить/зеркалировать в org? (governance).
3. **Личная копия** `Kapustin2000/arcanum12th-documents` (213 MB, 2024) vs org (37 MB, 2026) — сверить, какая канон.
4. **Приоритет 1-й итерации:** какие из НОВЫХ репо (research-hub, press, science-documents, av-archive, books,
   grants, corporate-records, website-content) делаем сразу, а какие во 2-ю волну?
5. **research-хаб** — отдельный репо (текущее решение) vs слой внутри `asrp.memory`.
6. **PII студентов** (EEG/генетика/сны) и неопубликованные онко-наблюдения — подтвердить полный запрет в git.
7. **Имена/неймспейс** новых репо (точки в именах: `asrp.research-hub` vs `asrp-research-hub`).
8. **`asrp.science-documents`**: строить ли пайплайн извлечения журнала (БД тонкая — проверить наполнение сначала).

> 💡 Шаблон структуры: `wirebee-memory` — готовая per-partner «вторая память» (ADR + investigations +
> materials + work-log + memory-policy). Sonnet берёт её как ОБРАЗЕЦ (ADR-0001 = «second-memory-repository»).

> 💡 Шаблон структуры: `wirebee-memory` — уже готовая per-partner «вторая память» (ADR + investigations +
> materials + work-log + memory-policy.md). Sonnet должна взять её как ОБРАЗЕЦ при генерации README/структуры
> и `memory-policy` для `asrp.memory` (ADR-0001 там прямо называется «second-memory-repository»).

---

## П1. ПРИЛОЖЕНИЕ — верифицированные полные URL (рабочие данные для Sonnet)

### Mentions на asrp.media (шаблон: `https://asrp.media/{en,ru}/mentions/<uuid>`)
1. `bca4a48c-51db-4136-a1d7-9ed9f4593be8` — Экономика сновидений (10.06.2024)
2. `75137d67-dd08-47ea-a916-039fd322ed2d` — Синхронизация биоритмов мозга
3. `2cc80a0a-831d-46dd-a97e-28c43b7aefa8` — Как качество сна влияет на здоровье
4. `0e306fae-742d-4292-a1ad-67ff654cb5f8` — Инвестор: суть деятельности (01.10.2023, 1732 просм.)
5. `20820d89-6fe7-43a5-b1c5-952f8128658b` — Товары и услуги на рынке ОС
6. `f51c12c3-9425-49cb-8ee3-e6d2a034a5fa` — Два кейса неудачных поисков инвестиций
7. `45085cc0-a6ce-4d04-80ea-c61186f6cc22` — От пет-проекта до научного исследования
8. `22c8800c-cbd0-4fac-9f9d-aae4ad6f4a79` — 4 технологии будущего (03.09.2023, 1604 просм.)
9. `6b889aa4-a9dc-4bc5-b072-3aad8cc5f3f2` — Сон и код
10. `0718ed9c-212b-47bb-8be9-b8867bb10643` — Биржа

### Внешняя пресса (полные URL)
- tproger.ru/articles/son-i-kod-kak-yarkie-sny-vdohnovlyayut-programmistov
- tproger.ru/articles/ot-pet-proekta-do-nauchnogo-issledovaniya-put-k-nastoyashhej-innovacii
- tproger.ru/articles/tehnologii-budushhego-vzglyad-v-mir-innovacij
- tproger.ru/articles/otkrojte-dver-v-mir-snovidenij-iskusstvennyj-intellekt-osoznannye-snovideniya-i-novyj-rynok-vozmozhnostej (06.2023)
- tproger.ru/articles/vr-i-osoznannye-sny--trenirovki-olimpijcev-vo-sne (12.2024)
- tproger.ru/articles/pet-proekty--kotorye-vystrelyat-v-2024-godu--i-gde-iskat-idei (эксперт-вставка)
- astanahub.com/ru/blog/son-i-kod-kak-iarkie-sny-vdokhnovliaiut-programmistov
- astanahub.com/ru/blog/4-tekhnologii-budushchego-kotorye-izmeniat-mir
- samara.aif.ru/society/details/budushchee_za_snami_zachem_specsluzhby_mira_izuchayut_osoznannye_snovideniya (22.02.2022)
- samara.aif.ru/society/klyuchi_k_podsoznaniyu_chto_takoe_osoznannye_snovideniya_i_dlya_chego_oni_nuzhny (17.11.2021)
- samara.aif.ru/opinion/author/20271 (авторская страница Банченко: р. 1980, Таразский ГУ, МАИ,
  НПО Лавочкина, Байконур/РКК Энергия, SMP Robotics)
- samaraonline24.ru/russia/view/giperboliceskie-pola-i-piramidy-gizy-drevnie-civilizacii-mogli-vliat-na-vrema-i-prostranstvo (06.08.2025)
- habr.com/ru/articles/947040/ (17.09.2025) · EN: medium.com/@kapustinomm/my-first-ai-blockchain-hackathon-building-the-global-forecasting-system-at-theta-eurocon-in-aab842d63625
- medium.com/@lorddenisbanchenko/the-banchenko-market-cb3f6c4e5251
- ru.wikipedia.org/wiki/Осознанные_сновидения (секция про Алгоритм Банченко)

### Журнальные версии публикаций (живые, не заблокированы ботам)
- oatext.com/research-on-methods-of-inducing-lucid-dreaming-in-the-framework-of-banchenko-algorithm.php
- opastpublishers.com/open-access-articles/the-application-of-the-banchenkos-mnemonic-dream-synchronization-method-for-the-joint-synchronization-of-dream-elements-.pdf
- sciencexcel.com/articles/d2VnTZFYq129c4v6986meaiyeHwlfsN1syNRMxUR.pdf (Japan J. of Research, 14 авторов)
- qje.su/en/nauka/article/88774/view (Московский экономический журнал)
- OSF: osf.io/yq5wt · osf.io/mgpxn · osf.io/trbq5 · osf.io/3k7tn · osf.io/p9khu (проект) · osf.io/Jgt3h (prereg)
- RePEc: ideas.repec.org/p/osf/osfxxx/2wh6s.html · Academia.edu копия Banchenko-Market
- ORCID Банченко: 0000-0002-1286-2981

### Идентификаторы (сводно)
- Юрлица: FL Sunbiz L17000209665 · KZ BIN ***REMOVED*** · UK (reinstatement)
- ROR: 03v7hjb52 · Медиа-лицензия: KZ20VPY00087939 (21.02.2024)
- US Copyright: TXu002114560 (GFS, 2018) · TXu002116250 (BFS, 2018) · TXu002122428 (tarot, 2018) ·
  VAu001586295 (Bearer of Souls, 2026)
- Kazpatent: 2025/1095.1 (FBHFS) · 2025/0914.1/№399693 (Inspira-X) · 2025/1096.1 (GFS) · 2025/1097.1
  (Biophotonic) · 2025/0592.1+PCT 412362 (Axionetic) · 413554 (drift) — внешне не верифицируются до гранта
- Crossref-префикс ASRP: 10.66082 · Грант-заявка: NCI 75N91025R00005

## П2. СТАРТОВЫЙ СКЕЛЕТ «МОЗГА» — готовые шаблоны (фаза 1, copy-paste для Sonnet)

### Начальное дерево суперпроекта
```
asrp.memory/
├── CLAUDE.md                     # = @AGENTS.md + навигационный протокол (шаблон ниже)
├── AGENTS.md                     # кросс-инструментальная версия (канон)
├── llms.txt                      # генерится из index
├── index.md                      # генерится из frontmatter
├── memory-policy.md              # лифт из wirebee-memory (шаблон ниже)
├── _taxonomy.md                  # типы сущностей (= 16 типов графа) + namespaced-теги
├── SECOND_MEMORY_CONTEXT.md      # этот бриф (уже запушен)
├── maps/                         # MOC + entity-страницы (генерятся из asrp_kumu.json)
│   ├── home.md                   # MOC-of-MOCs
│   ├── clusters/{education,science,media,rnd,consciousness,commerce}.md
│   └── entities/<slug>.md
├── materials/
│   ├── identifiers.md            # seed = Приложение П1
│   ├── chronology.md             # спарсить asrp.tech/chronology
│   ├── glossary.md               # seed = §5.2
│   ├── channels.md               # §6b
│   └── partnerships-registry.md  # 7 партнёров §4a
├── decisions/ADR-0001-second-memory-repository.md
├── log.md                        # append-only журнал ingest/изменений
├── scripts/{gen-index,gen-llms,lint,submodule-walk}.*
├── .claude/
│   ├── skills/memory-nav/SKILL.md
│   ├── agents/kb-researcher.md
│   ├── hooks/ (SessionStart: git submodule status)
│   └── settings.json (allow: git submodule status/update --init sources/*)
└── sources/                      # субмодули (фаза 2), большинство update=none
```

### Шаблон `CLAUDE.md` (≤100 строк, карта а не территория)
```markdown
@AGENTS.md

# asrp.memory — вторая память ASRP
Это агрегатор знания холдинга: курируемый «мозг» (этот суперпроект) + субмодули контента в sources/.

## Навигация (протокол)
1. Любой вопрос о знании → СНАЧАЛА читай index.md (не грепай вслепую по дереву).
2. index.md → maps/clusters/<кластер>.md (MOC) → maps/entities/<сущность>.md.
3. Нужен bulk-контент → читай стаб источника в index; папка sources/<x> может быть ПУСТА.
   Пустая папка ≠ нет контента: `git submodule status`, затем
   `git submodule update --init --depth 1 sources/<x>` (предразрешено).
4. Внутри источника: Grep/Glob (для RU — стем-усечённые паттерны + EN-варианты).
5. Широкий/кросс-доменный вопрос → спавни kb-researcher субагентов, по одному на домен.

## Правила (Conflict Rule)
- Память НЕ канонична. Конфликт памяти с кодом/контрактами/сайтом → сначала проверь канон, потом обнови память.
- Trust order: живой источник (репо/сайт/реестр) > active docs > ADR > work-log/investigations > архив.
- Долговременные выводы → коммить в log.md/decisions/. Секреты/PII студентов — НИКОГДА (см. memory-policy).
- Реестры ключуй по внешним ID (DOI/патент/UUID), не по внутренним README — они сами ошибаются.
```

### Шаблон frontmatter (строгая малая схема; тип — из закрытого словаря)
```yaml
---
title: "..."            # человекочитаемый
title_ru: "..."         # билингвальная пара
type: publication|patent|project|person|partner|course|press|channel|event|
      legal-entity|funding-source|theory-anchor|concept|moc   # = типы графа §4c
lang: en|ru
source: "sources/.../file"  # ПРОВЕНАНС — обязателен для press/contracts/publications
ids: {doi: "", rg: "", patent: "", uuid: ""}   # стабильные foreign keys
cluster: education|science|media|rnd|consciousness|commerce
related: ["[[slug-a]]", "[[slug-b]]"]
status: verified|draft|external-unverified
updated: 2026-07-08
---
```

### Пример entity-страницы (генерится из графа + сшивает 3 поверхности)
```markdown
---
title: "Hyperbolic Field Blood Plasma Study"; type: project; cluster: rnd
ids: {patent: "KZ 2025/1095.1"}; related: ["[[fbhfs-patent]]","[[daat-crystal]]","[[cortical-labs]]"]
status: verified; updated: 2026-07-08
---
# Hyperbolic Field Blood Plasma Study
**Что:** исследование коагуляции плазмы под гиперболическим полем. Воспроизведено V. Ovseannicova.
**3 поверхности:** репо `sources/research-hub/studies/hyperbolic-blood-plasma/` (948 MB, update=none) ·
RG: в составе hyperbolic-кластера · дек `presentations/05_Blood_Plasma`.
**Связи:** научная база — [[fbhfs-patent]] (KZ 2025/1095.1) · продукты [[daat-crystal]] · аутрич [[cortical-labs]].
**Провенанс:** patent KZ 2025/1095.1 (репо denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent).
```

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
