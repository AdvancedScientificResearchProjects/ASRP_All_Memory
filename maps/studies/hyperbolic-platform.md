---
title: "Study dossier — Hyperbolic Field Platform Study / Исследование платформы гиперболических полей"
title_ru: "Досье исследования — Hyperbolic Field Platform Study / Исследование платформы гиперболических полей"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-platform/README.md"
related: ["[[fbhfs-patent]]", "[[channel-19-21-taxonomy]]", "[[hyperbolic-field-platform]]", "[[hyperbolic-field-theory]]"]
status: draft
updated: 2026-11-19
---
# Hyperbolic Field Platform Study / Исследование платформы гиперболических полей

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

## Суть
Это не эксперимент, а «теоретический зонтик» над семейством репозиториев `Hyperbolic_Field_*`: общая теория, патент FBHFS как «научный хребет», кросс-исследовательский синтез и карта семейства. Платформенная гипотеза в одну строку: воздействие H-полем, описанное в формализме трёхмерного времени T₊/T₀/T₋, смещает кинетику биологических процессов, и под-исследования (семена, плазма, дрожжи, когниция) — независимые проверки одного механизма. Собственных данных, протоколов и публикаций у репо нет; почти вся физика — внешняя. Репо само оговаривает, что кросс-субстратная конвергенция — «заявление платформы», а не мета-анализ.

## Статус и хронология
- Статус: «Active / Активен»; режим `flat` (однотемное исследование, не multi-track хаб) — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:18`, `:25`.
- Видимость: «private», «confirmed by repo assignment 2026-07-18» — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:24`.
- Сырьё собрано 2026-07-11 (data-pack) — `sources/research-hub/studies/hyperbolic-platform/intake/hyperbolic-platform-data-pack.md:1`; та же дата как «today» в дорожной карте — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:28`–`:29`.
- Собственных публикаций нет: `publications: []` «Empty by design» — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:48`–`:49`.
- Пре-регистрации у самого репо нет (нечего регистрировать); OSF упоминается только для планируемых исследований — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:103`.
- Команда: Denis Banchenko — Program Director, Author of Research Methodology & Technology — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:114`–`:116`; Ivan Savelyev — Science Director & Editor-in-Chief of ASRP.science — `:119`–`:121`; Mykhailo Kapustin — CTO & Director of AI and IT Department — `:124`–`:126`.
- Файл экосистемных связей прошёл «two rounds of adversarial verification» — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:348`.
- Патент FBHFS: заявка KZ 2025/1095.1, статус экспертизы «TO VERIFY» — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:39`–`:40`.

## Дизайн и протокол
- Экспериментального дизайна нет. Репо держит ровно четыре слоя: общая теория, патент как хребет, кросс-синтез, дорожная карта + карта семейства — `sources/research-hub/studies/hyperbolic-platform/README.md:61`–`:65`.
- Граница ответственности: реестр/субмодули/провенанс → `asrp.research-hub`; данные и протоколы → репо под-исследований — `sources/research-hub/studies/hyperbolic-platform/README.md:100`.
- Три секции: theory-foundations, cross-study-synthesis, patent-and-roadmap — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:61`–`:81`.
- Правило честности: значения с пометкой `# TO VERIFY` «NOT confirmed against source» — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:13`–`:14`.
- Граф семейства: факт-узлы несут `confidence` и `source`; неподтверждённые — `confidence="low"` — `sources/research-hub/studies/hyperbolic-platform/graph/README.md:92`–`:94`.
- Теоретические якоря (5): H-поле Павлова/Кокарева; трёхмерное время T₊/T₀/T₋; временная десинхронизация; hyperbolic-dispersion-cancer; таксономия каналов 19–21 — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:13`, `:34`, `:54`, `:73`, `:86`.
- Таксономия каналов 19–21 определена только как «classification of channels applied in the blood-plasma sub-study»; значений каналов, CH17 и CH14 в репо нет — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:88`–`:92`.
- T₊/T₀/T₋ — «three dimensions of time»; соответствие T₊/T₀/T₋ каналам 19/0/21 нигде не задано — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:36`–`:37`.

## Данные и артефакты
- Документы: `analysis/MASTER_platform-synthesis.md` (ключевой артефакт), `theory-foundations.md`, `fbhfs-patent.md`, `family-roadmap.md`, `ecosystem-relations.md`; `catalog/family-index.md`; `metadata.yaml`; `SPEC.md`, `STYLE_GUIDE.md` — `sources/research-hub/studies/hyperbolic-platform/README.md:192`–`:217`.
- Граф: `graph/hyperbolic-field-platform_kumu.json`, собирается из `graph/fragments/platform-constellation.py` — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:134`–`:137` (в sparse-клоне .py/.json отсутствуют).
- «No per-study raw data, no PII» — `sources/research-hub/studies/hyperbolic-platform/README.md:237`.
- «Нет собственного экспериментального датасета у ЭТОГО репо» — `sources/research-hub/studies/hyperbolic-platform/intake/hyperbolic-platform-data-pack.md:41`.
- Под-исследования не вложены субмодулями; тяжёлые репо (плазма 948 MB, дрожжи 2.4 GB) «NOT mirrored here» — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:91`, `:94`.

## Результаты — как заявлено в репозитории
Собственных измерений нет. Ниже — заявления синтеза о под-исследованиях и о теории.
- Платформенная гипотеза: единый H-field / T₊/T₀/T₋ механизм сдвигает кинетику биопроцессов; его и покрывает патент FBHFS — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:19`–`:23` — **интерпретация (гипотеза)**.
- Agricultural: RCT прорастания/роста, 13 групп / 6 культур / 8 субстратов (вкл. Mars/Moon реголит), протокол v8.3 — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:41` — **описание дизайна, не результат**.
- Blood plasma: «Effect reproduced by V. Ovseannicova»; переговоры с Cortical Labs «external-unverified — no third-party confirmation»; анализ Kyryl Zmiienko; фото T₊/T₀/T₋ отправлено Nolan «(single-source)»; датасет ECP-2026-04-04 — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42` — **интерпретация / непроверенные заявления**.
- Saccharomyces: «CH17 +83% cell count (cycles 2–3), PRELIMINARY / non-confirmatory»; прежняя формулировка «group-2 superiority» ошибочна — group-2 был пролитым образцом; когорта апреля 2026; «lab study by arcanum12th.education» — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:43` — **предварительно (пересказ)**.
- DAAT Crystal: протокол EEG / HRV / GSR / autonomic, валидирующий устройство — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:44` — **описание протокола**.
- Emitter Programs: приватный репо, ссылка TO VERIFY — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:45`.
- «Convergence across such different systems is the platform's central argument» — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:54` — **интерпретация**.
- «The strongest single thread is the temporal-desynchronization reading of the blood-plasma work, which is what was communicated to Nolan/Stanford» — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:55`–`:57` — **интерпретация**.
- Временная десинхронизация: рак = десинхронизация кинетики биопроцессов, терапия = ресинхронизация — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:56`–`:60` — **гипотеза**; «Single-source internal claim — confidence: medium» — `:68`–`:69`.
- Трёхмерное время: внешняя публикация World Scientific, DOI 10.1142/S2424942425500045, «NOT an ASRP publication», `verified_against_source: false` — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:38`–`:39`, `:49` — **внешняя теория, не сверено**.
- Патент покрывает DAAT Crystal, ASRP.fashion, плазму, агро — `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:32`–`:35` — **заявление**.
- Планируемые Plants и Fish Caviar: репо нет; OSF «announced 2026-04-22», факт регистрации TO VERIFY — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:28`–`:30` — **план**.
- Кластер bioreactor / algae-producers «applies under FBHFS protocols» — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:50` — **план/заявление**.

## Ограничения и оговорки
Заявленные самим репо:
- «Cross-substrate convergence is a claim of the platform, not an independently meta-analysed result — this repo holds none of the raw data to re-test it» — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:67`–`:69`.
- Воспроизведение плазмы — «single-operator (V. Ovseannicova)», `confidence: medium` — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:69`–`:70`.
- H-поле — «externally owned physics», раскрыто в GFS whitepaper §hypothesis-2, здесь не выводится — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:18`–`:19`.
- DOI статьи hyperbolic-dispersion-cancer: «TODO — locate + verify. … Do NOT fabricate one» — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:81`–`:82`.
- Статус экспертизы патента: «TO VERIFY — … do NOT invent», конфликт с `hyperbolic-agricultural` («Substantive Exam») помечен «UNRESOLVED» — `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:19`, `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:25`.
- Канон патента лежит под личным GitHub-аккаунтом, не подключён к хабу — «documented governance gap» — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:43`–`:45`.
- ASRP.drift заявляет, что «питает» FBHFS; здесь «zero substantive mentions» — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:164`.
- Интервью Павлова о пирамидах Гизы — только общий автор и метафора, не цитирование — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:210`–`:214`.
- «All findings are preliminary and subject to validation» — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:370`.

Внутренние несостыковки (найдены при чтении):
- Заявления синтеза о плазме (Cortical Labs, Nolan, T₊/T₀/T₋-фото, ECP-2026-04-04) не подтверждаются текстами самого плазменного репо (0 совпадений); период плазменных данных — 24.01–07.02.2026, а метка датасета — «2026-04-04». То же для «lab study by arcanum12th.education» в дрожжевом репо (0 совпадений).
- «Независимые проверки одного механизма» (`…/MASTER_platform-synthesis.md:22`–`:23`) vs сама таблица: агро и DAAT приведены лишь как дизайн/протокол, без результата (`:41`, `:44`); дрожжи — «non-confirmatory» (`:43`). Количественный результат назван только у дрожжей.
- Дрожжи в EN — «cell count», в RU — «клеточной массы» — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:43`; источник измерял счёт клеток, не биомассу.
- Патент «covers» четыре применения без дрожжей (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:42`), хотя дрожжевой репо заявляет, что «grounded in» той же заявке.
- Устаревшие ссылки на строки в ecosystem-relations: `README.md:237` и `README.md:240` приведены как патентная таблица и упоминание Inspira-X (`sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:33`, `:96`), но в текущем README патент — на `:142`/`:274`, Inspira-X — на `:146`/`:277`, а `:237` — абзац про PII.
- «Pavlov … cited 10+ times in theory-foundations §1» (`sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:201`–`:202`) — в файле 3 упоминания (grep), имени «Dmitry» там нет.
- Видимость: metadata «private» (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:24`) vs SPEC «public # TO VERIFY with owner» (`sources/research-hub/studies/hyperbolic-platform/SPEC.md:208`).
- Счёт под-исследований: «5 active + 2 planned» (`sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:3`) vs секция синтеза «5+ sub-studies» (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:75`).

## Связи с экосистемой ASRP
- [[fbhfs-patent]] — «научный хребет» платформы; заявка KZ 2025/1095.1 — `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:3`, `:18`
- [[asrp-too-pnir-kazakhstan]] — правообладатель патента, BIN ***REMOVED*** — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:41`
- [[hyperbolic-blood-plasma]] — под-исследование; покрыто патентом; «самая сильная нить» синтеза — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42`, `:55`
- [[hyperbolic-saccharomyces]] — под-исследование; единственный количественный вывод синтеза — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:43`
- [[hyperbolic-agricultural]] — под-исследование; покрыто патентом; источник противоречащего статуса экспертизы — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:41`, `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:37`
- [[hyperbolic-daat-crystal]] → [[daat-crystal]] — исследование валидирует устройство; устройство покрыто патентом — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:44`, `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:32`
- [[asrp-fashion]] — применение под FBHFS — `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:33`
- [[bioreactor-algae-cluster]] — «applies under FBHFS protocols» — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:50`
- [[hyperbolic-plants]], [[hyperbolic-fish-caviar]] — запланированы, репо нет — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:38`, `:39`
- [[three-dimensional-time]] — внешний формальный язык платформы — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:36`–`:40`
- [[temporal-desynchronization]] — центральная патогенная гипотеза; коммуницирована [[garry-nolan]] / [[stanford-university]] — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:56`–`:60`
- [[hyperbolic-dispersion-cancer]] — внешняя поддерживающая статья, DOI TODO — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:75`–`:76`
- [[channel-19-21-taxonomy]] — общий теоретический якорь, применён в плазме — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:88`
- [[gfs]] / [[pub-gms-gfs-whitepaper]] — физика H-поля раскрыта в GFS whitepaper §hypothesis-2 — `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:18`–`:19`
- [[cortical-labs]] — «reportedly drove engagement talks», external-unverified — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42`
- [[ecp-2026-04-04-session]] — назван датасетом плазмы — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42`
- [[arcanum12th-education]] — «lab study by» для дрожжей — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:43`
- [[valeria-ovseannicova]], [[kyryl-zmiienko]] — воспроизведение и анализ плазмы — `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42`
- [[denis-banchenko]], [[ivan-savelev]], [[mykhailo-kapustin]] — команда репо — `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:114`, `:119`, `:124`
- [[inspira-x-patent]], [[biophotonic-patent]] — «context only … not owned or described by this repo» — `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:48`, `:58`–`:59`; [[gfs-patent]] KZ 2025/1096.1 — `sources/research-hub/studies/hyperbolic-platform/README.md:275`
- [[asrp-drift]] — односторонняя заявка «drift feeds FBHFS», здесь не подтверждена — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:154`–`:158`
- [[inspira-x]] — фрейминг «DAAT Crystal bundle» не взаимный — `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:105`–`:112`
- asrp.research-hub (нет сущности) — канонический реестр + хост субмодулей — `sources/research-hub/studies/hyperbolic-platform/catalog/family-index.md:17`
- Hyperbolic_Field_Emitter_Programs (нет сущности) — пятое активное под-исследование, приватное — `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:22`

## Расхождения с памятью
- Память: FBHFS «РАЗРЕШЕНО 2026-07-14 … Экспертиза по существу» по кабинету Kazpatent (`maps/clusters/rnd.md:211`–`:212`). Репо: по-прежнему «TO VERIFY» и «UNRESOLVED» (`sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:19`, `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:25`) — репо отстаёт от памяти; память опирается на более сильный источник.
- Память: DOI three-dimensional-time «верифицировано через Crossref 2026-07-14» и hyperbolic-dispersion-cancer `10.3390/bios13060595` (`maps/clusters/rnd.md:223`–`:224`). Репо: `verified_against_source: false` и «TODO — locate and verify» (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:55`, `:58`).
- Память: OSF plants/fish-caviar «факт регистрации подтверждён 2026-07-14» (`maps/clusters/rnd.md:226`). Репо: «TO VERIFY» (`sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:59`).
- Память: «Видимость hyperbolic-platform: metadata „public # TO VERIFY“ ↔ research-hub „private“» (`maps/clusters/rnd.md:227`). Репо: metadata уже «private», подтверждено 2026-07-18 (`sources/research-hub/studies/hyperbolic-platform/metadata.yaml:24`); «public» осталось только в `sources/research-hub/studies/hyperbolic-platform/SPEC.md:208`.
- Память: таксономия «17/19/21 + ch14 мутагенный» (`maps/clusters/rnd.md:190`). Репо: только «channel-19-21», применённая в плазме; 17 и 14 не упомянуты (`sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:88`).
- Память: плазма «Cortical/Nolan/ECP — graph-only, 0 хитов» (`maps/clusters/rnd.md:66`–`:67`). Репо — первоисточник этих утверждений в прозе: `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42` и data-pack `sources/research-hub/studies/hyperbolic-platform/intake/hyperbolic-platform-data-pack.md:26`; сам же помечает их external-unverified / single-source.
- Память: «у платформы своей публикации нет» (`maps/clusters/rnd.md:52`–`:53`) — совпадает с `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:49`.
- В entities.tsv нет сущности для самого `Hyperbolic_Field_Platform_Study`, хотя `maps/clusters/rnd.md:48` называет его «внешний theory-repo».

## Открытые вопросы
- Как T₊/T₀/T₋ отображается на каналы излучателя и на измеримые величины — формализм назван, связка не выписана.
- Откуда утверждения про Nolan/Cortical/ECP/arcanum12th, если в под-репо их нет (устный источник? переписка?).
- Что именно содержится в формуле изобретения KZ 2025/1095.1 — текст патента здесь не приводится.
- Есть ли хоть один под-результат, воспроизведённый вторым оператором или вне ASRP.
- Какие узлы/рёбра и уровни confidence реально в графе (файлы графа не в клоне).
- Покрывает ли патент дрожжи и запланированные plants / fish caviar.

## Что не прочитано
- `SPEC.md` (413 строк) — прочитаны только строки с grep-совпадениями (T₊, Nolan, visibility, пересказ под-исследований).
- `STYLE_GUIDE.md`, `TRACK_TEMPLATE/README.md`, `diagrams/README.md` — конвенции оформления, не факты.
- `intake/fable-brief.md` — внутренний бриф архитектора; просмотрены 2 строки.
- `graph/README.md` — прочитаны начало и блок про confidence.
- `README.md` — прочитан до раздела Disclaimer (≈`:330`), хвост не читался.
- `graph/fragments/*.py`, `*_kumu.json`, диаграммы — отсутствуют в sparse-клоне.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Time as Medicine: Prospective ASRP Research in Biomedicine](../../sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/) — school, популярно излагает
<!-- materials:end -->
