# Архитектура: мозг≠материалы, связи, навигация ИИ, git, MCP

> Часть брифа ASRP Second Memory. Индекс: [context/README.md](README.md).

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
