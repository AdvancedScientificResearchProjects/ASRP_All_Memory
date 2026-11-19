---
title: "Ecosystem Relations Mapping — UAP Hub + Hyperbolic Agricultural (2026-07-13)"
title_ru: "Карта экосистемных связей — UAP-хаб + Hyperbolic Agricultural (2026-07-13)"
type: moc
lang: ru
status: verified
related: ["[[uap-reverse-engineering]]", "[[hyperbolic-agricultural]]", "[[fbhfs-patent]]", "[[garry-nolan]]", "[[cortical-labs]]", "[[ecp-2026-04-04-session]]", "[[jinr-dubna]]", "[[bob-lazar]]", "[[vadim-chernobrov]]", "[[temporal-desynchronization]]", "[[rnd]]"]
updated: 2026-07-13
---

# Ecosystem Relations Mapping — UAP Hub + Hyperbolic Agricultural, 2026-07-13

Investigation-слой (Trust Order: work-log/investigations, НЕ канон). Седьмой прогон в серии
map→adversarial-verify — расширяет coverage с 6/13 study-хабов до **8/13**. Метод и канон — те же,
что в [[2026-07-11-ecosystem-relations-mapping]]. Повествование живёт в `maps/clusters/rnd.md`
(решение владельца: канон — в памяти, хабы остаются источниками).

Покрытые хабы: **UAP_Reverse_Engineering_Study** (1518 файлов, 11 треков) и **Hyperbolic_Field_
Agricultural_Study** (146 файлов, RCT v8.3). Оба локально вычекучены; тяжёлые sibling'и
(blood-plasma/saccharomyces/daat-crystal/emitter/qtdsa/axionetic) — всё ещё не заимплечены, поэтому
их cross-связи заявлены только со стороны UAP/agricultural, не двусторонне.

---

## 1. UAP Reverse Engineering Hub (1518 файлов)

Самый крупный хаб экосистемы. Структурно — **11 треков**: (1) UAP-FRAG-001 artifact/ECP ·
(2) Bob Lazar archive · (3) Vadim Chernobrov archive · (4) Dubna/Element-115 · (5) OSINT/Intelligence ·
(6) People analysis (11 scientist deaths, FBI 2026-04-19) · (7) Corporate/Economic (EG&G→Amentum) ·
(8) Cross-archive synthesis · (9) UAP scientific publications corpus · (10) Gershtein archive ·
(11) PURSUE Declassification (225 records, Release 01+02).

### 🔴 Структурная — graph-слой делает нагрузки, которых нет в аналитическом корпусе

**U1 · FBHFS (KZ 2025/1095.1) как «научная база» UAP**
- Локация: `graph/build_blueprint.py:187-190` (description: *«scientific base for DAAT Crystal +
  ASRP.fashion + plasma study · cited as the anchor patent under which UAP-adjacent oncology framing
  connects»*) + `:360` (`C("pat-fbhfs", "pj-uap", "scientific base")`).
- **Главная правка верификации:** это заявление существует **только в graph-метаданных** —
  grep `FBHFS|fbhfs|1095` по `analysis/`, `reports/`, `experiments/`, `docs/` = 0 хитов нагрузочного
  характера. README:572 упоминает патент только как строку в портфеле (и имя там сокращено до
  «Fractal Biomedical System», без «Hyperbolic Field»). → связь **объявлена в графе, не развита в
  тексте** — маркировать как *declared, undeveloped*.

**U2 · Garry Nolan / Stanford как получатель core-hypothesis**
- Graph: `build_blueprint.py:215` (`p-nolan`), `:263` (`or-stanford`, «admin handoff via Dyan Dalton
  Feb 2026 · ECP/temporal-desync framing communicated as core UAP-adjacent oncology hypothesis»),
  `:455` (`C("or-stanford", "th-temporal", "communicated to Nolan as core hypothesis")`).
- **Правка верификации (precision-дефект серии):** grep `Nolan|Dalton` по всему аналитическому корпусу
  (`analysis/`, `reports/`, `experiments/`, `docs/`) = **0 хитов**. Единственный первоисточник —
  `bob-lazar-archive/analysis/per-interview/2018-2026_per_interview.md:271`, где Nolan упомянут как
  сторонний держатель bismuth/magnesium-сэмплов (внутри Lazar-корпуса, **не** как адресат ASRP-гипотезы).
  → заявление «communicated to Nolan as core hypothesis via Dalton» — **graph-metadata assertion без
  текстового backing'а в репо**. Связь реальна как *outreach-intent*, но не как *documented handoff*.

**U3 · Cortical Labs «active negotiations (2026-Q2)»**
- Graph: `build_blueprint.py:227` (`inst-cortical`), `:273` (`or-cortical`, «Cortical Labs is reviewing
  ASRP plasma research · 2026-Q2 active engagement · entry-point for Track-1 sibling-research
  validation»), `:453` (`C("or-cortical", "pj-plasma", "engaged-with")`).
- **Правка:** та же картина — `inst-cortical`/`or-cortical` **не появляются** ни в одном аналитическом
  `.md`; связь привязана к plasma-study (sibling, не к UAP-FRAG-001 напрямую). Это **outreach-заявление
  в графе**, не подтверждённое аналитическим корпусом UAP-репо.

### Подтверждено без правок (субстанция в самом корпусе)

**U4 · Element-115 / Moscovium как кросс-архивный мост** — CONFIRMED структурная, много-трековая.
`analysis/cross-archive-synthesis.md:15-17` дословно разделяет Lazar'овский «stable-115 fuel» (Track 2,
58 файлов в bob-lazar-archive) от реального синтеза JINR+LLNL 2003 → Moscovium 2016 (Track 4, 29 файлов).
Распространяется в chernobrov (45), gershtein (32), war-gov (36), corporate-economic (14) — **центральный
нарративный мост хаба**, явно самоконтролируемый (Lazar = failed-validation, Dubna = positive control).

**U5 · ECP-2026-04-04 session = Track 1** — CONFIRMED. `analysis/ecp_validation_report.md:20`,
`analysis/cross_comparison.md:2`, три именованных percipient-репорта под `reports/percipient_reports/
ECP-2026-04-04-{001-vladislav,002-ekaterina,003-tatyana}.md`, `experiments/protocol_ecp.md`,
graph-узел `ev-ecp`. Хаб **честно флагует** compromised blinding у 2 из 3 перципиентов как «textbook
error mode #3» (`osint-intelligence-analysis/analysis/uap-application.md:98`) — та же находка, что в
`maps/entities/ecp-2026-04-04-session.md`.

### Понижено верификацией

**U6 · Theory-anchors (temporal-desync, T₊/T₀/T₋, 3D-time DOI 10.1142/S2424942425500045)** —
graph-only (`build_blueprint.py:193-201`, `:279-283`, wired `th-temporal → pj-uap` «framing for»).
**Правка:** в аналитическом корпусе эти концепции **не развиваются**; «three-dimensional time» в
chernobrov-материале — независимый Bartini-6D framework, не ASRP-формализм. H-field: 0 хитов (одно
попадание — substring «ETH-field» в PURSUE-транскрипте, false positive).

### Отказы — подтверждены чисто

**U7 · Pavlov (физик, Finsler/H-field)** — REJECTION CONFIRMED. Все 50 «Pavlov»-хитов — это
(а) физиолог **Иван Павлов** как datum о биологическом замедлении времени у Chernobrov
(`chernobrov-archive/analysis/books/B-VBCH10_vremya_bessmertie_chelovek.md:417`), (б) топоним
Pavlovo-Posad, (в) экспедиционный со-исследователь A. Pavlov, (г) отчества. **Pavlov-теоретик
(Finsler/H-field) отсутствует в UAP-репо.** Это расходится с platform-хабом (где Pavlov — внешний
теоретический авторитет, см. R4 в [[2026-07-11-hyperbolic-platform-ecosystem-relations]]) →
**теория Павлова локальна для platform, не распространяется в UAP**.

**U8 · Inspira-X** — REJECTION CONFIRMED. 0 хитов «Inspira-X/InspiraX»; «inspiration» — обычное слово.

**U9 · ASRP.drift, Kapusta, GMS** — passing (1 портфельная строка каждая в README:574/388; «GMS» в
war-gov-транскрипте = case-code 1996, не ASRP-сущность).

### Сквозной паттерн UAP-хаба

**Graph-слой (`graph/build_blueprint.py`, `graph/uap_kumu.json`) опережает аналитический корпус.**
Все три нагрузочные экосистемные связи (FBHFS=base, Nolan=core-hypothesis recipient, Cortical=active
negotiations) объявлены в графе, но не развиты в `.md`-аналитике. `analysis/cross-archive-synthesis.md`
**явно самоограничивается** четырьмя sibling-архивами внутри репо (Lazar↔Chernobrov↔Dubna↔PURSUE↔Gershtein)
и прямо говорит: *«Cross-archive integration is navigational, not evidentiary»* (`:81`), *«does not claim
that Lazar, Chernobrov, and the JINR interviewee collaborated»* (`:195`). Это **добросовестная позиция**,
но она не покрывает graph-заявления → investigate-later: сверить graph-description с backing'ом в репо.

---

## 2. Hyperbolic Field Agricultural Study (146 файлов)

RCT v8.3: 13 групп × 6 культур × 8 субстратов (вкл. JSC Mars-1, LMS-1) × каналы 17/19/21 + ch14
мутагенный. Хаб узловой по FBHFS-патенту.

### 🔴 Структурная — FBHFS-конфликт подтверждён В ТРЕТИЙ раз

**A1 · FBHFS (KZ 2025/1095.1) exam-status — однозначный «Substantive Exam» в README:33**
- `README.md:33` (quick-nav): `| ... | KZ 2025/1095.1 | Substantive Exam / Экспертиза по существу |` —
  **без хеджа, без «TO VERIFY»**.
- **Verify (третья независимая сверка):** из 9 упоминаний патента в репо **только одно** (`README.md:33`)
  присваивает статус; остальные 8 — boilerplate-footers в отчётах + строка портфеля (`README.md:285`,
  имя сокращено до «Fractal Biomedical System»). Конфликт с platform-хабом («TO VERIFY») держится
  **третий прогон подряд** (map → verify-platform → verify-agricultural). → **наивысший приоритет для
  сверки с Kazpatent напрямую**, как уже отмечено в [[rnd]] TO-VERIFY и двух предыдущих investigation.

### 🟠 Понижено верификацией — новый canon-дефект (не замеченный ранее)

**A2 · «Количественных измерений нет» — верно для README/data, ЛОЖНО для reports/**
- `README.md:53`: *«No quantitative measurements exist (no germination counts, T50, heights, biomass,
  or scale bar)»*. `data/README.md:93` повторяет.
- **Но** `reports/2026-07-03_pattern-embedding-analysis/report_en.md` содержит предварительные числа:
  `:42` — `Embeddings → class (LogReg) | 0.921 | 0.001` (balanced accuracy 92.1%, permutation-p=0.001);
  `:55` — nuclear area fraction +55%; `:57` — structure-tensor coherence δ=0.52 (large effect). Все с
  explicit-хеджем «Preliminary signal — non-confirmatory» (`:8`, `:106`) из-за pseudoreplication.
- **Канон-дефект:** `maps/clusters/rnd.md:36-37` описывает agricultural как «пока протокол-complete/
  наблюдательно, количественных измерений нет» — это **верно для README-слоя, но недоописывает reports-слой**.
  Investigate-later: уточнить формулировку в `rnd.md` → «README/data: 0 quantitative; reports/: preliminary
  non-confirmatory numbers (classifier 92.1%/p=0.001, effect-sizes), не влиты в README-резюме».

### Подтверждено без правок

**A3 · FBHFS-патент = несущая связка семейства** — портфельная таблица `README.md:283-289` перечисляет
4 ASRP-патента (FBHFS, ASRP.art, GFS, ASRP.drift) как sibling'ов. Подтверждает `rnd.md:30-31`.

**A4 · Команда = экосистемные entity** — `README.md:218-228`: **Banchenko** (Program Director,
methodology author), **Kapustin** (CTO/AI&IT), **Zmiienko** (Chief AI Engineer), **Ovsyannikova Valeria**
(Director Biomedical Research, «Author of experimental program & methodology»), **Savelyev Ivan**
(Science Director/ASRP.science editor). Все пять — entity в `maps/entities/`.

**A5 · Chirkova = cross-study мост к blood-plasma** — `README.md:226`: *«Olesya Chirkova — Consultant —
Blood plasma methodology / Методология плазмы крови»* + collaborator SASU Point Rouge (France).
Agricultural формально несёт blood-plasma-консультанта в ростере — **явная cross-study связь**, даже
при том, что blood-plasma-hub ещё не заимплечен локально.

### Тематические

**A6 · Space agriculture (Mars/Moon regolith)** — distinctive scope. `README.md:41,82,126-127`:
симулянты JSC Mars-1, LMS-1; цель G4 «>80% in regolith». Historical-context table (`README.md:248-256`)
цитирует NASA Veggie, APH, Chang'e-4 («First plant on Moon»), Lunar Palace 1, MELiSSA, EDEN-ISS, BIOS-3.
**Самый дифференцированный claim хаба** vs. siblings.

**A7 · Channel taxonomy (17/19/21 + ch14 mutagenic)** — experimental backbone. Определяется **только
в README + data/README**, не в `protocols/` (там единственный файл — exp29-setup note, 0 channel-hits).
`README.md:110-114` даёт единственный channel-level gloss: ch14 = mutagenesis (gamma-analog). **Физических
определений 17/19/21 нет** — каналы как opaque-метки. Cross-reference к platform `channel-19-21-taxonomy`
**не подтверждён явно** в репо (нет citation/link/shared-ID) — investigate-later: сверить, та ли это
таксономия, что в platform-study.

### Понижено верификацией

**A8 · «Crystal» treatment-arm ≠ DAAT Crystal (подтверждённая неоднозначность)** — `README.md:29,98`
описывают «Crystal Treatment / Обработка кристаллами» как generic passive-field режим (валидация
кристаллов). DAAT Crystal фигурирует **только** в sibling-таблице `README.md:271` (Hyperbolic Field
DAAT Crystal Study). Репо **не утверждает**, что treatment-кристалл = DAAT Crystal device. →
investigate-later: уточнить у владельца, использует ли crystal-arm именно DAAT Crystal.

**A9 · Pavlov / Nolan / Stanford / Cortical Labs** — REJECTION CONFIRMED. 0 хитов всех четырёх в
146 файлах. Теоретическая база H-field приписана **внутренней команде** (Ovsyannikova + Banchenko,
`README.md:220,225` — «hyperbolic field physics»), не внешнему теоретику.

---

## Сквозные паттерны (по 2 новым хабам + вся серия из 8)

1. **FBHFS-конфликт = самая стойкая находка серии.** Подтверждён **трижды** (map в platform-investigation,
   verify-platform, verify-agricultural) — один и тот же номер патента, agricultural README:33 без хеджа
   «Substantive Exam» vs platform «TO VERIFY». **Приоритет 1** для разрешения через Kazpatent.

2. **Новый canon-дефект (A2):** `rnd.md:36-37` недоописывает agricultural — README говорит «0 quantitative»,
   но reports/ уже содержит preliminary-числа. Карта отстаёт от репо на один слой. Исправимо локально
   (правка формулировки в `rnd.md`), не требует внешней сверки.

3. **UAP graph-слой опережает аналитический корпус** (U1/U2/U3) — масштабнее, чем виделось у прежних
   хабов. Три нагрузочные связи (FBHFS, Nolan-handoff, Cortical-negotiations) объявлены в
   `build_blueprint.py`/`uap_kumu.json`, но **0 backing'а** в `analysis/`. Это не фабрикация (graph —
   легитимный слой UAP-репо), но **declared-vs-developed gap**, который канон должен маркировать.

4. **Pavlov-теоретик локален для platform.** Ранее investigation (R4 platform) описывал Pavlov как
   «внешний теоретический авторитет 10+ упоминаний». Verify-UAP показывает: **0 хитов физика-Павлова** в
   крупнейшем хабе экосистемы (1518 файлов) — только физиолог Иван Павлов + топонимы. → теория Павлова
   не распространяется за пределы platform-study.

5. **Element-115 = модельный кросс-архивный мост.** UAP-хаб самоконтролируемо разделяет Lazar-lore
   (stable-115, failed-validation) от Dubna-синтеза (real, positive-control) — **лучший пример
   «navigational, not evidentiary»-дисциплины** во всей экосистеме. Достойная референс-модель для
   других кросс-нарративов.

6. **Coverage после этого прогона: 8/13 study-хабов.** Остались: blood-plasma, saccharomyces,
   daat-crystal, emitter-programs, qtdsa, axionetic-art — все 6 submodule'й **не заимплечены локально**.
   Их cross-связи сейчас видны только односторонне (со стороны UAP/agricultural/platform), что
   ограничивает adversarial-verify (невозможно проверить «говорит ли plasma про agricultural»).

## Следующие шаги (на решение владельца)

- **Приоритет 1 — внешняя сверка:** FBHFS KZ 2025/1095.1 exam-status в Kazpatent (третья защита
  конфликта; неканонично до сверки).
- **Приоритет 2 — локальная правка канона:** уточнить `rnd.md:36-37` (A2: quantitative в reports vs
  README disclaimer) + добавить declared-vs-developed caveat для UAP graph-assertions (U1/U2/U3).
- **Приоритет 3 — поднять 6 пустых submodule'й** (`--checkout`) и провести двусторонний verify для
  blood-plasma ↔ agricultural (Chirkova cross-link уже заявлен односторонне, A5).
- **Дальше:** разрешить, переносить ли выверенный контент серии (7 investigations) в `analysis/
  ecosystem-relations.md` каждого хаба — отдельное решение, в этой задаче не выполняется (канон живёт
  в memory, по выбору владельца).
