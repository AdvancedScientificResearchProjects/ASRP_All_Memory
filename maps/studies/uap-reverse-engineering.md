---
title: "Study dossier — UAP REVERSE ENGINEERING STUDY / ИССЛЕДОВАНИЕ ПО РЕВЕРС-ИНЖИНИРИНГУ НАЯ (Reverse Engineering Hub)"
title_ru: "Досье исследования — UAP REVERSE ENGINEERING STUDY / ИССЛЕДОВАНИЕ ПО РЕВЕРС-ИНЖИНИРИНГУ НАЯ (Reverse Engineering Hub)"
type: moc
lang: ru
source: "sources/research-hub/studies/uap-reverse-engineering/README.md"
related: ["[[uap-reverse-engineering]]", "[[ecp-2026-04-04-session]]", "[[vadim-chernobrov]]", "[[bob-lazar]]"]
status: draft
updated: 2026-11-19
---
# UAP REVERSE ENGINEERING STUDY / ИССЛЕДОВАНИЕ ПО РЕВЕРС-ИНЖИНИРИНГУ НАЯ (Reverse Engineering Hub)

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/FIGURES.md)

> История и смысл: [uap-reverse-engineering](../stories/uap-reverse-engineering.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

Пути ниже даны относительно `sources/research-hub/studies/uap-reverse-engineering/` (сокращённо `S/`).

## Суть
Термины ECP и «перципиент» — [glossary](../../materials/glossary.md); связи с DoE/LANL/Stanford держатся только на графе — [threads/uap-graph-only-edges](../threads/uap-graph-only-edges.md).

Репозиторий — не одно исследование, а «Хаб реверс-инжиниринга»: многотрековая программа из 11 треков (S/archive/README_2026-11-19_pre-showcase.md:74-76, 92-105). Только Трек 1 — собственный эксперимент (артефакт UAP-FRAG-001: 3 перципиента ECP + AI/CV-конвейер). Остальные треки — компиляции внешнего материала (интервью Лазара и Черноброва, интервью JINR, PURSUE-рассекречивания, архив Герштейна, каталог литературы, корпоративная генеалогия EG&G→Amentum, дело 11 учёных) плюс методологический слой Банченко (OSINT-пайплайн, таксономия происхождения НАЯ). Центральная рамка — рабочая гипотеза Дениса Банченко, что ECP-артефакт относится к «темпоральной» категории (S/analysis/uap-taxonomy.md:70, 116). Хаб прямо заявляет, что все выводы предварительны, а сходимости архивов — не взаимное подтверждение (S/archive/README_2026-11-19_pre-showcase.md:640-643; S/analysis/cross-archive-synthesis.md:195).

## Статус и хронология
- Статус хаба: ACTIVE, бейдж «Active/Preliminary», версия 3.0 «Hub structure», обновлено июль 2026 — S/archive/README_2026-11-19_pre-showcase.md:22, 645-647.
- Сессия ECP-2026-04-04 (завершена), протокол ECP v2.0 от 2026-04-06 — S/archive/README_2026-11-19_pre-showcase.md:148, 156; S/experiments/protocol_ecp.md:179.
- Таксономия НАЯ записана с голосового/рабочего сеанса Банченко 2026-04-06 — S/analysis/uap-taxonomy.md:3, 15-17.
- OSINT-методология: рабочие заметки Банченко, зафиксированы 2026-04-26 — S/archive/README_2026-11-19_pre-showcase.md:288; S/osint-intelligence-analysis/analysis/signature-methodology.md (source-фрейм), S/osint-intelligence-analysis/README.md:19.
- Сканы HSP двух публичных руководителей Amentum — 2026-04-26 — S/corporate-economic-analysis/README.md (раздел Status framing).
- Дело 11 учёных: консолидация ФБР 2026-04-19 (по публичным источникам) — S/archive/README_2026-11-19_pre-showcase.md:298-300.
- PURSUE Release 01 — 2026-05-08 (161 запись), Release 02 — 2026-05-22 (64 записи), всего 225 — S/archive/README_2026-11-19_pre-showcase.md:104, 374-376.
- Интервью JINR: записано 2021-09-28, опубликовано ASRP.media 2025-12-09 — S/archive/README_2026-11-19_pre-showcase.md:265; S/dubna-element-115-analysis/README.md:7.
- OSF-препрегистрация: «To be determined / Уточняется», ID нет — S/archive/README_2026-11-19_pre-showcase.md:543-548.
- Патент: «No patent filing yet — this study is exploratory» — S/archive/README_2026-11-19_pre-showcase.md:552-554.
- Курс на Arcanum-12: «в разработке, ожидает подтверждения страницы курса» — S/archive/README_2026-11-19_pre-showcase.md:388-390.
- Внутренняя несогласованность: «All eleven tracks are now available» (S/archive/README_2026-11-19_pre-showcase.md:106) vs RU «Все десять активных треков… (трек 10 зарезервирован)» (S/archive/README_2026-11-19_pre-showcase.md:108), при этом Трек 10 в таблице «Available» (S/archive/README_2026-11-19_pre-showcase.md:103).

## Дизайн и протокол
Структура (каталоги и число файлов в sparse-клоне, всего 967 текстовых): war-gov-pursue-archive 524 (Трек 11), gershtein-archive 141 (Трек 10), chernobrov-archive 110 (Трек 3), bob-lazar-archive 55 (Трек 2), uap-scientific-publications 49 (Трек 9), corporate-economic-analysis 36 (Трек 7), people-analysis 16 (Трек 6), dubna-element-115-analysis 13 (Трек 4), reports 6, analysis 5, osint-intelligence-analysis 5 (Трек 5), experiments 3, data/graph/pipeline по 1.

Трек 1 (единственный экспериментальный):
- Три конвейера: AI-анализ, архивный/сравнительный, ECP (S/archive/README_2026-11-19_pre-showcase.md:116-120).
- Участников ECP: 3 (S/archive/README_2026-11-19_pre-showcase.md:149; S/analysis/ecp_validation_report.md:34-41); имена в досье не приводятся (PII).
- Ослепление: референс раскрыт руководителем программы ПОСЛЕ сбора ответов (S/analysis/ecp_validation_report.md:27); один перципиент видел объект ранее и имел минимальный контекст («нашли в степи»), двое других слышали предыдущие ответы в групповом звонке — S/analysis/ecp_validation_report.md:36-43; S/analysis/cross_comparison.md:107.
- Модератор — Кирилл Змиенко (Chief AI Engineer); источник референса — Банченко — S/analysis/ecp_validation_report.md:40-41.
- AI-конвейер: 10 стадий (GroundingDINO, SAM2, DINOv2, SigLIP2, EfficientAD, CLIP, Depth-Anything-V2) — S/pipeline/README.md (таблица Stages). Исходное фото data/raw/UAP-FRAG-001.jpg требуется, но отсутствует (S/pipeline/README.md, раздел Running).
- Протокол AI v3.1, ECP v2.0 — S/archive/README_2026-11-19_pre-showcase.md:140-141.
- Конечные точки: 10 «проверяемых параметров референса», сравнение ответов с референсом (точный/частичный/промах) — S/analysis/ecp_validation_report.md:68-79.
- Остальные треки — без экспериментального дизайна; это каталогизация (транскрипты Whisper-large-v3 RU, мастер-таблицы утверждений, карточки документов): S/chernobrov-archive/README.md:115-124.

## Данные и артефакты
- Есть в тексте: 3 отчёта перципиентов (S/reports/percipient_reports/), 3 AI-отчёта (S/reports/ai_reports/), валидация и cross-comparison (S/analysis/), протоколы (S/experiments/), 411 .txt транскриптов (в основном Lazar/Chernobrov/Gershtein/PURSUE), 556 .md.
- Граф: 275 сущностей, 447 связей, 64 факта (40 high / 17 medium / 7 low confidence), 21 гипотеза, 4 outreach-узла — S/graph/README.md:56-87. Исходник `build_blueprint.py` и `uap_kumu.json` в клоне отсутствуют (только README графа).
- Нет в репо: исходное фото артефакта и сырые данные ECP-сессии (data/raw — только эскизы percipient-sketches), код pipeline/stages/, OSF-запись, материалы реальных аутрич-контактов (см. ниже), курс `uap-reverse-engineering-course`.
- Артефакт: референс (функция «навигационный маяк», Тянь-Шань/Тараз, «биометалл», переменная радиоактивность) приведён только как слова руководителя программы, без независимых измерений — S/analysis/ecp_validation_report.md:53-60.

## Результаты — как заявлено в репозитории
- 7/10 точных совпадений, 2/10 частичных, 1/10 промах (радиоактивность) — S/archive/README_2026-11-19_pre-showcase.md:151-154; S/analysis/ecp_validation_report.md:86-92. Статус: измерено как описательный подсчёт; репо само: «не доказывают независимую конвергенцию» — S/analysis/ecp_validation_report.md:93.
- 4 темы повторяются во всех 3 ответах: маяковая функция, часть большей системы, нет сознания, внеземное происхождение — S/archive/README_2026-11-19_pre-showcase.md:154, 171. Измерено (описательно).
- 1 прямое противоречие: «полёт» vs стационарное размещение — S/archive/README_2026-11-19_pre-showcase.md:173. Измерено.
- Рабочие гипотезы со статусами: сигнальная/навигационная функция — «Поддержано»; темпоральная навигация — «Слабая косвенная поддержка (только формулировка одного перципиента)»; радиоактивность через ECP — «Не поддержано» — S/archive/README_2026-11-19_pre-showcase.md:181-187. Интерпретация.
- AI/CV: SigLIP2 «биологический/коралловый» 0.98 (на обрезке) — S/archive/README_2026-11-19_pre-showcase.md:221; контрольный тест на полном фото: артефакт 0.8912, ближайший ископаемый аналог 0.987, «статистически неразличим» от окаменелостей эхиноидов, но выше негативных контролей (макс 0.023) — S/reports/ai_reports/AI-2026-04-09-control-test.md:71, 113, 141, 147. Измерено (предварительно).
- Вывод отчёта валидации: ECP — «инструмент генерации гипотез», не доказательство — S/analysis/ecp_validation_report.md:180. Интерпретация автора.
- Таксономия НАЯ (межзвёздные / параллельная реальность / темпоральные): «схема для анализа, не утверждение» — S/analysis/uap-taxonomy.md:3. Размещение ECP-артефакта в «темпоральной» категории опирается на ОДИН источник — слова Банченко «мы следуем во времени объекта» — S/analysis/uap-taxonomy.md:116.
- OSINT-проверка нарративов Лазара по 5 критериям: S-4 и «гравитационный движитель» не проходят критерии 1-3 (воспроизводимость, порог, сигнатура); Element 115 проходит «как стандартная физика, не новая» (реальный синтез JINR+LLNL) — S/osint-intelligence-analysis/analysis/uap-application.md:11-21. Интерпретация.
- Element 115: Лазар (1989) — стабильный изотоп-топливо; JINR+LLNL синтез 2003, Phys. Rev. C 69, 021601(R), 2 фев 2004; Московий назван 2016-11-28; SHEF 2020 ~70 атомов за 40 дней — S/analysis/cross-archive-synthesis.md:15. Стабильный изотоп 115 «не наблюдался» — S/dubna-element-115-analysis/analysis/lazar-dubna-connection.md:126. Измерено/внешние публикации.
- «Fuel-supply-chain»: замкнутая петля Element 115 как топливо (Лазар↔JINR/LLNL↔EG&G→Amentum) — «hypothesis-space mapping», не институциональный пайплайн — S/corporate-economic-analysis/analysis/fuel-supply-chain-hypothesis.md:3, 78. План/интерпретация.
- Гипотеза Банченко о корреляции геологии/урана Казахстана с НАЯ — «не находка, структурированная догадка» — S/dubna-element-115-analysis/analysis/kazakhstan-uap-geological.md:3.
- Чернобров (заявления архива): Lovondatr-7, 2001, три слоя 30 см/1 м/2.1 м, ≈−3 % за 30 мин у испытателя; порог 1.5 с; патент РФ 2003110067 прекращён 2005, не выдан; прогноз «пилотируемой МВ» не сбылся к 2017 — S/chernobrov-archive/README.md:206-210, 224-230. Это заявления Черноброва, не проверенные измерения.
- PURSUE: R01 161 + R02 64 = 225 записей (127 PDF, 79 mp4/aud, 14 jpg); R02 добавил CIA/DOE/ODNI — S/archive/README_2026-11-19_pre-showcase.md:104. Записи — внешний публичный материал.

## Ограничения и оговорки
- Скомпрометированное ослепление у 2 из 3 перципиентов, n=3, референс раскрывался устно — S/archive/README_2026-11-19_pre-showcase.md:155, 175; S/analysis/ecp_validation_report.md:162.
- Нет контрольной группы/базового уровня совпадений (chance baseline): грep по репо не нашёл расчёта случайных совпадений; протокол содержит только шаблон TP/FP/FN/TN — S/experiments/protocol_ecp.md:154-157.
- RGB-анализ не определяет химсостав, сплав, радиоактивность — S/archive/README_2026-11-19_pre-showcase.md:227.
- Диаграмма согласованности «не должна читаться как доказательство независимой конвергенции» — S/archive/README_2026-11-19_pre-showcase.md:195-197.
- Архив Лазара не оценивает истинность, только извлекает сказанное (S/bob-lazar-archive/README.md:238-262); граф хранит одиночные заявления Лазара с confidence=low — S/graph/README.md:90-92.
- Архив Черноброва: аудио/видео лекций 1990-2000-х в основном утрачены — S/chernobrov-archive/README.md:315-318; протоколы по плазме/кристаллам/биообъектам «не в открытом доступе» — S/chernobrov-archive/analysis/external-research/03_user_provided_research_2026-04-18.md:59.
- «Линза Лобачевского»/гиперболическая линза: ни одного упоминания в источниках Черноброва; термин может быть интерпретативной формулировкой Банченко, требует уточнения — S/chernobrov-archive/catalog/deep_research.md:96-100.
- Гипотеза Банченко «пиктограммы = та же технология, что и движение НАЯ (hyperbolic/temporal field)»: Чернобров этого не утверждал; «обоснованный вывод, а не заявление Черноброва» — S/chernobrov-archive/analysis/topical/16_krugi_topical.md:335-345, 382.
- Корпоративный трек: архив НЕ утверждает, что какая-то компания занималась реверс-инжинирингом НАЯ — S/corporate-economic-analysis/README.md (Status framing). Дело 11 учёных: причин смертей не утверждает — S/archive/README_2026-11-19_pre-showcase.md:299.
- Курс: НЕ утверждается, что запущен, что есть запись, даты или credentials — S/archive/README_2026-11-19_pre-showcase.md:401-405.
- Внутренние расхождения: Lazar «24 выступления» (S/archive/README_2026-11-19_pre-showcase.md:240; на диске 26 файлов транскриптов, «25 основных + 1 внешний» в README архива — витрина репо, `github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study/blob/main/guide/OPEN.md`, п. 3) vs «~22 транскрипта» Черноброва в хабе (S/archive/README_2026-11-19_pre-showcase.md:255) vs «21 (19 distinct)» в README архива (S/chernobrov-archive/README.md:117); период Черноброва 1988-2017 (README:253) vs 1982-2017 (graph) vs Космопоиск основан 1980/1988 (synthesis:42); Трек 7 «Доступно» (README:315) vs «placeholder» в README графа (S/graph/README.md, Tracks covered); глубокий отчёт AI «0.98» (README) vs 0.8912 на полном фото (control test).
- Контрольный тест: артефакт ближе всего к ископаемому ежу, а референс называет его «биометаллом» — расхождение AI-наблюдения и референса не разбирается явно (S/reports/ai_reports/AI-2026-04-09-control-test.md:147; S/analysis/ecp_validation_report.md:58).

## Связи с экосистемой ASRP
- [[bob-lazar]] — Трек 2, 24 выступления 1989-2026; E-115, S-4, Gravity-A/B — S/archive/README_2026-11-19_pre-showcase.md:235-245.
- [[vadim-chernobrov]] — Трек 3, Kosmopoisk, Lovondatr, 1988-2017 — S/archive/README_2026-11-19_pre-showcase.md:250-259.
- [[jinr-dubna]] — Трек 4, интервью ASRP.media с анонимным представителем, JINR+LLNL синтез — S/archive/README_2026-11-19_pre-showcase.md:265; S/dubna-element-115-analysis/README.md:7-23.
- [[denis-banchenko]] — директор программы, автор методологии, таксономии, гипотезы Казахстана — S/archive/README_2026-11-19_pre-showcase.md:423; S/analysis/uap-taxonomy.md:3.
- [[kyryl-zmiienko]] — Chief AI Engineer, дизайн ECP, модератор — S/archive/README_2026-11-19_pre-showcase.md:421; S/analysis/ecp_validation_report.md:40.
- [[valeria-ovseannicova]] / [[ivan-savelev]] / [[mykhailo-kapustin]] / [[alexander-ovsyannikov]] — члены команды с ролями — S/archive/README_2026-11-19_pre-showcase.md:418-423.
- [[temporal-desynchronization]] — в корпусе НЕТ онкологической гипотезы; слово «десинхронизация» встречается в иных смыслах: физиологическая десинхронизация биоритмов от искусственного изменения времени (Чернобров) и «channel desynchronization» как сигнатура EM/оптика (OSINT) — S/chernobrov-archive/analysis/topical/11_12_topical.md:188; S/osint-intelligence-analysis/analysis/signature-methodology.md:61.
- [[three-dimensional-time]] — только как цитата Черноброва «время минимум трёхмерно» — S/chernobrov-archive/analysis/topical/11_12_topical.md:220; S/chernobrov-archive/analysis/topical/03_04_05_topical.md:141; плюс узлы th-3dt/th-temporal/th-hyperbolic в графе — S/graph/README.md:113.
- [[hyperbolic-blood-plasma]] / [[hyperbolic-agricultural]] / [[hyperbolic-daat-crystal]] / [[hyperbolic-saccharomyces]] — только ссылки «Related Research Repositories» — S/archive/README_2026-11-19_pre-showcase.md:579-583.
- [[fbhfs-patent]] — граф: shared id `pat-fbhfs`; README явно: патента для UAP нет, патенты сиблингов — только ссылки — S/graph/README.md:111; S/archive/README_2026-11-19_pre-showcase.md:552-558.
- [[nswc-ihd]] / [[robert-cardillo]] — в репо NSWCIHD фигурирует как АВТОР ВНЕШНЕГО источника (пост Langley Investigation, 2026-05-02, без peer review), не как адресат аутрича; ex-директор NGA с тем же именем — другой человек — S/uap-scientific-publications/sources/cardillo-2026-langley-investigation.md:1-12.
- [[garry-nolan]] / [[stanford-nolan]] — в репо Nolan = автор рецензируемой статьи (PiAS 2022, изотопный анализ) в каталоге литературы — S/uap-scientific-publications/README.md:97; отдельно только id `p-nolan`, `or-stanford` в графе — S/graph/README.md:108-109.
- [[doe-los-alamos]] / [[us-doe-lanl]] — в PURSUE R02 записи DOE (Pantex, корреспонденция LANL 1976, лекция Pajarito 1986) — S/analysis/cross-archive-synthesis.md:87; как адресат/«first reader» аутрича в тексте НЕ найден.
- [[uap-course-agent-team]] / курс uap-reverse-engineering-course — в хабе только секция «Образовательная программа», без линка на репо курса — S/archive/README_2026-11-19_pre-showcase.md:388-405.
- [[osf]] — планируемая препрегистрация, статус не определён — S/archive/README_2026-11-19_pre-showcase.md:543-548.
- [[patrons]] — баннер поддержки asrp.tech/patrons; инвестиционный URL «pending» — S/archive/README_2026-11-19_pre-showcase.md:31-37.
- [[ecp-2026-04-04-session]] — master event, shared id `ev-ecp` — S/graph/README.md:114.

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`9f6101ff`. Префикс `S/` = `sources/research-hub/studies/uap-reverse-engineering/`. Входные данные: `materials/harvest/deep/uap-reverse-engineering.json` (не канон).

The UAP Reverse Engineering Study is a private, exploratory research hub. Its one experiment, a three-person Extended Cognitive Perception session on a single object, produced descriptive overlap counts (7 of 10 reference parameters) that the study itself says do not show independent convergence because blinding was compromised. The remaining tracks are curated archives of public material (testimony, interviews, declassified records, literature) and a methodology layer; they record claims without validating them. No patent, preregistration or published course exists yet.

### Доказано (есть в репозитории)

- ECP session produced descriptive overlap counts only (7 exact / 2 partial / 1 miss of 10 reference parameters); the report itself denies independent convergence (`S/analysis/ecp_validation_report.md:93`)
- Blinding was compromised for 2 of 3 percipients (same group call); future sessions must be individual (`S/analysis/ecp_validation_report.md:162`)
- AI control test: artifact is visually inside the range of echinoid fossils and far above negative controls (SigLIP2, n=5 similar fossils) (`S/reports/ai_reports/AI-2026-04-09-control-test.md:141`)
- The control test itself says the visual classifier cannot tell a fossil from a non-biological look-alike; only lab analysis can (`S/reports/ai_reports/AI-2026-04-09-control-test.md:157`)
- The control test neither confirms nor excludes anomalous origin (`S/reports/ai_reports/AI-2026-04-09-control-test.md:241`)
- A 10-stage CV pipeline exists as runnable code (Grounding DINO, SAM2, DINOv2, SigLIP2, EfficientAD, CLIP, Depth-Anything) and its stage outputs are committed in data/processed (`S/pipeline/run.py:45`)
- OSINT methodology applied to Lazar narratives: only Element 115 passes, and as standard physics (JINR+LLNL synthesis is a published external result) (`S/osint-intelligence-analysis/analysis/uap-application.md:21`)
- Taxonomy is explicitly a vocabulary, not a research finding (`S/analysis/uap-taxonomy.md:130`)
- Chernobrov's Russian patent application was discontinued, never granted (record of an external fact kept in the archive) (`S/chernobrov-archive/README.md:209`)
- Track 6 archive records public sources only and makes no cause-of-death or UAP attribution (`S/people-analysis/README.md:177`)
- Track 7 archive does not assert any named company performed UAP reverse engineering (`S/corporate-economic-analysis/README.md:177`)

### Заявлено, но не доказано

- Artifact function 'navigation beacon / triangulation system' rests only on the Program Director's disclosed reference; no independent measurement or document is in the repo (`S/analysis/ecp_validation_report.md:53`)
- Artifact material 'biometal' and 'variable radioactivity' are reference statements only; no SEM/XRF/gamma report is committed (`S/analysis/ecp_validation_report.md:58`)
- Placement of the artifact in the 'temporal' origin category rests on a single phrase from the Program Director and is a working hypothesis (`S/analysis/uap-taxonomy.md:116`)
- Working-hypothesis table labels 'Supported' for signal/navigation function although blinding was compromised for 2 of 3 (`S/archive/README_2026-11-19_pre-showcase.md:181`)
- 'Temporal navigation' hypothesis: weak indirect support from one percipient's wording only (`S/archive/README_2026-11-19_pre-showcase.md:186`)
- ECP is called a hypothesis-generation tool, not validation (`S/analysis/ecp_validation_report.md:180`)
- Lazar S-4 / gravity-propulsion stay single-witness claims with no physical material in public hands (`S/analysis/uap-taxonomy.md:46`)
- Fuel-supply-chain loop Lazar -> 115 -> JINR/LLNL -> Amentum is a hypothesis-space mapping, not an institutional pipeline (`S/archive/README_2026-11-19_pre-showcase.md:329`)
- Banchenko's Kazakhstan geology/UAP link is a conjecture that must become falsifiable before it is a claim (`S/dubna-element-115-analysis/analysis/kazakhstan-uap-geological.md:3`)
- Chernobrov Lovondatr-7 time-shift (~-3 % over 30 min) is an archive-recorded claim, not a verified measurement (`S/chernobrov-archive/README.md:207`)
- PURSUE QA 'certifying 100 percent record coverage' is the repo's own self-assessment (`S/archive/README_2026-11-19_pre-showcase.md:378`)
- Outreach nodes in graph (DoE/LANL 'first-reader event') are asserted only in uap_kumu.json; no letter, reply or date exists in the corpus (`S/graph/uap_kumu.json:361`)
- Graph says the FBHFS patent is the anchor linking UAP to 'UAP-adjacent oncology'; the hub README says no patent underlies this study (`S/graph/uap_kumu.json:202`)
- Education/commercialization loop (research -> course -> license -> patron income) is a stated model; course not live (`S/archive/README_2026-11-19_pre-showcase.md:390`)

### Статус сейчас

- Hub status ACTIVE, version 3.0 'Hub structure', last updated July 2026 (`S/archive/README_2026-11-19_pre-showcase.md:646`)
- Hub status line ACTIVE (badge says Active/Preliminary) (`S/archive/README_2026-11-19_pre-showcase.md:647`)
- Only one ECP session (ECP-2026-04-04, 3 percipients) exists in the repo; no repeat or individually-blinded session is recorded (`S/archive/README_2026-11-19_pre-showcase.md:148`)
- OSF preregistration status undetermined, no ID (`S/archive/README_2026-11-19_pre-showcase.md:547`)
- No patent filing for this study; sibling patents are ecosystem references only (`S/archive/README_2026-11-19_pre-showcase.md:554`)
- Course on Arcanum-12 is in development, pending course page; not live, no dates, no credentials (`S/archive/README_2026-11-19_pre-showcase.md:390`)
- Source photo data/raw/UAP-FRAG-001.jpg is required by the pipeline but referenced as an open issue (Issue #4) (`S/pipeline/README.md:32`)
- Investment-inquiry URL still pending (`S/archive/README_2026-11-19_pre-showcase.md:37`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[arcanum12th-education]] — продвигает: UAP course on Arcanum-12, in development (`S/archive/README_2026-11-19_pre-showcase.md:390`: «paired with an **educational program** at the **Arcanum-12 platform**»)
- [[kapusta-money]] — упоминает: named as part of the commercialization architecture (`S/archive/README_2026-11-19_pre-showcase.md:392`: «including Arcanum-12, GFS, ASRP.media, and the Kapusta rating substrate»)
- [[gfs]] — упоминает: GFS named in ecosystem sentence (`S/archive/README_2026-11-19_pre-showcase.md:392`: «including Arcanum-12, GFS, ASRP.media, and the Kapusta rating substrate»)
- [[asrp-art]] — упоминает: sibling repo, link only (`S/archive/README_2026-11-19_pre-showcase.md:584`: «| **ASRP.art** | Art & consciousness / Искусство и сознание |»)
- [[axionetic-patent]] — упоминает: listed as sibling application; PCT status deferred by owner (`S/archive/README_2026-11-19_pre-showcase.md:595`: «| **ASRP.art / ПНИР.искусство** | KZ 2025/0592.1 + PCT |»)
- [[drift-patent]] — упоминает: repo uses incoming no. 413554; memory registry has reg. 2026/0347.1 (`S/archive/README_2026-11-19_pre-showcase.md:596`: «| **ASRP.drift / ПНИР.дрифт** | KZ 413554 |»)
- [[gfs-patent]] — упоминает: sibling application listed as reference (`S/archive/README_2026-11-19_pre-showcase.md:597`: «| **GFS / ГСП** | KZ 2025/1096.1 |»)
- [[hyperbolic-dispersion-cancer]] — упоминает: only Chernobrov speculation; graph links ECP to oncology separately (`S/chernobrov-archive/analysis/books/chunks/TPV-01_part2_extract.md:52`: «Proposed oncology application: selectively slow time inside cancer cells while keeping healthy cells at normal rate»)
- [[cortical-labs-outreach]] — упоминает: graph-only outreach node, no corpus evidence (`S/graph/uap_kumu.json:397`: «Cortical Labs is reviewing ASRP plasma research · 2026-Q2 active engagement»)
- [[boeing]] — упоминает: graph-only node; ~$40M/yr is 'illustrative' (`S/graph/uap_kumu.json:301`: «disclosed DARPA BAA reverse-engineering line ≈$40M/year (illustrative DoD prime engagement target)»)
- [[asrp-too-pnir-kazakhstan]] — описывает: footer contact legal entity (Baikonur) (`S/archive/README_2026-11-19_pre-showcase.md:615`: «| **Organization / Организация** | ТОО "Перспективные Научно-Исследовательские Разработки"»)
- [[asrp-science-journal]] — упоминает: team role mention only (`S/archive/README_2026-11-19_pre-showcase.md:419`: «Science Director & Editor-in-Chief of ASRP.science»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** Repo graph = 275 entities, 447 links, 64 facts (40/17/7) → **В репозитории:** README of graph says 275/447/64, but actual graph/uap_kumu.json has 499 elements, 896 connections, 83 facts (55 high / 20 medium / 7 low / 1 unset); 10 fragments incl. Tracks 7,9,10,11 now built (`S/graph/uap_kumu.json:1`) → **Поправка:** Quote 499/896/83 (counted from JSON); mark graph/README.md stats stale. Its Tracks-covered table still says Track 7 'placeholder'.
- **Было:** Dossier read as sparse clone: pipeline code, data and build_blueprint.py 'absent' → **В репозитории:** Full repo has 10 pipeline stage files (1225 py lines), 11 data/processed JSON outputs, graph/build_blueprint.py + 10 fragments, 14 control images; only the original artifact photo data/raw/UAP-FRAG-001.jpg is missing (a copy named artifact-uap-frag-001.jpg sits in data/raw/control-images) (`S/pipeline/README.md:23`) → **Поправка:** Replace 'code absent' with 'code and stage outputs present; source photo absent from data/raw (copy in control-images)'
- **Было:** AI/CV: SigLIP2 biological/coral 0.98 as headline AI result → **В репозитории:** 0.98 is the family score on the cropped artifact; the control test scores the full photo 0.8912, below the nearest dark fossil 0.987, within 1 std of fossil mean, with 5 stated limitations and 'neither confirms nor excludes anomalous origin' (`S/reports/ai_reports/AI-2026-04-09-control-test.md:230`) → **Поправка:** Cite the control-test verdict, not 0.98, as the AI result
- **Было:** PURSUE: 161+64=225 records; per-doc cards 158/164, MASTER 6362 lines (README numbers) → **В репозитории:** Files on disk: 222 per-document files, 10 topical files, MASTER_pursue_claims.md is 9306 lines; track README itself mixes R01-only (158 cards, 7 topicals, 161 records) with R01+R02 (225) numbers; root README says 8 topical syntheses and 6362 lines (`S/war-gov-pursue-archive/README.md:15`) → **Поправка:** Use 225 records (manifests) and treat card/topical/line counts as unreconciled until counted from files
- **Было:** Hub has 11 tracks incl. Track 8 synthesis; 'Все десять активных треков (трек 10 зарезервирован)' as internal inconsistency → **В репозитории:** Track 10 (Gershtein, 62 transcripts, 263 files) is Available and the 'reserved' RU wording is stale; also Track 1 has no lead-file link and Track 8 is a root analysis/ folder, not an archive (`S/archive/README_2026-11-19_pre-showcase.md:108`) → **Поправка:** State 11 tracks, all with content; 9 archives + Track 1 + Track 8 in root folders
- **Было:** Dubna track described as interview with anonymised JINR rep; no mention of Lazar-side copy → **В репозитории:** The same ASRP.media interview is also archived inside the Lazar archive (catalog/asrp_media_115_interview.md, fetched 2026-04-15 from asrp.media public GraphQL) with an editorial note about a psycho-linguistic expertise of the audio commissioned by ASRP (`S/bob-lazar-archive/catalog/asrp_media_115_interview.md:21`) → **Поправка:** Add cross-link Track 2 <-> Track 4; the media article in memory materials maps to this file
- **Было:** Outreach (DoE/LANL first-reader, Stanford, Cortical, NCI) 'declared, undeveloped'; first reader not found in repo → **В репозитории:** Confirmed and located: the only source is graph/uap_kumu.json nodes or-doe/or-stanford/or-nci/or-cortical (no source field, description-only); inst-boeing '~$40M/year' is labelled illustrative; acc-darpa 'ASRP holds DARPA BAA portal access' is also graph-only (`S/graph/uap_kumu.json:356`) → **Поправка:** Tag these memory edges 'graph-only, uncorroborated in corpus'; do not promote to facts
- **Было:** Corpus has NO oncology hypothesis; only physiological desynchronisation and EM 'channel desynchronization' → **В репозитории:** Chernobrov books extracted in the archive propose an oncology application of time-slowing (slow cancer cells, keep healthy cells normal) as a FUTURE/nanotech idea; the catalog also records a claim that Chernobrov died of a haematological cancer. So an oncology thread exists, but as Chernobrov's speculation, not as an ASRP or ECP result (`S/chernobrov-archive/analysis/books/chunks/TPV-01_part2_extract.md:52`) → **Поправка:** Replace '0 oncology' with 'oncology = Chernobrov book speculation (TPV-01, TV-99 8.9); no ASRP oncology experiment in this repo'
- **Было:** Memory entity: status verified; links to hyperbolic-dispersion-cancer / VA / Boeing as targets → **В репозитории:** Hub README states no patent and no IP link; the only UAP<->FBHFS/oncology link is the graph node pat-fbhfs description 'UAP-adjacent oncology'; no oncology hypothesis text anywhere in the corpus (oncology appears only as Chernobrov book speculation and in 3 graph descriptions) (`S/graph/uap_kumu.json:1`) → **Поправка:** Downgrade entity status to draft for the oncology/VA/Boeing edges
- **Было:** ASRP.drift patent shown as 'KZ 413554' → **В репозитории:** README Patent Portfolio lists 'KZ 413554' in the Application column; memory registry holds 413554 as incoming no. and registration 2026/0347.1 (`S/archive/README_2026-11-19_pre-showcase.md:596`) → **Поправка:** In showcase use '2026/0347.1 (incoming 413554)'; owner-deferred items (PCT, attorney) untouched
- **Было:** Dossier names only 3 percipient records read; 'individual answers not read' → **В репозитории:** 3 full percipient reports (152-156 lines each) plus cross_comparison (130 lines) with a 14-parameter agreement table; validation 10-parameter table; agreement levels HIGH/MEDIUM/LOW; names of all 3 percipients and moderator appear in repo (HSP group table) (`S/analysis/cross_comparison.md:15`) → **Поправка:** Reuse only aggregate counts; percipient names stay out of showcase pages unless owner confirms
- **Было:** No archive branches mentioned → **В репозитории:** origin/archive/bob-lazar-archive (265 files, last commit 2026-04-22, 34 commits, early single-archive hub snapshot with Lazar+Chernobrov) and origin/archive/gershtein-archive (726 files, last 2026-05-09, 78 commits, snapshot before PURSUE tracks); both are ancestors-style snapshots, main has since added tracks 4-11 restructure (`S/archive/README_2026-11-19_pre-showcase.md:1`) → **Поправка:** Add 'archive branches' note to dossier; do not treat as separate studies


## Расхождения с памятью
- rnd.md: «Element-115 … Lazar-lore «stable-115 fuel» (failed-validation)» и «провал 5/5 OSINT-критериев» (maps/clusters/rnd.md:161, 166). Репо: OSINT-таблица по трём нарративам; провалы по критериям 1-3 у S-4 и gravity-propulsion, а Element 115 (реальный синтез) проходит как стандартная физика (S/osint-intelligence-analysis/analysis/uap-application.md:21). Формулировки «5/5» в репо не найдено.
- rnd.md: «аутрич (DoE/LANL, NSWC) — заявлен ASRP» (maps/overview.md:100). Репо: никаких писем, ответов, дат контактов с DoE/LANL/NSWC/Stanford; есть только id-узлы outreach в графе (S/graph/README.md:81, 109) и NSWCIHD как автор внешнего поста. Совпадает с пометкой памяти «declared, undeveloped» (rnd.md:171-173); добавляет: «first reader DoE/LANL» не найден вообще.
- rnd.md:39: «[[stanford-university]] — UAP-adjacent oncology research» и temporal-desynchronization «коммуницирована Nolan/Stanford» (rnd.md:184-185). Репо: UAP-корпус не содержит ни онкологической гипотезы, ни T₊/T₀/T₋-фото Nolan; Nolan — лишь автор PiAS-статьи.
- rnd.md:154: «11 треков … ядро UAP-FRAG-001 … 7/10». Подтверждается (S/archive/README_2026-11-19_pre-showcase.md:151). Репо добавляет: AI-контроль 0.8912 «неотличим от окаменелостей» и отсутствие chance-baseline.
- Память: «Theory Pavlov (H-field/Finsler) в UAP отсутствует» — репо подтверждает отсутствие гиперболической геометрии в явном виде: «Explicit mention of hyperbolic geometry — NOT made» (S/chernobrov-archive/analysis/topical/16_krugi_topical.md:343).
- Память: интервью JINR «анонимизированным представителем» — подтверждено (S/dubna-element-115-analysis/README.md:7).

## Открытые вопросы
- Что именно за артефакт UAP-FRAG-001, кто и как проверил «референс» (электронная микроскопия упомянута, отчёта нет)?
- Были ли реальные контакты с DoE/LANL (в т.ч. как «first reader»), NSWC IHD, Stanford/Nolan; чем подтверждены? Нет в репо.
- Связь с гиперболическими полями (FBHFS) и онкологической гипотезой десинхронизации: на чём основан graph-узел `pat-fbhfs`/`th-hyperbolic`? `build_blueprint.py` не в клоне.
- Какой chance-baseline для 7/10 совпадений при открытой формулировке ответов?
- Состояние курса и его связь с репо; ID/дата OSF-регистрации.
- Эмпирическая проверка гипотезы «темпоральная категория» — запланирована ли (инструментальные пробы)?

## Что не прочитано
- war-gov-pursue-archive (524 файла) и gershtein-archive (141): прочитаны только README хаба, раздел синтеза и заголовки; транскрипты и per-doc карточки не читались (внешний материал).
- bob-lazar-archive (транскрипты и REVIEW-файлы), chernobrov-archive (книги, транскрипты): прочитаны README, фрагменты topical и catalog по grep; не читались целиком.
- uap-scientific-publications (49) и people-analysis (16): README и 1 source-запись; индивидуальные профили людей намеренно не читались (PII).
- corporate-economic-analysis (36): README и fuel-supply-chain; companies/people (в т.ч. HSP-сканы) не читались.
- Percipient reports: прочитан только отчёт валидации; индивидуальные ответы не читались.
- Бинарные данные, код pipeline/, build_blueprint.py, изображения — отсутствуют в sparse-клоне.

<!-- materials:start -->
## Статьи школы и СМИ об этом

Связи подтверждены цитатой из статьи (`maps/articles/README.md`).

- [Dubna against or together with Area S4 (EG & G and its successors), as one of the element…](../../sources/knowledge/media-documents/documents/dubna-against-or-together-with-area-s4-eg-g-and-its-successors-as-one-of-the-elements-of-the-global-project-on-reverse-e/) — media, сообщает о результатах
<!-- materials:end -->
