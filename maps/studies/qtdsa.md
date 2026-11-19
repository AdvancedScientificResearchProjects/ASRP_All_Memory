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

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

## Суть

QTDSA — это концепция аппаратно-программной (hardware/firmware/software) многоканальной системы, которая определяет отклонение времени косвенно: через измерение нестабильности фазы и частоты в массиве разнородных независимых осцилляторов (кварц, TCXO, OCXO, экспериментальные MCU-часы) с компенсацией задержек кабелей, аппаратуры и связи (`sources/research-hub/studies/qtdsa/README.md:56`–`60`).
Репозиторий прямо заявляет, что находится на стадии концепции: оборудование не построено, прошивка не написана, данные не собраны; документ — проектное ТЗ, а не результат (`sources/research-hub/studies/qtdsa/README.md:62`–`66`).
Ключевой принцип: система измеряет не время, а фазу, частоту и их флуктуации; «это не часы — это детектор нестабильности» (`sources/research-hub/studies/qtdsa/README.md:68`–`71`).
**Репозиторий состоит из одного файла `README.md` (409 строк);** других файлов нет, что README утверждает сам (`sources/research-hub/studies/qtdsa/README.md:230`–`232`) и что подтверждается содержимым клона (в рабочем каталоге только `README.md`).
Зачем нужна система (какую научную гипотезу проверять) — в README не сказано.

## Статус и хронология

- Бейдж статуса: «Concept / Design Stage» — `sources/research-hub/studies/qtdsa/README.md:11`.
- «Status: concept / design stage… no hardware has been built, no firmware written, and no measurement data collected yet» — `sources/research-hub/studies/qtdsa/README.md:62`–`64`.
- Итоговая строка статуса (повтор того же) и дата «Last Updated: July 2026» — `sources/research-hub/studies/qtdsa/README.md:396`–`399`.
- ТЗ: «Defined, no hardware built yet» — `sources/research-hub/studies/qtdsa/README.md:40`.
- Структура репозитория: «Planned, not yet created» — `sources/research-hub/studies/qtdsa/README.md:41`.
- Дорожная карта: «4 phases, none started» — `sources/research-hub/studies/qtdsa/README.md:42`; «None of these phases have started yet» — `sources/research-hub/studies/qtdsa/README.md:223`.
- Команда: «Not yet published»; таблица из одной строки TBD; оставлено владельцу, «а не выдумано» — `sources/research-hub/studies/qtdsa/README.md:44`, `:307`–`308`, `:314`.
- Патент: «No patent filing yet» — `sources/research-hub/studies/qtdsa/README.md:46`, `:333`.
- Версионных тегов, номеров протоколов, пре-регистрации (OSF и т. п.) в README нет.
- Кто ведёт проект — не указано; организация: ТОО «Перспективные Научно-Исследовательские Разработки» / Advanced Scientific Research Projects LLP, Казахстан — `sources/research-hub/studies/qtdsa/README.md:387`–`388`.

## Дизайн и протокол

Это спецификация прибора, а не протокол исследования: групп, выборки (n), ослепления и конечных точек нет. Ниже — параметры из ТЗ (все — **план**).

- Архитектура из 5 слоёв: Sensor Layer, Measurement Core, Reference System, Delay Compensation, Software & UI — `sources/research-hub/studies/qtdsa/README.md:106`–`110`.
- Датчики: кварцевые резонаторы 32 кГц – 50 МГц, TCXO, OCXO, MCU-часы (экспериментально) — `sources/research-hub/studies/qtdsa/README.md:116`–`119`. MCU — не точный источник времени, только вспомогательный канал — `sources/research-hub/studies/qtdsa/README.md:121`.
- Топология: минимум 8 каналов, цель 16–64, поддержка распределённых датчиков — `sources/research-hub/studies/qtdsa/README.md:126`–`128`.
- Измерительное ядро: FPGA (обязательно), TDC (Time-to-Digital Converter), разрешение ≤ 10–50 пс, синхронная многоканальная обработка — `sources/research-hub/studies/qtdsa/README.md:132`–`135`.
- Эталон: GPSDO, рубидиевый стандарт, OCXO как резерв — `sources/research-hub/studies/qtdsa/README.md:139`–`141`.
- Модель компенсации задержек: `T_corrected = T_measured − T_cable − T_hw − T_comm` — `sources/research-hub/studies/qtdsa/README.md:148`. Источники задержек: кабели, разъёмы, латентность FPGA, связь — `sources/research-hub/studies/qtdsa/README.md:153`–`156`.
- Связь: USB-C, Ethernet; Wi-Fi/Bluetooth — только для интерфейса — `sources/research-hub/studies/qtdsa/README.md:160`–`162`.
- ПО: графики фазы, частотный дрейф, сравнение каналов, запись данных — `sources/research-hub/studies/qtdsa/README.md:168`–`171`.
- Метрики: Δf/f, Δφ(t), девиация Аллана σ_y(τ) — `sources/research-hub/studies/qtdsa/README.md:175`–`177`.
- Интерфейс: научный стиль, overlay-графики, масштаб до наносекунд, тёмная тема — `sources/research-hub/studies/qtdsa/README.md:181`–`184`.
- Учитываемые внешние факторы: температура, вибрации, электромагнитные поля — `sources/research-hub/studies/qtdsa/README.md:188`–`190`.
- Режимы эксперимента: Differential, Reference, Distributed — `sources/research-hub/studies/qtdsa/README.md:194`–`196`.
- Аппаратные блоки: платы датчиков, ядро FPGA, эталонный модуль, система питания — `sources/research-hub/studies/qtdsa/README.md:200`–`203`.
- Дорожная карта: фаза 1 — 4–8 каналов; фаза 2 — 16+ каналов и компенсация задержек; фаза 3 — распределённая система; фаза 4 — интеграция атомных часов — `sources/research-hub/studies/qtdsa/README.md:218`–`221`.
- Референсный шаблон задачи «Implement Multi-Channel Time Deviation Measurement Core»: ≥ 8 каналов, фазовое разрешение ≤ 50 пс, синхронный сбор, интеграция с эталоном; задачи — TDC-модуль, фазовый компаратор, калибровка, валидация на идентичном входном сигнале — `sources/research-hub/studies/qtdsa/README.md:268`–`284`.

## Данные и артефакты

- Существует: только `README.md` — `sources/research-hub/studies/qtdsa/README.md:230`–`231` («`git ls-tree -r --name-only HEAD` returns only `README.md`»).
- Не существует (помечено как планируемое): `metadata.yaml`; `hardware/` (sensor_boards, fpga_core, reference_clock); `firmware/` (fpga, mcu); `software/` (backend, ui); `docs/` (architecture.md, calibration.md, experiments.md) — `sources/research-hub/studies/qtdsa/README.md:240`–`261`.
- Планируемое имя корня репозитория: `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA/` — `sources/research-hub/studies/qtdsa/README.md:240`.
- Наборов данных, схем, прошивок, кода, отчётов, фото — нет.
- Классификация данных (4 уровня PUBLIC/RESEARCH/RESTRICTED/INTERNAL) описана как стандартная — `sources/research-hub/studies/qtdsa/README.md:324`–`327`; применять её пока не к чему.

## Результаты — как заявлено в репозитории

- Результатов нет. «Nothing below should be read as a validated result» — `sources/research-hub/studies/qtdsa/README.md:64`–`66`.
- Разрешение ≤ 10–50 пс — **план** (целевая характеристика ТЗ, не измерение) — `sources/research-hub/studies/qtdsa/README.md:134`.
- 8 / 16–64 канала — **план** — `sources/research-hub/studies/qtdsa/README.md:126`–`127`.
- Все четыре фазы дорожной карты — **план**, не начаты — `sources/research-hub/studies/qtdsa/README.md:223`.
- «Это не часы — это детектор нестабильности» — **интерпретация** (позиционирование концепции) — `sources/research-hub/studies/qtdsa/README.md:71`.
- Измеренных и предварительных значений в репозитории нет ни одного.

## Ограничения и оговорки

Заявленные самим репозиторием:
- Кварц ≠ абсолютное время; MCU ≠ прецизионный источник времени; беспроводная связь ≠ точные измерения — `sources/research-hub/studies/qtdsa/README.md:207`–`208`.
- Оборудование, прошивка и данные отсутствуют — `sources/research-hub/studies/qtdsa/README.md:62`–`64`.
- Патентной основы нет и она не заявляется — `sources/research-hub/studies/qtdsa/README.md:333`–`336`.
- Список патентов ASRP приведён «только для контекста экосистемы» — ни один не является IP-основой QTDSA — `sources/research-hub/studies/qtdsa/README.md:369`–`370`.
- Состав команды не опубликован — `sources/research-hub/studies/qtdsa/README.md:307`.

Замечания по тексту (внутренние несоответствия и пробелы):
- Название содержит «Quantum-Grade», но в спецификации нет ни одного квантового элемента, кроме рубидиевого эталона (`:140`) и «интеграции атомных часов» в фазе 4 (`:221`); сам термин «quantum-grade» в тексте не определён.
- Фаза 1 дорожной карты допускает 4–8 каналов (`sources/research-hub/studies/qtdsa/README.md:218`), тогда как топология задаёт минимум 8 каналов (`sources/research-hub/studies/qtdsa/README.md:126`).
- Разрешение в ТЗ «≤ 10–50 ps» (`:134`), в шаблоне задачи — «≤ 50 ps» (`:276`).
- «PATENT CONNECTION» называет работу «study… exploratory» (`:333`), хотя исследовательского протокола нет — только ТЗ прибора.
- Раздел «Research Team» присутствует в навигации как «Contributors», но пуст (`:314`).
- Блок «Investment inquiries: pending» — плейсхолдер (`sources/research-hub/studies/qtdsa/README.md:29`).

## Связи с экосистемой ASRP

- [[asrp-too-pnir-kazakhstan]] — организация-владелец репозитория — `sources/research-hub/studies/qtdsa/README.md:387`.
- [[hyperbolic-agricultural]] — указан как смежный репозиторий (не зависимость) — `sources/research-hub/studies/qtdsa/README.md:356`.
- [[hyperbolic-blood-plasma]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/README.md:357`.
- [[hyperbolic-saccharomyces]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/README.md:358`.
- [[asrp-art]] — смежный репозиторий (Axionetic) — `sources/research-hub/studies/qtdsa/README.md:359`.
- [[uap-reverse-engineering]] — смежный репозиторий — `sources/research-hub/studies/qtdsa/README.md:360`.
- PLFM RADAR — смежный репозиторий (сущности в памяти нет) — `sources/research-hub/studies/qtdsa/README.md:361`.
- [[fbhfs-patent]] — **НЕ является** IP-основой QTDSA; перечислен только для контекста — `sources/research-hub/studies/qtdsa/README.md:369`–`370`, `:376`.
- [[axionetic-patent]], [[drift-patent]], [[gfs-patent]] — то же: контекст, не основа — `sources/research-hub/studies/qtdsa/README.md:377`–`379`.
- [[kazpatent]] — QTDSA «не привязана ни к одной из существующих патентных заявок ASRP (Kazpatent)» — `sources/research-hub/studies/qtdsa/README.md:334`–`335`.
- [[patrons]] — блок «Support our work», 7 уровней меценатства — `sources/research-hub/studies/qtdsa/README.md:25`.
- [[temporal-desynchronization]], [[three-dimensional-time]], [[vadim-chernobrov]] — **связи в репозитории нет**: ни гипотеза темпоральной десинхронизации, ни T₊/T₀/T₋, ни гиперболическое поле как объект измерения в README не упоминаются. README, наоборот, противопоставляет QTDSA исследованиям «Hyperbolic Field / consciousness-cluster» — `sources/research-hub/studies/qtdsa/README.md:334`.
- Люди: никто не назван.

## Расхождения с памятью

- Память: «qtdsa (future entity; биохрональная сенсорная линия; ⚠️ submodule пуст — 1 файл `.git`, 0 контента; «biochronal sensor line» unverifiable без репо-контента)» (`maps/clusters/rnd.md:80`–`81`). Репозиторий: контент теперь есть — один `README.md` на 409 строк с ТЗ (`sources/research-hub/studies/qtdsa/README.md:230`). Формулировка «submodule пуст» устарела; точнее — «только README, без аппаратуры, прошивки и данных».
- Память: «биохрональная сенсорная линия». Репозиторий: слов «biochronal / биохрональный» нет; объект описан как метрологический — «hardware/metrology concept» (`sources/research-hub/studies/qtdsa/README.md:333`–`334`), детектор нестабильности осцилляторов (`:71`). Биологических сенсоров в ТЗ нет.
- Память: «qtdsa — пустой stub» (`maps/clusters/rnd.md:233`). Репозиторий: стаб по содержанию работ (0 артефактов), но не пустой по тексту.
- Память помещает qtdsa в раздел «Hardware» рядом с hiperbolic-generator и в семейство гиперболической платформы (`maps/clusters/rnd.md:80`). Репозиторий: «unlike the Hyperbolic Field / consciousness-cluster studies, does not tie to any existing ASRP Kazpatent filing» (`sources/research-hub/studies/qtdsa/README.md:334`–`335`) — т. е. связи с FBHFS и гиперболическим полем нет.
- `maps/clusters/science.md:41` называет qtdsa «future entity… без отдельной страницы» — это остаётся верным; в `entities.tsv` слага `qtdsa` нет.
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
