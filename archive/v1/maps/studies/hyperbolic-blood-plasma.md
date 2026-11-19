---
title: "Study dossier — Hyperbolic Field Blood Plasma Study / Исследование Плазмы Крови после воздействия Гиперболических Полей"
title_ru: "Досье исследования — Hyperbolic Field Blood Plasma Study / Исследование Плазмы Крови после воздействия Гиперболических Полей"
type: moc
lang: ru
source: "sources/research-hub/studies/hyperbolic-blood-plasma/README.md"
related: ["[[hyperbolic-blood-plasma]]", "[[fbhfs-patent]]", "[[pub-chrono-regulatory]]"]
status: draft
updated: 2026-11-19
---
# Hyperbolic Field Blood Plasma Study / Исследование Плазмы Крови после воздействия Гиперболических Полей

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study/blob/main/guide/FIGURES.md)

> История и смысл: [hyperbolic-blood-plasma](../stories/hyperbolic-blood-plasma.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть
Репозиторий документирует эксперимент, в котором плазму крови 7 доноров делили на контроль и две пробы, помещённые на излучатели «гиперболического поля» в режимах «канал 19» (заявлен как «ускорение времени») и «канал 21» («замедление времени»), после чего пробирки фотографировали смартфоном. Гипотеза: поле сдвигает динамику свёртывания (канал 19 — быстрый цикл сгусток→лизис, канал 21 — задержанное, но плотное свёртывание). Вся доказательная база — анализ 101 фотографии классическим CV, zero-shot/probe-моделями и несколькими LLM-vision провайдерами; биохимии в отчётах нет. Сами отчёты называют сигнал «suggestive / not proof», тогда как корневой README и issue-документы подают его как «Hypothesis Supported» и «statistically significant».

## Статус и хронология
- Статус репо: «Active Research», последнее обновление 26 March 2026 — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:474`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:475`; data hub «Version 4.0», 2026-03-26 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/data/README.md:156`.
- Период эксперимента: Jan 24 — Feb 7, 2026 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/data/README.md:24`; семь сессий по одному донору: 2026-01-24, 01-28, 01-29, 01-30, 01-31, 02-01, 02-07 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/README.md:69`–`:75`.
- Пре-регистрация: OSF project osf.io/8q42f, DOI 10.17605/OSF.IO/GWA9E, дата 25 января 2026, тип «OSF Preregistration» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:108`–`:111`; архив Internet Archive `osf-registrations-gwa9e-v1` — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:20`.
- Название регистрации общее, не «plasma»: «Chrono-Regulatory and Biochronal Therapeutics: A Framework for Temporal Regulation in Human Physiology» — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:15`.
- Протокол-резюме «извлечён из транскриптов эксперимента (Feb 12, 13, 17, 2026)» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:36`.
- Отчёты: 2026-02-25 (ASRP Science-LLM v0.5, CV+ML) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:3`–`:5`; 2026-02-26 v2.0 (Claude Opus 4.6) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:3`–`:4`; 2026-03-12, обновлён 03-13, v5.1 (5 LLM-провайдеров) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:3`–`:5`; 2026-03-14 (CV/ML) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:3`.
- Шестой отчёт (биохимия) — «In Progress» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:273`.
- Кто вёл: Valeria Ovseannicova — CBE, Chief Researcher & Head of Experimental Work, автор экспериментальной программы — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:287`; Denis Banchenko — CEO / Program Director — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:288`; Mykhailo Kapustin — CTO, IT/AI infrastructure — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:289`; Kyryl Zmiienko — Chief AI Engineer, neural-network / multi-LLM анализ — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:290`; Alexandr Ovsyannikov — Head Hardware Engineer — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:291`.
- Коллабораторы: Ivan Savelyev (ASRP.science, Science Director / Editor-in-Chief) — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:297`; Olesya Chirkova (SASU Point Rouge France, Independent Researcher / Blood Plasma Specialist) — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:298`.
- Контрибьюторы OSF (7 имён, включая перечисленных выше) — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:16`.
- Все 9 issue открыты; публикация (#8) — на Ivan Savelyev, «слепой протокол» (#7) — на Kyryl Zmiienko, расширение до 30 доноров (#4) — Low — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:306`–`:314`.
- План публикации: черновик 1–30 марта 2026 … «Expected Publication: April-May 2026» — `sources/research-hub/studies/hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:25`, `:50` (план; факта публикации в репо нет).

## Дизайн и протокол
- 7 доноров; кровь → центрифуга 2000 RPM, 5 мин → плазма — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:4`.
- Плазма из 4 пробирок объединяется и делится на 4 пробы: 2 контроля (не облучались, стояли в 1.5 м от излучателей), 1 проба в излучателе канала 19, 1 — канала 21 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:5`–`:8`.
- Облучение ~1 ч 12 мин; объём 1 мл (иногда 1.5 мл); температура 17°C «constant (smart home system)» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:9`–`:11`.
- Каналы: ch0 — контроль; ch19 — «time acceleration»; ch21 — «time deceleration» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:14`–`:16`. Канал 17 в плазме не использовался (см. «Ограничения»).
- ID образца `{channel}.{patient}.{number}` — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:388`–`:396`.
- Съёмка: камера смартфона (HEIC→JPG), LED-подсветка снизу, стеклянные пробирки — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:19`–`:22`.
- Место: «ASRP Biomedical Research Laboratory (collaboration with independent laboratory)» — `sources/research-hub/studies/hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md:133`.
- Зарегистрированный дизайн: mixed (between + within), 5–10 доноров → 30–60 аликвот; первичные исходы — время образования фибринового сгустка и скорость его деградации; ANOVA, p < .05 двусторонний, Tukey-Kramer; «data analysts blinded» — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:31`–`:35`, `:18`.
- Слепота в LLM-анализе (с 2026-03-12): метки «Sample A/B/C», фиксированное отображение 0→A, 19→B, 21→C — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:53`, `:57`.
- Единица сравнения в поздних отчётах: 19 триплетов (control/ch19/ch21) от 5 доноров; шанс 33.3% — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:16`, `:39`–`:45`.
- Статистика в отчётах: односторонний биномиальный тест против 33.3% — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:222`.

## Данные и артефакты
- По тексту репо: 101 фото, 11 PDF-протоколов (~637 MB), 7 папок patient-01…07 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/README.md:77`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:255`.
- Категории фото: 40 размеченных одноканальных (13 контроль / 14 ch19 / 13 ch21), 15 одноканальных с каналом, выведенным из EXIF (один донор), 34 многоканальных (75 пробирок), 12 неклассифицированных — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:168`–`:171`.
- В CV/ML-отчёте — 67 одноканальных размеченных (24/23/20) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:26`–`:29`.
- Заявлены: `processed/en/all_patients.json`, `results/` (~50 прогонов LLM, API-логи), `scripts/llm_analysis`, `scripts/cv_analysis`, ноутбук `cv_analysis.ipynb` (42.9 MB) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/README.md:41`–`:59`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:256`.
- «Imported from the original working repository (HyperbolicField-BloodPlasma-Study)» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/README.md:5`.
- В sparse-клоне НЕТ: фото, PDF, JSON, скриптов, результатов, графиков — только .md/.txt. Числа в отчётах перепроверить по данным отсюда нельзя.
- Биохимических данных (фибриноген, D-димер, PT, APTT) в прочитанных файлах нет — только утверждения в issue #5.

## Результаты — как заявлено в репозитории
- Среднее число сгустков (SAM-2 + OpenCV, 40 одноканальных фото): контроль 8.92, ch19 5.64 (−36.8%), ch21 8.69 (−2.6%) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:75` — **измерено** (автоматически; см. оговорку о стеклянных артефактах).
- Общая площадь сгустков: 0.90% / 0.52% (−42.2%) / 0.58% (−35.3%) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:76` — **измерено**.
- GLCM contrast 4.12 / 5.26 (+27.6%) / 4.16; edge density 0.0016 / 0.0012 / 0.0034 (+112.5%) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:110`, `:112` — **измерено**.
- «ch19 выглядит старше, ch21 моложе» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:137`, `:139` — **интерпретация**.
- Claude Opus 4.6, неслепой, пофотно: фото со сгустками 62% / 71% / 54% (40 размеченных) и 65% / 78% / 41% (55 с EXIF-выведенными) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:89`, `:101` — **измерено (LLM-оценка, не слепая)**.
- Лизис: ровно одна фотография из 101 (ch19, один донор) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:150`; README подаёт это как «Lysis Cases 0 / 1 (only channel) / 0» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:133` — **измерено (n=1)**.
- Слепой сравнительный LLM (доля «ch19 = самый свернувшийся», шанс 33.3%): Gemini 2.5 — 11/19 = 57.9% (1 прогон); Mistral 44.4% (512px); Perplexity 36.4%; Groq 33.3%; GPT-5 23.6% (3 прогона каждый) — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114`–`:119` — **измерено**.
- Слепой batch (5 доноров × 3 фото): GPT-5 46.7%, Perplexity 53.3%, вместе 15/30 = 50.0% — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:207`–`:209` — **измерено**.
- Эффект праймминга меток: Perplexity 53% ch19 вслепую → 0% при раскрытых метках на тех же изображениях — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:296` — **измерено**; вывод «Unblinded LLM analysis is unreliable» — `:300` — **интерпретация**.
- Биномиальный тест: Gemini 11/19 → p = 0.027; DINOv2-large probe 9/19 = 47.4% → p = 0.1462 «not significant» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:233`, `:226` — **измерено**.
- Zero-shot CV: SigLIP2-base 31.6%, SigLIP2-SO400M 26.3%, BiomedCLIP 36.8% — «at or below the 33% chance baseline» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:159`–`:163` — **измерено**.
- Кроп плазмы (SAM-2/HSV) убирает сигнал: 47.8% → 34.3% / 32.8% — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:276`–`:278` — **измерено**; «Tube context carries signal» — `:289` — **интерпретация**.
- Итог отчёта: «suggestive but inconclusive» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:253` — **предварительно**.
- README: «This is not proof of effect, but reproducible signal across different models» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:448` — **интерпретация**.
- Issue #1: «Hypothesis Supported» — `sources/research-hub/studies/hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md:482` — **интерпретация**.
- Issue #5 («Preliminary results»): фибриноген ↔ площадь сгустка r = 0.72; повышенный D-димер только в канале 19 — `sources/research-hub/studies/hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_5_UPDATED.md:179`, `:182` — **предварительно, без данных/n/метода в репо**.
- Расширение до 30 доноров, биохимия, time-lapse, гематолог-валидатор — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:311`, `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:152`–`:156` — **план**.

## Ограничения и оговорки
Заявленные самим репо:
- Малая выборка: 7 доноров, 41 набор сравнения — «Not sufficient for formal statistical significance testing» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:364`.
- Нет человеческой разметки: «No hematologist review» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:370`.
- 2 донора на антибиотиках; нестандартные ракурсы; авто-настройки камеры; нет биохимии — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:143`–`:148`.
- DINOv2-эмбеддинги кодируют свет/позицию/фон — сигнал может быть не про коагуляцию — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:251`.
- Версии 1.0–3.0 LLM-отчёта считались на картинках, ошибочно ужатых до 512×512 — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:9`; Mistral так и остался на 512px — `:365`.
- Слепой Gemini — это `gemini-2.5-flash-lite`, неслепой — `flash` — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:367`.

Внутренние несостыковки (найдены при чтении):
- Заголовочные −37% / −42% взяты из CV-детектора, который отчёт от 02-26 сам бракует: «95%+ false positive rate … IoU = 48%» и «Counter-intuitive results; detects glass artifacts» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:228`, `:229`; при этом README держит их в KEY RESULTS — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:131`–`:132`, а issue #8 называет «Statistically significant findings ready for publication» — `sources/research-hub/studies/hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:317`.
- Знак эффекта ch19 противоположен в разных методах (CV: сгустков меньше; LLM: сгустков больше), и оба читаются как подтверждение «ускорения» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:78` vs `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:379`.
- «Statistical Significance p = 0.027 (Gemini) — Significant» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:84`: это один прогон, 19 вердиктов, односторонний тест, одна модель из ~10 сравнений без поправки; остальные слепые провайдеры — на уровне шанса (`…/2026-03-12_comparative-llm-analysis/report_en.md:117`–`:118`).
- «Preregistered before data collection» — `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:3`, но регистрация датирована 25 января 2026 (`:14`), а первый донор — 2026-01-24 (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/README.md:69`).
- Зарегистрированные первичные исходы (время образования / скорость деградации сгустка, ANOVA) в отчётах не измеряются; вместо них — доли «побед» на фото.
- «Analysts blinded» (OSF) vs первый LLM-анализ: «Not blinded» — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:244`; строка README «Photos with Clots 62-65% / 71-78% / 41-54%» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:130`) — именно из неслепого прогона.
- «Samples 40+ single-channel» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:80`) vs «Total Samples 33» (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/data/README.md:23`); 40 — это число фото, не образцов.
- Многоканальных фото: 24 (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:33`) vs 34 (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:170`) vs «61 excluded» (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:39`).
- «Time-lapse: 1 кадр / 5 мин, 24–48 ч, ~500–1000 кадров на образец» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:159`–`:162`) несовместимо с итогом 101 фото; time-lapse числится и как рекомендация на будущее (`…/2026-02-25_ai-analysis/report_en.md:156`).
- Issue #5 сообщает биохимические корреляции, а ограничения issue #1 и отчёта 02-25 — «No biochemical data» (`…/ISSUE_1_UPDATED.md:505`).
- Отчётов «5 complete, 1 in progress» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:53`) vs «4 complete + 1 in progress» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:258`).
- README называет дрожжевое исследование «shared CH17/19/21» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:345`), хотя в плазме канал 17 не применялся.
- Статус патента здесь «Filed / Подан» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:351`.

## Связи с экосистемой ASRP
- [[fbhfs-patent]] — исследование «использует технологию, защищённую патентом» KZ 2025/1095.1 — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:90`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:351`
- [[osf]] — пре-регистрация osf.io/8q42f, DOI 10.17605/OSF.IO/GWA9E — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:108`
- [[valeria-ovseannicova]] — главный исследователь, автор программы и методологии — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:287`
- [[denis-banchenko]] — директор программы, соавтор технологии — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:288`
- [[mykhailo-kapustin]] — IT/AI-инфраструктура, системы данных — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:289`
- [[kyryl-zmiienko]] — нейросетевой / multi-LLM анализ; исполнитель issue «Blind analysis protocol» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:290`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:308`
- [[alexander-ovsyannikov]] — главный инженер по аппаратной части (возбуждение излучателей) — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:291`
- [[ivan-savelev]] — научный директор ASRP.science; подготовка peer-review публикации — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:297`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:307`
- [[asrp-science]] — аффилиация Savelyev — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:297`
- [[hyperbolic-saccharomyces]] — «companion study», OSF osf.io/vxkum; наследует семантику каналов 19/21 — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:345`, `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:45`
- [[hyperbolic-daat-crystal]], [[hyperbolic-agricultural]] — соседние репо семейства — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:342`, `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:343`
- [[channel-19-21-taxonomy]] — 0 = контроль, 19 = «ускорение», 21 = «замедление» — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:392`–`:394`
- [[asrp-too-pnir-kazakhstan]] — организация в контактном блоке README (владение ИС не заявлено) — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:361`
- Olesya Chirkova (нет сущности) — независимый исследователь, специалист по плазме, SASU Point Rouge France — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:298`
- ASRP Science-LLM v0.5 (нет сущности) — аналитическая система первого отчёта — `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:4`
- Hyperbolic_Field_Emitter_Programs (нет сущности) — ПО управления излучателями — `sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:344`
- [[three-dimensional-time]], [[garry-nolan]], [[cortical-labs]], [[ecp-2026-04-04-session]] — в текстовых файлах этого репо НЕ упоминаются (grep по T₊/Nolan/Cortical/ECP — 0 совпадений).

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`64ab1a66`. Префикс `S/` = `sources/research-hub/studies/hyperbolic-blood-plasma/`. Входные данные: `materials/harvest/deep/hyperbolic-blood-plasma.json` (не канон).

A pilot of seven plasma donors, photographed after exposure to two field settings and an untreated control, with 101 images scored by computer-vision and AI vision models. The authors' own CV report calls the best result suggestive but inconclusive, and blinded AI scorers agree only weakly (best 11 of 19 triplets, not robust to multiple testing). No clotting-time or biochemical measurements are in the repository; treat it as hypothesis-generating, not as evidence that the field affects coagulation.

### Доказано (есть в репозитории)

- Dataset as built: 7 donors, 101 photographs, 11 PDF protocols; the 101 reconcile with per-donor analysis.json (13+25+16+4+10+3+30). (`S/original_research/README.md:77`)
- Blinded Gemini comparative run: 11 of 19 triplets picked the sample that is channel 19 (re-counted from raw results.json: B=11, A=5, C=3). (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114`)
- No computer-vision model reaches p<0.05 on the 19 triplets; zero-shot models sit at or below chance (26-37%). (`S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:231`)
- Cropping to the plasma removes the DINOv2 signal (47.8% full photo -> 34.3% SAM-2 crop): signal is tube context, not liquid. (`S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:277`)
- Prompt-label priming is real in the data: same photos, blinded 53% ch19 vs unblinded 0% ch19 (Perplexity batch). (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:296`)
- The repo itself rejects its CV clot detector (source of the -37%/-42% headline): 95%+ false positives, detects glass artefacts. (`S/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:228`)
- Exactly one photograph of 101 shows lysis (one donor, channel 19) - an n=1 observation. (`S/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:150`)
- Earlier LLM report versions (1.0-3.0) were computed on images wrongly downscaled to 512x512; Mistral stayed at 512px. (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:9`)
- Blinding label order is fixed, not randomised (A=control, B=ch19, C=ch21); no shuffle/seed anywhere in llm_analysis, so letter-position bias is confounded with channel (Gemini picked B 11/19). (`S/original_research/scripts/llm_analysis/data.py:18`)
- Authors' own verdict on the best CV result: suggestive but inconclusive (p=0.15 on 19 sets). (`S/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:253`)

### Заявлено, но не доказано

- Issue #1 declares the hypothesis supported although its analysis is unblinded CV/LLM descriptives with no inferential test. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_1_UPDATED.md:482`)
- Root README lists p = 0.027 (Gemini) as 'Significant' in KEY METRICS: one run, 19 verdicts, one-sided, uncorrected; exact binomial for 11/19 vs 1/3 is 0.024, not 0.027. (`S/archive/README_2026-11-19_pre-showcase.md:84`)
- Issue #8 calls the CV-detector numbers 'statistically significant findings ready for publication' - no test behind -37%/-42%. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:317`)
- Peer-reviewed publication timeline (April-May 2026) is a plan; repo contains no manuscript and no submission record. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:50`)
- OSF text says registered before data collection, but dated 25 Jan 2026 while donors session is 24 Jan 2026. (`S/OSF_PREREGISTRATION.md:3`)
- Biochemistry (fibrinogen r=0.72, D-dimer only in ch19) is reported as preliminary with no data, n or method; data folders are marked planned and absent. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_5_UPDATED.md:179`)
- Time-lapse imaging 1 frame / 5 min for 24-48 h is documented as the system used, but the dataset is 101 stills; time-lapse is also listed as a future recommendation. (`S/archive/README_2026-11-19_pre-showcase.md:159`)
- 'Time acceleration' / 'time deceleration' are channel labels only; no frequency, power or geometry of the emitters is given anywhere in the repo. (`S/original_research/reports/experiment_protocol_en.md:15`)
- README presents multi-model agreement as 'reproducible signal' although most blinded runs are at/below chance (GPT-5 23.6%, Groq 33.3%). (`S/archive/README_2026-11-19_pre-showcase.md:448`)
- 03-12 report concludes ch19 is consistently most coagulated; its own aggregate table shows GPT-5 23.6% and Groq 33.3% (only 'blinding-stable' providers are counted). (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:379`)
- Informed consent and donor screening (no antibiotics 14 d) are specified in the protocol issue; no consent artefact is in the repo and the protocol summary admits 2 donors on antibiotics. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_3_UPDATED.md:33`)
- Root README: 'uses technology protected by patent' - KZ 2025/1095.1 is an application (applicants are individuals), not a granted patent; the repo itself says only Filed. (`S/archive/README_2026-11-19_pre-showcase.md:90`)
- Expansion to 30 donors (issue #4) is a plan, priority Low. (`S/archive/README_2026-11-19_pre-showcase.md:311`)

### Статус сейчас

- Repo self-declares Active Research, content last updated 26 March 2026 (last git commit 2026-07-18 is template/PII hygiene, not content). (`S/archive/README_2026-11-19_pre-showcase.md:474`)
- All listed GitHub issues, incl. #9 patent application (Critical), are Open; only #1 and #3 documents are marked Complete. (`S/archive/README_2026-11-19_pre-showcase.md:306`)
- Biochemical analysis is 'in progress / in production' (6th report). (`S/archive/README_2026-11-19_pre-showcase.md:273`)
- Data hub is version 4.0 (2026-03-26). (`S/original_research/data/README.md:156`)
- Target venue is ASRP.science (own journal); manuscript status 'In Production'. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:387`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[hyperbolic-emitter-programs]] — упоминает: Emitter control software; no code or settings imported here. (`S/archive/README_2026-11-19_pre-showcase.md:344`: «| 4 | **Emitter Programs** |»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** Dossier: данные, скрипты и PDF не читались; в sparse-клоне нет фото/PDF/JSON/скриптов. → **В репозитории:** Full tree is present: 553 tracked files (104 jpg + 98 HEIC, 83 png, 11 PDF 19.7-93.5 MB, ~13.8k lines of Python, 102 per-photo ML JSON, 47 LLM result JSON, 871 API-log lines, a 42.9 MB notebook). README numbers (101 photos, 40 single-channel 13/14/13) reconcile with analysis.json. (`S/original_research/README.md:35`) → **Поправка:** Rewrite 'Данные и артефакты' from the real tree; claims about counts can now be marked measured.
- **Было:** Dossier §Дизайн: облучение ~1 ч 12 мин. → **В репозитории:** Per-donor logs give 68-94 min windows (4 donors with both stamps; 2 donors only an end time); issue #1 says 35-40 min per channel, issue #3 says 30 min. (`S/original_research/data/patient-NN/en/README.md:15`) *(PDF/не сверено)* → **Поправка:** State protocol drift: 1h12 (summary) vs 30 / 35-40 min (issues) vs 68-94 min (logs).
- **Было:** Dossier: протокол 2000 RPM 5 мин; про состав пробирок и скрининг молчит. → **В репозитории:** Issue #3 (status Complete) prescribes EDTA tubes, 3000 rpm 10 min, 30 min exposure, no antibiotics; issue #1 says anticoagulant-free tubes; data logs say 2000 rpm 5 min; summary says 2 donors on antibiotics. EDTA plasma would not clot unaided. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_3_UPDATED.md:36`) → **Поправка:** Add 'protocol documents disagree' bullet; mark tube/anticoagulant type NOT VERIFIED.
- **Было:** Memory entity page: 'один оператор (V. Ovseannicova)'. → **В репозитории:** Program hub lists an external plasma specialist for laboratory execution, blood collection, centrifugation and equipment provision; Ovseannicova is lead/experimental design. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_2_UPDATED.md:37`) → **Поправка:** Drop 'single-operator'; attribute lab execution to the external collaborator (no new facts needed).
- **Было:** Dossier open question: время от облучения до фото не приведено. → **В репозитории:** Answerable from analysis.json: nearly all photos fall in one session (per-donor spans omitted). On the same clock, photos precede/overlap irradiation for donors (per-donor times omitted). A +3 h EXIF-vs-protocol clock offset would reconcile all, but none is documented. (`S/original_research/data/patient-NN/en/README.md:15`) *(PDF/не сверено)* → **Поправка:** Add 'clock reconciliation unverified' to open questions; do not claim a coagulation time axis.
- **Было:** Dossier: 24 vs 34 multi-channel photos is an unresolved inconsistency. → **В репозитории:** Reconciles: analysis.json gives 40 labelled single + 24 multi + 37 with no parsed sample; 37 = 15 EXIF-inferred + 12 unclassified + 10 multi-tube photos enriched from README (24+10=34). (`S/original_research/reports/experiment_protocol_en.md:33`) → **Поправка:** Replace 'несостыковка' with the reconciliation (arithmetic inference, marked).
- **Было:** Dossier/entity: p=0.027 'один прогон... не выдерживает поправки'. → **В репозитории:** Raw results.json confirm gemini-2.5-flash-lite, 11 B / 5 A / 3 C; blind order is fixed A=ctrl B=ch19 C=ch21 (position-B preference is indistinguishable from ch19); exact one-sided binomial p=0.024 (report: 0.027). (`S/original_research/scripts/llm_analysis/data.py:18`) → **Поправка:** Add position-confound as a named limitation next to the multiplicity caveat.
- **Было:** Dossier lists internal contradictions but not these. → **В репозитории:** (a) 02-25 text says ch19 has the highest lysis score but its table gives ch21 0.626 > ch19 0.595; (b) 03-12 section 7.2 claims CH19>CH21>Control while its Gemini row has control 26.3% > ch21 15.8%, and the 02-26 report orders Ch19>Control>Ch21; (c) issue #5 lists fibrinogen as 'In Progress' yet reports r=0.72, and PT/APTT 'Complete' with data folders '(planned)'. (`S/original_research/reports/2026-02-25_ai-analysis/report_en.md:99`) → **Поправка:** Append as 'internal inconsistencies' (3 bullets) with the quoted lines.
- **Было:** Dossier: 'LLM-vision провайдеры', Claude Opus 4.6 как участник; '8 LLM + CV'. → **В репозитории:** Comparative/batch blinded runs use 5 providers (GPT-5, Groq Llama-4-Scout, Gemini flash-lite, Perplexity sonar-pro, Mistral Pixtral-2411); Claude was used only in the unblinded 02-26 pass; providers.py lists claude-sonnet-4-6, not Opus; Mistral is quoted as 44.4% (comparative) and 49.5% (combined). (`S/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:5`) → **Поправка:** Split providers into blinded (5) vs unblinded; fix model names.
- **Было:** Memory pub-chrono-regulatory: статья онлайн с 2026-07-19 (DOI 10.66082/asrp-2026-003) с плазмой 7 доноров; dossier: 'плановый срок прошёл без следов'. → **В репозитории:** Repo never mentions the article, DOI, ASRP Science release or the memory-level claims (grep 0 hits); issue #8 still 'In Production' with April-May 2026 window; study docs frozen at 26 March 2026. (`S/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/Hyperbolic_Field_BloodPlasma_Study/ISSUE_8_UPDATED.md:3`) → **Поправка:** Link dossier -> pub-chrono-regulatory explicitly; note repo is stale vs publication, and check article's numbers against reports.


## Расхождения с памятью
- Память: «воспроизв. Ovseannicova single-operator → драйвер входа к Cortical Labs; анализ Zmiienko; T₊/T₀/T₋ фото → Nolan; ECP-2026-04-04» (`maps/clusters/rnd.md:65`–`:66`, с пометкой graph-only). Репо: ни Nolan, ни Cortical, ни ECP, ни T₊/T₀/T₋ в текстах нет; данные собраны 24 января — 7 февраля 2026 (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/data/README.md:24`), т.е. датасет не может быть «ECP-2026-04-04». Подтверждает пометку памяти и добавляет несовпадение дат.
- Память: таксономия каналов «17/19/21 + ch14 мутагенный; применяется в blood-plasma» (`maps/clusters/rnd.md:190`). Репо: в плазме только 0/19/21 (`sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:14`–`:16`); каналов 17 и 14 в протоколе нет.
- Память: «README quantitative-forward: p=0.027, −37%/−42%/+28%/+113% effects» (`maps/clusters/rnd.md:68`). Репо добавляет: −37%/−42% получены детектором с «95%+ false positive rate» (`…/2026-02-26_llm-vision-analysis/report_en.md:228`); p=0.027 — один прогон на 19 триплетах, а итог CV-отчёта — «suggestive but inconclusive» (`…/2026-03-14_cv-ml-analysis/report_en.md:253`).
- Память: «плазма крови под H-полем | Active» без n (`maps/overview.md:97`). Репо: n = 7 доноров, 101 фото, 19 триплетов от 5 доноров.
- Память: FBHFS — «Экспертиза по существу» (`materials/identifiers.md:49`). Репо: «Filed / Подан» (`sources/research-hub/studies/hyperbolic-blood-plasma/archive/README_2026-11-19_pre-showcase.md:351`) — память это расхождение уже фиксирует (`maps/clusters/rnd.md:213`).
- Память: «журнальных публикаций НЕТ» (`maps/publication-lineage.md:47`). Репо согласно: «1 in preparation» (`…/ISSUE_2_UPDATED.md:155`), плановый срок апрель–май 2026 прошёл без следов публикации.
- Память: Olesya Chirkova — консультант «Blood plasma methodology» в agricultural (`maps/clusters/rnd.md:63`). Репо добавляет аффилиацию SASU Point Rouge France и статус OSF-контрибьютора.
- Память не отмечает, что OSF-регистрация датирована днём позже первой сессии.

## Открытые вопросы
- Что физически такое «канал 19/21» (частота, мощность, геометрия излучателя)? В репо только ярлыки.
- Как T₊/T₀/T₋ соотносится с каналами 19/0/21 — в этом репо не сказано вовсе.
- Была ли рандомизация проб по каналам и кто знал назначение при съёмке? Контроль стоял в 1.5 м от излучателей — экранирование/плацебо-излучатель не описаны.
- Время от облучения до каждой фотографии (ось времени свёртывания) — не приведено в отчётах.
- Существуют ли биохимические измерения из issue #5 (n, прибор, даты)?
- Что именно лежит в OSF-регистрации (общий framework или протокол плазмы) и совпадает ли с резюме в репо?
- Подана/опубликована ли статья; был ли привлечён гематолог.
- Реальна ли time-lapse съёмка 24–48 ч.

## Что не прочитано
- `original_research/data/patient-0X/{en,ru,photos}/README.md` и копии под `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/…/original_research/data/` — пер-донорные протоколы и описания фото; не читались намеренно (персональные/медицинские данные доноров), взяты только агрегаты.
- RU-зеркала отчётов и протокола (`report_ru.md`, `experiment_protocol_ru.md`), `original_research/ru/README.md` — дубли EN.
- `ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/…/README.md` — копия корневого README; `ISSUE_3_UPDATED.md` целиком и большая часть `ISSUE_1/2/6/8` — прочитаны выборочно (гипотеза, дизайн, ограничения, результаты, сроки).
- Приложения A–D отчёта 2026-02-26 (пофотные описания) — пропущены.
- `scripts/llm_analysis/requirements.txt` — не содержит фактов об исследовании.
- Данные, скрипты, JSON, PDF, графики — отсутствуют в sparse-клоне.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Time as Medicine: Prospective ASRP Research in Biomedicine](../../sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/) — school, популярно излагает
<!-- materials:end -->
