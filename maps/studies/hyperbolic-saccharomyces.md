---
title: "Study dossier — Hyperbolic Field Saccharomyces Cerevisiae Study / Исследование Влияния Гиперболических Полей на Saccharomyces Cerevisiae"
title_ru: "Досье исследования — Hyperbolic Field Saccharomyces Cerevisiae Study / Исследование Влияния Гиперболических Полей на Saccharomyces Cerevisiae"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-saccharomyces/README.md"
related: ["[[hyperbolic-saccharomyces]]", "[[fbhfs-patent]]", "[[pub-chrono-regulatory]]"]
status: draft
updated: 2026-11-19
---
# Hyperbolic Field Saccharomyces Cerevisiae Study / Исследование Влияния Гиперболических Полей на Saccharomyces Cerevisiae

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/FIGURES.md)

> История и смысл: [hyperbolic-saccharomyces](../stories/hyperbolic-saccharomyces.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть
Исследование проверяет, меняет ли облучение «гиперболическим полем» (каналы излучателя CH17, CH19, CH21 против контроля CH0) динамику деления и ферментации пекарских дрожжей. Предсказания по каналам перенесены из плазменного исследования: CH19 — «ускорение», CH21 — «замедление», CH17 — заранее неизвестно. Зарегистрированная программа — про кинетику ферментации (11 гипотез, RCT N=25–50), но проанализирован пока только первый пакет статичных микрофотографий, и он даёт плотность клеток, а не ферментацию и не жизнеспособность. Отчёт сам квалифицирует результат как «Preliminary signal — not confirmatory».

## Статус и хронология
- Статус: «Preliminary Results — irradiation/fermentation track ongoing», обновлено June 2026 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:699`, `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:701`.
- OSF: osf.io/vxkum, подано Apr 4, 2026, принято Apr 7, 2026 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:452`, `:456`–`:457`; DOI регистрации «TBD — pending», в archive.org не заархивировано — `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:13`, `:20`.
- Название регистрации: «Chrono-Regulatory Effects of Hyperbolic Field Modulation on Saccharomyces cerevisiae Cell Dynamics and Morphology» — `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:15`; подзаголовок README говорит «…Fermentation Dynamics» — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:3`.
- Датированные фото: 2026-04-19 — 2026-04-22 (датированы только 198 из 990) — `sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/README.md:17`.
- Отчёт о плотности: 2026-06-09, v2 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:5`, `:9`; семантика меток подтверждена исследователем 2026-06-09 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:113`.
- Правка v2: «CH19 framing corrected» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:13`.
- Патент: KZ 2025/1095.1, здесь статус «Substantive Exam / Экспертиза по существу» — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:469`.
- Команда (8): Valeria Ovseannicova — главный исследователь, автор программы и методологии — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:479`; Denis Banchenko — директор программы, OSF-регистрация — `:480`; Alexandr Ovsyannikov — аппаратная часть — `:481`; Mykhailo Kapustin — инфраструктура данных — `:482`; Kyryl Zmiienko — формулировка гипотез, научный анализ — `:483`; Ivan Savelyev — протоколы логирования, ревью методологии — `:484`; плюс два лаборанта — `:485`–`:486`.
- Аналитическая система отчёта: Claude Opus 4.8 (слепая оценка) + Cellpose cyto2 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:11`.
- Лицензия CC-BY-NC-ND 4.0 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:691`.

## Дизайн и протокол
- Организм: Dr. Oetker dry yeast, 7g, batch L329 M68 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:7`.
- Среды: N — нейтральный раствор, P — питательный — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:9`–`:10`.
- Условия в протоколе: CH0 (контроль), CH17, CH19 (time acceleration), CH21 (time deceleration) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:12`–`:15`; README добавляет пятую группу CH17+CH19 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:188`.
- Облучение 80 минут за сессию, чашки Петри, подвал (−1 этаж), полная темнота, 10°C (подвал) / 18°C (лаборатория, 3 этаж) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:16`–`:19`.
- Излучатель: 6 узлов, 60 Вт средн. / 144 Вт пик, «clean sine wave»; датчики DHT11 у каждого образца, фоторезисторы; логгер 1 изм./мин — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:87`–`:91`.
- «CH0/17/19/21 — идентификаторы из ПО управления, а не физические частоты» — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:681`.
- Реплика: 3 цикла (set 001/002/003), каждый — отдельное облучение со свежими образцами — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:41`.
- Зарегистрировано: RCT, double-blind, 5–10 образцов на условие, N = 25–50, простая рандомизация ГСЧ — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:187`–`:192`.
- Слепота: нейтральные имена файлов, канал раскрывается только при агрегации — `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:73`–`:77`.
- График наблюдений: до, сразу после, 3ч, 6ч, 12ч, 24ч, 48ч; окрашивание на 24/48ч — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:47`–`:53`.
- Микроскопия: световой микроскоп, смартфон через окуляр, HEIC, «endpoint photography (not time-lapse)»; 100× (белое кольцо) и 10× (жёлтое) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:57`–`:64`.
- Зарегистрированные первичные исходы (README): скорость ферментации, время до начала, индексы FAI / FDI / FPI — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:247`–`:258`; в файле пре-регистрации первичные — счёт клеток (YeastSAM), занятость, LLM-оценка 1–5 — `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:87`–`:89`.
- Статистика по плану: LME `log(OD) ~ Condition * Timepoint + (1 | SampleID)`, Tukey, p < 0.05; критерий успеха d ≥ 0.4 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:311`, `:324`–`:325`.
- Жизнеспособность: метиленовый синий (зарегистрировано), в первом пакете НЕ применялся — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:81`.
- Исключено: образец 2-0-P1 — «failed group — sample spilled / absent» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:106`.

## Данные и артефакты
- 990 изображений: 972 HEIC (окуляр) + 18 PNG (цифровая микроскопия) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:6`; 18 PNG в канальный анализ не входят — `:36`.
- Полей по каналам (920 оценённых LLM): CH0 180, CH17 268, CH19 251, CH21 221 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:31`–`:34`.
- По увеличению: 100× — 398, 10× — 389, цикл 1 без разделения — 186 (проанализировано 182) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:36`.
- Привязка «фото → канал/среда/цикл/увеличение» — только через `data/photos/journal-mapping.csv`, транскрипцию трёх рукописных страниц журнала (покрытие 99.5%); в CSV результатов колонки канала нет — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:21`, `:219`.
- Файлы результатов (по тексту): `white_counts.csv` (398 полей), `white_counts_morpho.csv`, `occupancy_full.csv` (972), `llm_full.json` (920) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:214`–`:217`.
- Аналитические корзины `control-NN/`, `sample-chXX/`, `microscopy/`, `equipment/` — пустые плейсхолдеры — `sources/research-hub/studies/hyperbolic-saccharomyces/data/README.md:65`–`:68`.
- Репо ≈2.4 GB, ~2 050 файлов — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:552`.
- Рукописная заметка №19 из журнала (интерпретация исследователя про CH19) — `sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/journal-note.txt:3`–`:7`.
- В sparse-клоне НЕТ: фото, manifest.json, journal-mapping, CSV/JSON результатов, скриптов, графиков. OD600, окрашивание, данные ферментации, логи датчиков — «remain pending» — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:237`.

## Результаты — как заявлено в репозитории
- Счёт клеток на поле, 100×, Cellpose cyto2 (n полей 82 / 112 / 110 / 94): CH0 112; CH17 205 (**+83%**); CH19 118 (+5%); CH21 88 (**−21%**) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:78`–`:81` — **измерено** (только циклы 2–3).
- По циклам: цикл 2 — 95 / 226 / 94 / 64; цикл 3 — 128 / 191 / 137 / 109 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:106`–`:107` — **измерено**; «the count effect is N=2 cycles» — `:111`.
- Занятость (occupancy) 10× / 100×: CH0 0.580 / 0.321; CH17 0.608 / 0.433; CH19 0.572 / 0.342; CH21 0.460 / 0.259 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:93`–`:96` — **измерено**.
- Цикл 1 переворачивает эффект: CH21 самый плотный (0.246, +74% к контролю 0.141), CH17 лишь второй; «2 of 3 cycles support… 1 of 3 contradicts it (sign-flipped)» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:113` — **измерено**.
- Слепой LLM, медиана оценки: CH0 310; CH17 500 (+61%); CH19 290 (−6%); CH21 200 (−35%) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:123`–`:126` — **измерено (LLM-оценка)**.
- Согласие методов по полям (Spearman): счёт↔занятость 0.88 (n=398), занятость↔LLM 0.89, счёт↔LLM 0.81 (n=376), при 10× — 0.62 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:138`–`:141` — **измерено**.
- Kruskal–Wallis по полям p < 1e-4 — «reported as descriptive only» из-за псевдорепликации — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:185` — **измерено, не инференциально**.
- Площадь клеток vs контроль: CH17 −12.7%, CH19 −7.6% (p≈6e-5), CH21 −6.1% — уменьшение у всех облучённых каналов — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:201`, `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:381` — **измерено, описательно**.
- CH19: эксцентриситет 0.544 vs 0.560 (p = 0.039), aspect ratio 1.246 vs 1.256 (n.s.), почкование без изменений → «neither the thinner/elongated-cell prediction nor accelerated division is supported» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:201` — **измерено; гипотеза CH19 не поддержана**.
- «CH17 appears to be the strongest growth enhancer in those two cycles» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:197` — **интерпретация**.
- «CH21 … matching the protocol prediction … But cycle 1 inverts this» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:199` — **интерпретация**.
- Вердикт: «a real, reproducible directional signal in cycles 2–3 — but preliminary, not confirmatory. Confirmation needs ≥5 cycles» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:165` — **предварительно**.
- Заметка журнала №19: под CH19 дрожжи «не успевали заполнить объём среды, а заполняли пространство вокруг себя» — `sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/journal-note.txt:6` — **интерпретация исследователя** (одно слово не расшифровано — `:13`).
- OD600 (время удвоения), time-lapse, индекс почкования во времени, окрашивание, ≥5 циклов — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:203`, `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:709` — **план**.

## Ограничения и оговорки
Заявленные самим репо:
- Псевдорепликация: поля одного цикла — технические под-выборки; настоящих реплик 3, для счёта — 2 — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:40`.
- Цикл 1 снят по другому протоколу съёмки (n=24 контрольных поля, абсолютная занятость ≈0.14 против ≈0.45) — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:113`.
- Два CV-метода работают на одних и тех же пикселях — общий имиджинговый конфаунд (фокус, разведение, сессия) не исключён — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:48`, `:188`.
- cyto2 недосчитывает ~40% клеток в плотных полях; нет масштабной линейки — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:186`–`:187`.
- Нет меры жизнеспособности; синий оттенок — среда/подсветка — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:189`.
- Кинетическая гипотеза CH19 непроверяема по статичным эндпойнтам — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:191`.
- Уменьшение площади клеток совместимо с умирающими/стационарными клетками — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:203`.
- «Does NOT validate the photographs as a calibrated assay» — `sources/research-hub/studies/hyperbolic-saccharomyces/data/README.md:96`.

Внутренние несостыковки (найдены при чтении):
- «Провальная группа 2»: это один образец `2-0-P1` (цикл 2, контроль, питательная среда, реплика 1 — расшифровка кода моя, по семантике меток `…/report_en.md:52`–`:58`), пролитый и исключённый — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:21`, `:36`. Не группа и не результат.
- README: «A reproducible directional effect … was found» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:402`) vs отчёт: «not yet a reproducible effect» (`sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:205`).
- Файл пре-регистрации содержит уже полученные результаты внутри «Key Preregistered Elements»: «found: raises cell count ×1.6–1.8» — `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:33`; и «Important clarification», что прирост «belongs to CH17, not CH19» — `:130`. При этом отчёт v2 пишет «CH19 framing corrected» (`…/report_en.md:13`). Из репо нельзя установить, была ли формулировка CH19 «счёт ≈ контроль» в OSF до данных или добавлена после. **Поправка 2026-11-19 (витрина репо):** сам файл `OSF_PREREGISTRATION.md` впервые закоммичен **2026-06-10** — после фото (2026-04-19…04-22) и отчёта плотности 2026-06-09; то есть файл в репо — не замороженный апрельский текст, он содержит результат, а замороженный текст есть только на странице OSF (не в репо; DOI «TBD - pending») — `github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study/blob/main/guide/EVIDENCE.md` § «The preregistration question».
- Зарегистрирован YeastSAM (`sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:87`), применён Cellpose cyto2 (`…/report_en.md:10`); зарегистрирована LLM-шкала 1–5 (`sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:89`), отчёт даёт медианы 200–500 (`…/report_en.md:123`–`:126`); вместо LME/ANOVA — описательная статистика.
- Группа CH17+CH19 есть в README (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:93`, `:188`) и в гипотезах H9–H11, но отсутствует в условиях файла пре-регистрации (`sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:60`) и в данных; N=25–50 арифметически соответствует 5 группам, а не 4.
- «Double-blind, randomized» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:187`) — но канал восстанавливается по рукописному журналу, а сам отчёт называет слепым лишь скоринг.
- data-хаб: «Total 198 … HEIC 180», «Does NOT attribute photos to … channels» (`sources/research-hub/studies/hyperbolic-saccharomyces/data/README.md:44`–`:45`, `:95`) vs 990 фото и полная атрибуция в отчёте (`sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/README.md:13`) — data/README устарел.
- Состав красителя: «0.1% MB + 0.01% sodium citrate» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:100`) vs «0.1 mg/mL in 2% sodium citrate dihydrate» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:231`).
- «Числа — не физические частоты» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:681`) vs журнал: «ускорение 19-й частоты» (`sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/journal-note.txt:5`).
- «All hypotheses are preregistered … prior to data collection» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:109`): регистрация 2026-04-04, датированные фото с 2026-04-19 — согласуется, но даты 792 из 990 фото не установлены.
- Прецедент для CH17: «Found in blue whale research» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:204`) — без источника; в плазме CH17 «Not tested» (`sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:27`).

## Связи с экосистемой ASRP
- [[hyperbolic-blood-plasma]] — «companion study»; источник направленных гипотез по каналам 19/21 — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:127`, `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:19`
- [[fbhfs-patent]] — исследование «grounded in» заявке KZ 2025/1095.1; та же аппаратная линейка излучателей — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:465`, `:469`
- [[osf]] — пре-регистрация osf.io/vxkum (2026-04-04) — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:452`
- [[channel-19-21-taxonomy]] — CH0/CH17/CH19/CH21; CH17 добавлен как «unknown effect (H7)» — `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:24`–`:29`
- [[valeria-ovseannicova]] — главный исследователь; лично подтвердила семантику меток — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:479`, `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:21`
- [[denis-banchenko]] — директор программы, координация и OSF — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:480`
- [[alexander-ovsyannikov]] — электрические системы излучателя — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:481`
- [[mykhailo-kapustin]] — инфраструктура данных — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:482`
- [[kyryl-zmiienko]] — формулировка гипотез, научный анализ — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:483`
- [[ivan-savelev]] / [[asrp-science]] — ревью методологии — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:484`
- [[hyperbolic-agricultural]], [[hyperbolic-daat-crystal]] — соседние репо — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:568`, `:569`; корзины данных «protocol-v8.3-aligned» (версия агро-протокола) — `sources/research-hub/studies/hyperbolic-saccharomyces/data/README.md:25`
- [[drift-patent]], [[gfs-patent]], [[inspira-x-patent]], [[biophotonic-patent]] — перечислены в «Patent Portfolio» как контекст — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:583`–`:586`
- [[asrp-too-pnir-kazakhstan]] — организация — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:594`
- Hyperbolic_Field_Emitter_Programs (нет сущности) — ПО излучателей — `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:567`
- [[arcanum12th-education]] — в текстовых файлах репо НЕ упоминается (0 совпадений).
- [[three-dimensional-time]] — T₊/T₀/T₋ в репо НЕ упоминается.

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`5942aa84`. Префикс `S/` = `sources/research-hub/studies/hyperbolic-saccharomyces/`. Входные данные: `materials/harvest/deep/hyperbolic-saccharomyces.json` (не канон).

Yeast cells were imaged under four conditions (a control and three emitter channels) in three repeated experiments. In the two repeats that have cell counts, channel 17 shows more cells per field than control and channel 21 fewer, and a blind AI scorer agrees on the ordering; the third repeat points the other way. The authors call this a preliminary directional signal, not a confirmed effect; fermentation kinetics, viability and the channel-19 division-rate hypothesis have not been tested.

### Доказано (есть в репозитории)

- Cell count per 100x field (cyto2), cycles 2-3: CH0 112, CH17 205 (+83%), CH19 118, CH21 88 (-21%). Independently recomputed from results/cv_analysis/white_counts.csv joined to data/photos/journal-mapping.csv: same n (82/112/110/94), means 112/205/118/88. (`S/reports/2026-06-09_density-analysis/report_en.md:79`)
- Per-cycle counts reproduce (cycle 2 and 3); CH17 rank 1 and CH21 rank 4 in both cycles that have 100x data. (`S/reports/2026-06-09_density-analysis/report_en.md:106`)
- Occupancy by magnification recomputed from occupancy_full.csv + journal mapping: 10x 0.580/0.608/0.572/0.460, 100x 0.321/0.433/0.342/0.259. (`S/reports/2026-06-09_density-analysis/report_en.md:94`)
- Cycle 1 (occupancy only) reverses the ordering: CH21 0.246 vs control 0.141 (recomputed), CH17 0.189 - the repo documents the sign-flip itself. (`S/reports/2026-06-09_density-analysis/report_en.md:113`)
- Method agreement between cyto2 count, occupancy and blind LLM is strong per field (rho 0.81-0.89, 100x). Reported, not recomputed here. (`S/reports/2026-06-09_density-analysis/report_en.md:138`)
- CH19 thinner/elongated-cell and accelerated-division prediction is not supported on this endpoint batch (cell area -7.6% but all field channels smaller; budding flat). (`S/reports/2026-06-09_density-analysis/report_en.md:201`)
- One sample (2-0-P1: cycle 2, control, nutrient medium, replicate 1) failed/spilled and is excluded; journal-mapping.csv has two blank 0/0 rows for it. It is one sample, not a failed 'group 2'. (`S/reports/experiment_protocol_en.md:106`)
- Image set = 990 files (972 HEIC + 18 PNG); data/photos/manifest.json confirms the split; only 198 carry a date (2026-04-19 / 2026-04-22), 792 are undated. (`S/reports/2026-06-09_density-analysis/report_en.md:6`)
- The analysed batch used no viability stain (researcher-confirmed); it measures cell density only, not live/dead or fermentation. (`S/reports/experiment_protocol_en.md:81`)
- OSF project osf.io/vxkum registered 2026-04-04 (accepted 2026-04-07 per README); the registration DOI is still 'TBD - pending' and not archived. (`S/OSF_PREREGISTRATION.md:13`)

### Заявлено, но не доказано

- Registered/primary programme is fermentation kinetics (rate, gas production, FAI/FDI/FPI indices). No fermentation, gas, OD600 or kinetic data exist in the repo. (`S/archive/README_2026-11-19_pre-showcase.md:66`)
- Planned LME analysis on OD over timepoints. Not run: no OD data, results are descriptive only. (`S/archive/README_2026-11-19_pre-showcase.md:311`)
- 11 hypotheses 'preregistered before data collection'. The in-repo OSF_PREREGISTRATION.md was first committed 2026-06-10 (after data 2026-04-19..22 and the 2026-06-09 report) and itself contains results; the OSF page text itself is not in the repo. (`S/archive/README_2026-11-19_pre-showcase.md:109`)
- A file labelled as the preregistration contains an observed result ('found'), so it is a post-hoc authored mirror, not the frozen April registration text. (`S/OSF_PREREGISTRATION.md:33`)
- README says 'reproducible directional effect'; the report itself says 'not yet a reproducible effect' - README is stronger than its source. (`S/archive/README_2026-11-19_pre-showcase.md:402`)
- RCT, double-blind, simple RNG randomisation, N=25-50, 5 groups. Evidence in repo shows blinding only at scoring; channel attribution comes from a handwritten journal; no randomisation log; CH17+CH19 group is absent from data. (`S/archive/README_2026-11-19_pre-showcase.md:187`)
- Precedent for CH17 'found in blue whale research' - unsourced anywhere in the repo. (`S/archive/README_2026-11-19_pre-showcase.md:204`)
- Confirmation of the CH17/CH21 density signal requires >=5 cycles under one imaging protocol - future work. (`S/reports/2026-06-09_density-analysis/report_en.md:165`)
- OD600 doubling-time curve, budding-index time-course, viability stain and time-lapse are proposed follow-ups, not done. (`S/reports/2026-06-09_density-analysis/report_en.md:203`)
- Roadmap items pending: >=5 cycles, staining/viability, OD600 calibration, full CV pipeline scripts. (`S/archive/README_2026-11-19_pre-showcase.md:709`)

### Статус сейчас

- Status: preliminary results; irradiation/fermentation track 'ongoing'. README 'Last Updated: June 2026'; latest git commits 2026-07-18 (template alignment); single branch main, no tags. (`S/archive/README_2026-11-19_pre-showcase.md:701`)
- Density report v2 (2026-06-09) is the only analysis report; self-classified preliminary, not confirmatory. (`S/reports/2026-06-09_density-analysis/report_en.md:8`)
- Linked patent filing KZ 2025/1095.1 shown as 'Substantive Exam' (an application, not a granted patent; applicant is not stated in this repo). (`S/archive/README_2026-11-19_pre-showcase.md:469`)
- Verified: 2050 tracked files; working tree 2.4 GB, .git 2.3 GB (4.7 GB total on disk). Mostly photos; no LFS pointers. (`S/archive/README_2026-11-19_pre-showcase.md:552`)
- Emitter software lives in a separate repo; this study logs only channel identifiers. (`S/archive/README_2026-11-19_pre-showcase.md:567`)
- data/README.md is stale: states 198 photos / 180 HEIC and 'does NOT attribute photos', contradicting photos/README.md (990) and the journal mapping. (`S/data/README.md:44`)
- Pilot blind runs (24 images, 3 'analysts') presume a methylene-blue-type stain; superseded by researcher confirmation of no stain. Final scoring = llm_full.json, 920 single-pass fields. (`S/results/llm_blind/blind_run_2.json:13`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[asrp-art]] — упоминает: Ecosystem listing only (`S/archive/README_2026-11-19_pre-showcase.md:570`: «| **ASRP.art** | Art & consciousness / Искусство и сознание |»)
- [[uap-reverse-engineering]] — упоминает: Ecosystem listing only (`S/archive/README_2026-11-19_pre-showcase.md:571`: «| **UAP Reverse Engineering** | UAP analysis / Анализ НЛО |»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** OSF_PREREGISTRATION.md: file contains already-obtained results inside 'Key Preregistered Elements'; unclear whether CH19 wording was in OSF before data. → **В репозитории:** git history: the file was first added 2026-06-10 (commit 0461da9), i.e. after data (2026-04-19..22) and the 2026-06-09 report; it lists cell-count/occupancy/LLM as primary outcomes whereas the April README (commit c2367b8, 2026-04-09) listed fermentation outcomes as primary. (`S/OSF_PREREGISTRATION.md:33`) → **Поправка:** Treat in-repo file as a post-hoc mirror; do not cite it as the frozen registration. Primary outcomes registered on 2026-04-04 are unverifiable from the repo (check osf.io/vxkum directly). Add git-provenance sentence to dossier.
- **Было:** Entity page hyperbolic-saccharomyces: edge '--[lab study by]--> arcanum12th-education' (status verified). → **В репозитории:** The only organisation named is Advanced Scientific Research Projects LLP; 'arcanum' has 0 matches in the repo (all text files, incl. en/ru READMEs). (`S/archive/README_2026-11-19_pre-showcase.md:594`) → **Поправка:** Mark the arcanum12th-education edge memory-only/unverified or drop it; entity status 'verified' overstates.
- **Было:** pub-chrono-regulatory / entity: 'дрожжи CH17 +83% в 2 из 3 циклов'. → **В репозитории:** The +83% count exists only in cycles 2-3 (cycle 1 has no 100x/count data); on occupancy cycle 1 reverses the order (CH21 densest, +74%). '2 of 3 cycles' is an ordering claim, not a count replicated in 3 cycles. (`S/reports/2026-06-09_density-analysis/report_en.md:113`) → **Поправка:** Phrase as: count measured in 2 cycles (N=2), cycle 1 (occupancy only) contradicts; not confirmatory.
- **Было:** Dossier was built from text files only (data, scripts, PDFs not read); results CSV/JSON 'not in sparse clone'. → **В репозитории:** Full repo checked: results recomputed from white_counts.csv, occupancy_full.csv + journal-mapping.csv reproduce every headline number (112/205/118/88; per-cycle; occupancy by zone; cell area -12.8/-7.6/-6.1%). Mapping = 81 rows, 967 images, 3 sets, 20-21 groups per channel, confidence high 72 / med 6 / low 3. (`S/reports/2026-06-09_density-analysis/report_en.md:214`) → **Поправка:** Upgrade headline numbers from 'reported' to 'recomputed (arithmetic, not independent imaging validation)'.
- **Было:** Dossier lists blind LLM scoring as the scorer (920 fields) only. → **В репозитории:** results/llm_blind holds two earlier pilot runs (24 images, 6 per channel, '3 independent blind analysts') + KEY.json; they assume a methylene-blue-type stain 'unconfirmed', later superseded by researcher confirmation of NO stain. Pilot meta also states the hypothesis 'field accelerates division -> higher density + more clustering'. (`S/results/llm_blind/blind_run_1.json:11`) → **Поправка:** Add a one-line note: pilots are superseded; do not cite their 'stain' remarks; final = llm_full.json single-pass, temperature 0, neutral filenames (scripts/llm_analysis).
- **Было:** Repo ≈2.4 GB (README line 552) used as size. → **В репозитории:** Tracked tree 2.4 GB; .git adds 2.3 GB (4.7 GB on disk); 2050 tracked files confirmed; single branch main (no other branches/tags); 21 commits 2026-03-28..2026-07-18. (`S/archive/README_2026-11-19_pre-showcase.md:552`) → **Поправка:** Quote 2.4 GB working tree / 4.7 GB incl. history; note data/README.md (198 photos) is stale vs 990.
- **Было:** Dossier: staining formula discrepancy and 'numbers are not physical frequencies' vs journal note. → **В репозитории:** Confirmed and still open: README:100 '0.1% MB + 0.01% sodium citrate' vs README:231 and protocol '0.1 mg/mL in 2% sodium citrate dihydrate'; journal-note.txt:5 'ускорение 19-й частоты' vs README:681 'not physical frequencies'. Neither resolved in the repo. (`S/archive/README_2026-11-19_pre-showcase.md:100`) → **Поправка:** Keep both as open inconsistencies in the dossier; no resolution available.


## Расхождения с памятью
- Память: «дрожжи: кинетика ферментации | Active | CH17 ≈ +83% — предварительно» (`maps/overview.md:98`). Репо: +83% — это счёт клеток на статичных полях 100× в циклах 2–3, не кинетика ферментации; «Staining / OD600 / fermentation outcomes remain pending» (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:237`).
- Память: «CH17 +83% cell count superiority, cycles 2–3, preliminary non-confirmatory» (`maps/clusters/rnd.md:69`). Репо согласно и добавляет то, чего в памяти нет: цикл 1 инвертирует порядок (CH21 +74%), счёт держится на N=2 циклах, CH21 −21%, гипотеза CH19 не поддержана.
- Память: «group-2 был провальным spilled-сэмплом» (`materials/identifiers.md:130`). Репо уточняет: провален один образец `2-0-P1`, а не «группа 2» (`sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:106`).
- Память: «lab arcanum12th.education — 0 хитов в 2051 файле, memory-only» (`maps/clusters/rnd.md:71`). Подтверждаю по текстовым файлам.
- Память: заголовок сущности «Hyperbolic_Field_Yeast_Study» (entities.tsv). Репо: `Hyperbolic_Field_SaccharomycesCerevisiae_Study` (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:514`).
- Память (прочитанные файлы) не содержит OSF osf.io/vxkum, дат 2026-04-04/04-07 и статуса DOI «TBD» — добавление из `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:12`–`:14`.
- Память: каналы «17/19/21 + ch14 мутагенный» (`maps/clusters/rnd.md:190`). Репо: CH14 здесь нет; есть комбинированная группа CH17+CH19 (`sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:93`), которой нет в памяти.
- Память: FBHFS «Экспертиза по существу» (`materials/identifiers.md:49`) — совпадает с `sources/research-hub/studies/hyperbolic-saccharomyces/archive/README_2026-11-19_pre-showcase.md:469`.

## Открытые вопросы
- Что физически различает CH17/CH19/CH21 и откуда взят CH17 («blue whale research»)?
- На каком часу после облучения сняты проанализированные поля (t=0, 12ч, 24ч)? Отчёт не называет таймпоинт.
- Сколько чашек/образцов на условие в каждом цикле (истинное n) и была ли рандомизация по ГСЧ на деле?
- Различаются ли среды N и P — отчёт агрегирует по каналу, эффект среды не показан.
- Идентичен ли текст OSF vxkum файлу `OSF_PREREGISTRATION.md` в части CH19 («count ≈ control»)?
- Почему цикл 1 снят иначе и что в нём с CH19?
- Собраны ли OD600, газообразование, логи DHT11 и где они.
- Проводилась ли группа CH17+CH19.

## Что не прочитано
- `en/README.md`, `ru/README.md` — одноязычные зеркала корневого README.
- `reports/…/report_ru.md`, `reports/experiment_protocol_ru.md` — RU-дубли.
- `data/photos/README.md` — прочитаны сводка и схема; пофайловая инвентарная таблица (≈200 строк) пропущена.
- `archive/README_2026-11-19_pre-showcase.md:1`–`:35` (шапка, бейджи) и глоссарий просмотрены бегло.
- `scripts/llm_analysis/requirements.txt` — без фактов об исследовании.
- Фото, manifest, journal-mapping, CSV/JSON, скрипты, графики — отсутствуют в sparse-клоне.
