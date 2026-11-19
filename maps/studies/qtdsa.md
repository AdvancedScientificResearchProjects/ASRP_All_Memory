---
title: "Study dossier — QTDSA — Quantum-Grade Time Deviation Sensor Array / Массив сенсоров отклонения времени квантового класса"
title_ru: "Досье исследования — QTDSA — Quantum-Grade Time Deviation Sensor Array / Массив сенсоров отклонения времени квантового класса"
type: moc
lang: ru
source: "sources/research-hub/studies/qtdsa/README.md"
related: ["[[qtdsa]]"]
status: draft
updated: 2026-11-19
---
# QTDSA — Quantum-Grade Time Deviation Sensor Array / Массив сенсоров отклонения времени квантового класса

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/blob/main/guide/EVIDENCE.md) (в репо есть только `guide/EVIDENCE.md`; OPEN и FIGURES пока нет)

> История и смысл: [qtdsa](../stories/qtdsa.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть

QTDSA — это концепция аппаратно-программной (hardware/firmware/software) многоканальной системы, которая определяет отклонение времени косвенно: через измерение нестабильности фазы и частоты в массиве разнородных независимых осцилляторов (кварц, TCXO, OCXO, экспериментальные MCU-часы) с компенсацией задержек кабелей, аппаратуры и связи (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:56`–`60`).
Репозиторий прямо заявляет, что находится на стадии концепции: оборудование не построено, прошивка не написана, данные не собраны; документ — проектное ТЗ, а не результат (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:62`–`66`).
Ключевой принцип: система измеряет не время, а фазу, частоту и их флуктуации; «это не часы — это детектор нестабильности» (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:68`–`71`).
**Репозиторий состоит из одного файла `README.md` (409 строк);** других файлов нет, что README утверждает сам (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:230`–`232`) и что подтверждается содержимым клона (в рабочем каталоге только `README.md`).
Зачем нужна система (какую научную гипотезу проверять) — в README не сказано.

## Статус и хронология

- Бейдж статуса: «Concept / Design Stage» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:11`.
- «Status: concept / design stage… no hardware has been built, no firmware written, and no measurement data collected yet» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:62`–`64`.
- Итоговая строка статуса (повтор того же) и дата «Last Updated: July 2026» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:396`–`399`.
- ТЗ: «Defined, no hardware built yet» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:40`.
- Структура репозитория: «Planned, not yet created» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:41`.
- Дорожная карта: «4 phases, none started» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:42`; «None of these phases have started yet» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:223`.
- Команда: «Not yet published»; таблица из одной строки TBD; оставлено владельцу, «а не выдумано» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:44`, `:307`–`308`, `:314`.
- Патент: «No patent filing yet» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:46`, `:333`.
- Версионных тегов, номеров протоколов, пре-регистрации (OSF и т. п.) в README нет.
- Кто ведёт проект — не указано; организация: ТОО «Перспективные Научно-Исследовательские Разработки» / Advanced Scientific Research Projects LLP, Казахстан — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:387`–`388`.

## Дизайн и протокол

Это спецификация прибора, а не протокол исследования: групп, выборки (n), ослепления и конечных точек нет. Ниже — параметры из ТЗ (все — **план**).

- Архитектура из 5 слоёв: Sensor Layer, Measurement Core, Reference System, Delay Compensation, Software & UI — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:106`–`110`.
- Датчики: кварцевые резонаторы 32 кГц – 50 МГц, TCXO, OCXO, MCU-часы (экспериментально) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:116`–`119`. MCU — не точный источник времени, только вспомогательный канал — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:121`.
- Топология: минимум 8 каналов, цель 16–64, поддержка распределённых датчиков — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:126`–`128`.
- Измерительное ядро: FPGA (обязательно), TDC (Time-to-Digital Converter), разрешение ≤ 10–50 пс, синхронная многоканальная обработка — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:132`–`135`.
- Эталон: GPSDO, рубидиевый стандарт, OCXO как резерв — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:139`–`141`.
- Модель компенсации задержек: `T_corrected = T_measured − T_cable − T_hw − T_comm` — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:148`. Источники задержек: кабели, разъёмы, латентность FPGA, связь — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:153`–`156`.
- Связь: USB-C, Ethernet; Wi-Fi/Bluetooth — только для интерфейса — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:160`–`162`.
- ПО: графики фазы, частотный дрейф, сравнение каналов, запись данных — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:168`–`171`.
- Метрики: Δf/f, Δφ(t), девиация Аллана σ_y(τ) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:175`–`177`.
- Интерфейс: научный стиль, overlay-графики, масштаб до наносекунд, тёмная тема — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:181`–`184`.
- Учитываемые внешние факторы: температура, вибрации, электромагнитные поля — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:188`–`190`.
- Режимы эксперимента: Differential, Reference, Distributed — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:194`–`196`.
- Аппаратные блоки: платы датчиков, ядро FPGA, эталонный модуль, система питания — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:200`–`203`.
- Дорожная карта: фаза 1 — 4–8 каналов; фаза 2 — 16+ каналов и компенсация задержек; фаза 3 — распределённая система; фаза 4 — интеграция атомных часов — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:218`–`221`.
- Референсный шаблон задачи «Implement Multi-Channel Time Deviation Measurement Core»: ≥ 8 каналов, фазовое разрешение ≤ 50 пс, синхронный сбор, интеграция с эталоном; задачи — TDC-модуль, фазовый компаратор, калибровка, валидация на идентичном входном сигнале — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:268`–`284`.

## Данные и артефакты

- Существует: только `README.md` — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:230`–`231` («`git ls-tree -r --name-only HEAD` returns only `README.md`»).
- Не существует (помечено как планируемое): `metadata.yaml`; `hardware/` (sensor_boards, fpga_core, reference_clock); `firmware/` (fpga, mcu); `software/` (backend, ui); `docs/` (architecture.md, calibration.md, experiments.md) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:240`–`261`.
- Планируемое имя корня репозитория: `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/` — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:240`.
- Наборов данных, схем, прошивок, кода, отчётов, фото — нет.
- Классификация данных (4 уровня PUBLIC/RESEARCH/RESTRICTED/INTERNAL) описана как стандартная — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:324`–`327`; применять её пока не к чему.

## Результаты — как заявлено в репозитории

- Результатов нет. «Nothing below should be read as a validated result» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:64`–`66`.
- Разрешение ≤ 10–50 пс — **план** (целевая характеристика ТЗ, не измерение) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:134`.
- 8 / 16–64 канала — **план** — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:126`–`127`.
- Все четыре фазы дорожной карты — **план**, не начаты — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:223`.
- «Это не часы — это детектор нестабильности» — **интерпретация** (позиционирование концепции) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:71`.
- Измеренных и предварительных значений в репозитории нет ни одного.

## Ограничения и оговорки

Заявленные самим репозиторием:
- Кварц ≠ абсолютное время; MCU ≠ прецизионный источник времени; беспроводная связь ≠ точные измерения — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:207`–`208`.
- Оборудование, прошивка и данные отсутствуют — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:62`–`64`.
- Патентной основы нет и она не заявляется — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:333`–`336`.
- Список патентов ASRP приведён «только для контекста экосистемы» — ни один не является IP-основой QTDSA — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:369`–`370`.
- Состав команды не опубликован — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:307`.

Замечания по тексту (внутренние несоответствия и пробелы):
- Название содержит «Quantum-Grade», но в спецификации нет ни одного квантового элемента, кроме рубидиевого эталона (`:140`) и «интеграции атомных часов» в фазе 4 (`:221`); сам термин «quantum-grade» в тексте не определён.
- Фаза 1 дорожной карты допускает 4–8 каналов (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:218`), тогда как топология задаёт минимум 8 каналов (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:126`).
- Разрешение в ТЗ «≤ 10–50 ps» (`:134`), в шаблоне задачи — «≤ 50 ps» (`:276`).
- «PATENT CONNECTION» называет работу «study… exploratory» (`:333`), хотя исследовательского протокола нет — только ТЗ прибора.
- Раздел «Research Team» присутствует в навигации как «Contributors», но пуст (`:314`).
- Блок «Investment inquiries: pending» — плейсхолдер (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:29`).

## Связи с экосистемой ASRP

- [[asrp-too-pnir-kazakhstan]] — организация в контактном блоке README (владение ИС не заявлено) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:387`.
- [[hyperbolic-agricultural]] — указан как смежный репозиторий (не зависимость) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:356`.
- [[hyperbolic-blood-plasma]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:357`.
- [[hyperbolic-saccharomyces]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:358`.
- [[asrp-art]] — смежный репозиторий (Axionetic) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:359`.
- [[uap-reverse-engineering]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:360`.
- PLFM RADAR — смежный репозиторий (сущности в памяти нет) — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:361`.
- [[fbhfs-patent]] — **НЕ является** IP-основой QTDSA; перечислен только для контекста — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:369`–`370`, `:376`.
- [[axionetic-patent]], [[drift-patent]], [[gfs-patent]] — то же: контекст, не основа — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:377`–`379`.
- [[kazpatent]] — QTDSA «не привязана ни к одной из существующих патентных заявок ASRP (Kazpatent)» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:334`–`335`.
- [[patrons]] — блок «Support our work», 7 уровней меценатства — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:25`.
- [[temporal-desynchronization]], [[three-dimensional-time]], [[vadim-chernobrov]] — **связи в репозитории нет**: ни гипотеза темпоральной десинхронизации, ни T₊/T₀/T₋, ни гиперболическое поле как объект измерения в README не упоминаются. README, наоборот, противопоставляет QTDSA исследованиям «Hyperbolic Field / consciousness-cluster» — `sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:334`.
- Люди: никто не назван.

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`0b2bdfdd`. Префикс `S/` = `sources/research-hub/studies/qtdsa/`. Входные данные: `materials/harvest/deep/qtdsa.json` (не канон).

QTDSA is a concept-stage technical specification for a multi-channel system that measures oscillator phase and frequency instability to infer time deviation. The repository currently contains only a README; no hardware, firmware, or measurement data exist and no results are claimed. Channel counts and resolution figures are design targets, not measurements.

### Доказано (есть в репозитории)

- The repository tracks exactly one file, README.md; no code, data, hardware or firmware files exist in HEAD (`S/archive/README_2026-11-19_pre-showcase.md:230`)
- The document itself states that no hardware has been built, no firmware written and no measurement data collected (`S/archive/README_2026-11-19_pre-showcase.md:63`)
- The repository title and name use the term Quantum-Grade (the term is not defined in the text) (`S/archive/README_2026-11-19_pre-showcase.md:1`)
- No QTDSA-specific patent filing or number is stated; the README disclaims any patent basis (`S/archive/README_2026-11-19_pre-showcase.md:333`)
- The document describes the measurement principle as phase and frequency instability, not direct time measurement (a description of the concept, not a result) (`S/archive/README_2026-11-19_pre-showcase.md:68`)

### Заявлено, но не доказано

- Minimum topology of 8 channels; target 16-64 channels (design target, no hardware) (`S/archive/README_2026-11-19_pre-showcase.md:126`)
- Measurement resolution of 10-50 ps (target characteristic, no measurement in repo) (`S/archive/README_2026-11-19_pre-showcase.md:134`)
- MCU-based clocks are experimental and only an auxiliary channel (stated limitation, not tested) (`S/archive/README_2026-11-19_pre-showcase.md:121`)
- Delay-compensation model T_corrected = T_measured - T_cable - T_hw - T_comm (a formula in the spec, not validated) (`S/archive/README_2026-11-19_pre-showcase.md:148`)
- Four-phase roadmap, the last phase being atomic clock integration (plan only) (`S/archive/README_2026-11-19_pre-showcase.md:221`)
- Positioning: the system is a detector of instability, not a clock (interpretation) (`S/archive/README_2026-11-19_pre-showcase.md:71`)
- Issue template requires phase resolution of 50 ps or better (requirement, not result) (`S/archive/README_2026-11-19_pre-showcase.md:276`)

### Статус сейчас

- Self-declared status: concept / design stage; no hardware, firmware or data (`S/archive/README_2026-11-19_pre-showcase.md:398`)
- Roadmap: none of the four phases has started (`S/archive/README_2026-11-19_pre-showcase.md:223`)
- Planned repository layout (hardware/firmware/software/docs) is not yet created (`S/archive/README_2026-11-19_pre-showcase.md:232`)
- Research team not published; roster is TBD (`S/archive/README_2026-11-19_pre-showcase.md:307`)
- Last-updated date stated in the README is July 2026 (`S/archive/README_2026-11-19_pre-showcase.md:396`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[hyperbolic-field-platform]] — упоминает: explicit contrast: no link to the hyperbolic-field cluster (`S/archive/README_2026-11-19_pre-showcase.md:334`: «unlike the Hyperbolic Field / consciousness-cluster studies, does not tie to»)
- [[asrp-tech]] — упоминает: organization website in contact table (`S/archive/README_2026-11-19_pre-showcase.md:389`: «**Website / Веб-сайт** | [asrp.tech](https://asrp.tech)»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** Git history (.git) was not analysed; first-commit date and authorship are not established → **В репозитории:** git log --all shows 4 commits on main: 2026-04-18 'Initial commit' and 'Revise README' by Lord Denis Banchenko (memory denis-banchenko); 2026-07-18 'docs: align README to house template' and merge of PR #1 (fix/template-alignment) by Mykhailo Kapustin. Only main and origin/main exist. (`S/archive/README_2026-11-19_pre-showcase.md:1`) → **Поправка:** Add a history section to maps/studies/qtdsa.md (dates, the two authors, PR #1); link both person entity pages
- **Было:** Naming: aliases list only 'QTDSA; Quantum-Grade Time Deviation Sensor Array' → **В репозитории:** Pre-2026-07 README title was 'QTDSA — Quantum Time Deviation Sensor Array' (no 'Grade') and the README planned repo name 'qtdsa-quantum-time-deviation-sensor-array' (removed in commit 5dff834) (`S/archive/README_2026-11-19_pre-showcase.md:1`) → **Поправка:** Add the old title and old planned repo name to materials/aliases.md (line 128) so searches resolve
- **Было:** Ecosystem ties: sibling repos listed; PLFM RADAR is a sibling (no entity page); memory treats external forks as not ASRP-owned (maps/clusters/rnd.md:297, materials/repositories.md:365 'форк чужого open-source') → **В репозитории:** README lists 'PLFM RADAR' under 'Related Research Repositories' with a link into the AdvancedScientificResearchProjects organization (`S/archive/README_2026-11-19_pre-showcase.md:361`) → **Поправка:** State in the dossier that the repo presents PLFM_RADAR as an ecosystem repo while memory classes it as an external fork; do not add it as an ASRP study
- **Было:** Patent-link section (maps/studies/qtdsa.md) states no QTDSA patent, and the dossier does not check the ecosystem patent IDs → **В репозитории:** Ecosystem table gives ASRP.art as 'KZ 2025/0592.1 + PCT' and ASRP.drift as 'KZ 413554'; memory identifiers say PCT/KZ2026/000010 was deemed withdrawn 2026-05-12 (materials/identifiers.md:183) and 413554 is the incoming number of registration 2026/0347.1 (materials/identifiers.md:64, 184) (`S/archive/README_2026-11-19_pre-showcase.md:377`) → **Поправка:** Record in dossier that the repo's ID column is stale; keep canonical memory IDs (conflict rule: repo is lower trust than the registry)
- **Было:** Registry says qtdsa has no entity slug ('в entities.tsv слага qtdsa нет'; repositories.md:152 'сущности нет'; relations-ledger.md:1103 'no entity page') → **В репозитории:** Not a repo fact; memory now has maps/entities/qtdsa.md (created 2026-11-19) and no entities.tsv exists under materials/ (`S/archive/README_2026-11-19_pre-showcase.md:1`) → **Поправка:** Update materials/repositories.md:152 and the dossier line 112 to point at maps/entities/qtdsa.md; drop the entities.tsv reference
- **Было:** Cites maps/clusters/rnd.md:80-81 for the 'submodule пуст' and 'биохрональная' statements, and rnd.md:80 for family placement → **В репозитории:** The README has no 'biochronal' wording and disclaims the hyperbolic family (archive/README_2026-11-19_pre-showcase.md:334); memory has already corrected this in rnd.md:144-145, so the dossier citations point at stale lines (`S/archive/README_2026-11-19_pre-showcase.md:334`) → **Поправка:** Update the dossier citations to rnd.md:144-145 and drop the stale 'submodule пуст' framing (repo now has 1 README)


## Расхождения с памятью

- Память: «qtdsa (future entity; биохрональная сенсорная линия; ⚠️ submodule пуст — 1 файл `.git`, 0 контента; «biochronal sensor line» unverifiable без репо-контента)» (`maps/clusters/rnd.md:80`–`81`). Репозиторий: контент теперь есть — один `README.md` на 409 строк с ТЗ (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:230`). Формулировка «submodule пуст» устарела; точнее — «только README, без аппаратуры, прошивки и данных».
- Память: «биохрональная сенсорная линия». Репозиторий: слов «biochronal / биохрональный» нет; объект описан как метрологический — «hardware/metrology concept» (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:333`–`334`), детектор нестабильности осцилляторов (`:71`). Биологических сенсоров в ТЗ нет.
- Память: «qtdsa — пустой stub» (`maps/clusters/rnd.md:233`). Репозиторий: стаб по содержанию работ (0 артефактов), но не пустой по тексту.
- Память помещает qtdsa в раздел «Hardware» рядом с hiperbolic-generator и в семейство гиперболической платформы (`maps/clusters/rnd.md:80`). Репозиторий: «unlike the Hyperbolic Field / consciousness-cluster studies, does not tie to any existing ASRP Kazpatent filing» (`sources/research-hub/studies/qtdsa/archive/README_2026-11-19_pre-showcase.md:334`–`335`) — т. е. связи с FBHFS и гиперболическим полем нет.
- `maps/clusters/science.md:41` называет qtdsa «future entity… без отдельной страницы» — это остаётся верным; сущность теперь есть: [[qtdsa]] (`maps/entities/qtdsa.md`, создана 2026-11-19; `entities.tsv` в `materials/` не существует).
- В `maps/overview.md`, `maps/publication-lineage.md`, `materials/identifiers.md`, `materials/claims-ledger.md` QTDSA не упоминается (поиск по `qtdsa` — 0 совпадений в этих файлах); репозиторий не даёт для них внешних ID — патента, DOI, OSF у проекта нет.

## Открытые вопросы

- Какую научную задачу ASRP решает QTDSA: зачем измерять «отклонение времени» и что считается аномалией?
- Связан ли проект с гипотезой темпоральной десинхронизации или с эмиттерами гиперболического поля — README этого не говорит.
- Кто автор ТЗ и кто отвечает за проект?
- Что означает «Quantum-Grade» в названии?
- Есть ли бюджет, сроки, выбранная элементная база (модель FPGA, тип TDC)?
- Как будет валидироваться заявленное разрешение ≤ 10–50 пс и какова целевая девиация Аллана?
- Существует ли другой репозиторий с аппаратной частью (например, под планируемым именем `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA`)?

## Что не прочитано

- Нечего пропускать: единственный файл `README.md` прочитан целиком (409 строк, EN и RU параллельно).
- Каталог `.git` (история коммитов) не анализировался — запрещены изменения git-состояния, и история не входит в текст исследования; даты первого коммита и авторство поэтому не установлены.
- GitHub-страница репозитория, Issues и внешние ссылки не открывались (сеть запрещена).
