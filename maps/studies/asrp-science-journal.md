---
title: "Study dossier — ASRP.science Documents / Документы ASRP.science"
title_ru: "Досье исследования — ASRP.science Documents / Документы ASRP.science"
type: moc
lang: ru
source: "sources/research-hub/journal/documents/README.md"
related: ["[[asrp-science]]", "[[pub-inspira-x-validation]]", "[[pub-reincarnation]]", "[[pub-chrono-regulatory]]"]
status: draft
updated: 2026-11-19
---
# ASRP.science Documents / Документы ASRP.science

**Витрина репозитория:** [README](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/README.md) · [guide/EVIDENCE](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/EVIDENCE.md) · [guide/OPEN](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/OPEN.md) · [guide/FIGURES](https://github.com/AdvancedScientificResearchProjects/asrp.science-documents/blob/main/guide/FIGURES.md)

> История и смысл: [asrp-science-journal](../stories/asrp-science-journal.md) — зачем проект, что доказано/заявлено, откуда и куда, как говорить снаружи.

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

> **Обновлено 2026-11-19 глубоким чтением полного клона:** разделы «Доказано / заявлено» и «Поправки глубокого чтения» ниже уточняют и частично заменяют утверждения о sparse-клоне и непрочитанных данных.

## Суть

Репозиторий `asrp.science-documents` — «content-mirror hub» журнала ASRP.science (в карточках статей — «ASRP Journal of Ontology & Complex Systems»): статическая копия опубликованных статей с метаданными провенанса и DOI, сверенными по Crossref. В нём ровно три статьи с DOI собственного префикса ASRP `10.66082`: (1) клиническая апробация Inspira-X, (2) теоретическая статья о реинкарнации, (3) объединённый экспериментальный отчёт о «хроно-регуляторных эффектах гиперболического поля» в плазме крови, дрожжах и растениях. Две статьи есть полным текстом (001, 003), одна — только аннотацией (002; полный текст — 34-страничный русский PDF). Репо подчёркивает, что не является независимой проверкой научных утверждений статей.

## Статус и хронология

- Статус хаба: `status: built`, `mode: Content Hub`, last_updated 2026-07 — `sources/research-hub/journal/documents/metadata.yaml:16`–`:18`, `:89`.
- Журнал назван «peer-reviewed» — `sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:55`; независимых сведений о рецензировании (рецензенты, даты подачи/принятия) в репо нет; «ISSN не найден» — `sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:261`.
- Исходная БД: 9 строк, из них 2 опубликованные статьи и 7 черновиков-заглушек (`status: "todo"`, без DOI) — `sources/research-hub/journal/documents/metadata.yaml:22`–`:24`, `sources/research-hub/journal/documents/migration-skipped.md:5`.
- Сверка с живым сайтом и public-graphql 2026-07-19: те же 2 статьи, 9 авторов — `sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:92`–`:96`.
- Статья 003 добавлена прямой SQL-вставкой в прод-БД 2026-07-19 (не через авторскую панель) — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:60`–`:63`.
- Репо подключён к `asrp.research-hub` субмодулем `journal/documents` 2026-07-19 — `sources/research-hub/journal/documents/metadata.yaml:78`–`:82`.
- 001: шапка «Clinical Study | Issue No. 1 | Sept. 13, 2025»; запись БД `publication_date: 2026-04-11` — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:5`, `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:18`.
- 002: шапка «Theoretical Article | Issue No. 2 | May 2026»; БД 2026-05-17 — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:5`, `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/metadata.yaml:25`.
- 003: шапка «Experimental Report | Issue No. 3 | June 2026»; на сайте с 2026-07-19; в Crossref-депозит подана дата 2026-07-18 — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:9`, `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:16`, `:94`.
- Пре-регистрации (только 003): OSF osf.io/gwa9e, DOI 10.17605/OSF.IO/GWA9E, 25.01.2026 — «framework preregistration», не протокол конкретного эксперимента; osf.io/vxkum (дрожжи) — непубличная (HTTP 401) — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:153`, `:155`.

## Дизайн и протокол

**Статья 001 — «Clinical Validation of the Inspira-X System: A Methodology for Correcting Breathing Patterns via Biofeedback»**, DOI 10.66082/asrp-2026-001.
- Авторы: Valeria Ovseannicova, Alexandr Ovseannicov, Galina Ovseannicova, Denis Banchenko, Ivan Savelev, Mykhailo Kapustin — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`.
- Утверждает: высокая эффективность корректирующего воздействия устройства с биофидбеком — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:9`.
- Дизайн: пилотное наблюдательное, набор вне клиники; N=77 (взрослые 44, пожилые 28, дети 5); ≈48% с респираторными состояниями — `:27`–`:33`.
- Вмешательство: 4 недели, 6–7 сессий/нед. по 10–20 мин; до/после: SpO₂, RR, HR, FEV1, FVC, mMRC, QoL — `:41`, `:49`.
- Контроль, рандомизация, ослепление, статистические тесты — не описаны.

**Статья 002 — «Reincarnation as an Object of Interdisciplinary Research and Its Legal, Social, and Political Implications…»**, DOI 10.66082/asrp-2026-002.
- Авторы: Denis Banchenko, Valeria Ovseannicova, Mykhailo Kapustin, Kyryl Zmiienko, Ivan Savelev, Nikolai Khorev, Uladzislau Semiletau — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3`.
- Тип: теоретическая статья; выборки и эксперимента нет. Рассматривает реинкарнацию как «когнитивный, биофизический, квантово-информационный, нелокально-полевой и социально-сетевой конструкт» — `:13`.
- Структура: пять аспектов (нарративы; квантово-биологические/голографические модели + tukdam по рецензируемому корпусу; hub-сетевая реинтерпретация с «Banchenko-Technology cycle»; контактно-аномалистический с UAP-литературой и DIA DIRD #26; многомерно-онтологический — «openly and explicitly qualified by the authors as speculative») + шестой нормативно-прогностический раздел о CCAE (continuity of consciousness across embodiments) — `:15`, `:17`.

**Статья 003 — «Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants (Combined report on three experimental studies)»**, DOI 10.66082/asrp-2026-003.
- Авторы: Denis Banchenko, Valeria Ovseannicova, Mykhailo Kapustin, Kyryl Zmiienko — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:7`.
- Гипотеза: воздействие гиперболического поля сдвигает темп биологических процессов; каналы CH0/CH17/CH19/CH21 — «software identifiers», не физические параметры — `:19`.
- Источник воздействия: FBHFS (KZ 2025/1095.1), шестиузловой массив излучателей; аппаратная реализация и параметры поля проприетарны и не раскрыты — `:27`, `:29`.
- Плазма: 7 доноров, центрифугирование 2000 rpm 5 мин, 4 пробы (2 контроля на 1.5 м, CH19, CH21), экспозиция ≈1 ч 12 мин при 17°C, таймлапс; датасет ECP-2026-04-04 — 101 фото; один оператор — `:41`.
- Анализ плазмы: 4 прохода — Claude Opus 4.6 (неослеплённо), CV/ML-пайплайн (SAM-2, GLCM, SigLIP2), ослеплённые LLM (GPT-5, Gemini 2.5 Flash, Perplexity Sonar Pro, Mistral Pixtral Large; 164 вердикта), специализированные CV-модели (BiomedCLIP, DINOv2-large); биномиальный тест против 33.3% — `:43`.
- Дрожжи: 3 цикла (001/002/003), лабораторная работа «at arcanum12th.education, the April 2026 cohort»; Cellpose cyto2 (398 полей на 100×), occupancy (972 поля), слепая LLM-оценка Claude Opus 4.8 (920 полей), морфометрия — `:67`.
- Растения: 23 фото (02.05–10.06.2026); биомасса редиса и кале (CH17 vs контроль, n=3 повтора, самоотчёт); микроскопия эпидермиса микрозелени брокколи — 52 кадра (34 контроль / 18 «Fractal» CH17+CH19); слепой опрос одного перципиента (n=1) — `:87`, `:95`, `:101`, `:109`.

## Данные и артефакты

- На статью: `README.md`, `metadata.yaml`, `content.en.md`/`content.ru.md`, `pdf/`, `images/cover/` — `sources/research-hub/journal/documents/documents/README.md:11`–`:15`.
- 001: PDF EN+RU, LaTeX-исходник; два черновых PDF от 2026-02-08 признаны устаревшими и не перенесены — `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:38`–`:42`.
- 002: только русский PDF (34 стр.); английского полного текста не существует; markdown содержит только аннотацию — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/metadata.yaml:31`–`:35`.
- 003: PDF EN+RU по 11 стр., 7 рисунков (вырезаны из PDF, залиты в галерею сайта 2026-07-20) — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:21`–`:24`, `:49`–`:52`.
- НЕ в репо: сырой экспорт БД и медиа (`data/raw/`, gitignored — содержит посторонние таблицы staff/sales/profiles) — `sources/research-hub/journal/documents/metadata.yaml:40`–`:42`; первичные данные исследований (сигналы, фото плазмы/дрожжей, таблицы) — в репо журнала отсутствуют; внутренние отчёты по плазме и дрожжам указаны как GitHub-отчёты других study-репо — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:159`–`:165`.
- 7 непереносимых черновиков с рабочими названиями (напр. «Biophysical interactions of crystals with the human nervous system», «Two types of gravity») — `sources/research-hub/journal/documents/migration-skipped.md:25`–`:31`.

## Результаты — как заявлено в репозитории

**001 (Inspira-X), N=77:**
- SpO₂ 94.2±1.9 → 98.0±1.4 (+4.03%); RR 16.6 → 12.5 (−24.70%); HR 78.4 → 71.6 (−8.67%); FEV1 81.1 → 86.8 (+7.03%) — измерено — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:63`–`:66`.
- QoL 58.7 → 74.9 (n=31); у 71% пациентов с исходной одышкой — «клинически значимое» снижение — измерено — `:83`, `:87`.
- «most expressively positive result out of all breathing pattern correction systems with which comparisons were made» — интерпретация — `:129`.

**002 (Reincarnation):** эмпирических результатов нет.
- «even in the absence of unambiguous empirical proof, the very framing … exposes fundamental gaps» — интерпретация — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:13`.
- Архитектурные предложения режима CCAE — план/правовая футурология («explicit reservation of the epistemic status») — `:17`.

**003 (Chrono-regulatory):**
- Плазма: частота сгустков CH19 78% / контроль 65% / CH21 41% (неослеплённо, 55 фото) — измерено — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:47`.
- Плазма, ослеплённо: Gemini 2.5 Flash выбрал CH19 как наиболее коагулированный в 57.9% (11/19), p = 0.027 — измерено; DINOv2 47.4% (p = 0.15); zero-shot CLIP-модели на уровне случайности — `:49`.
- «p = 0.027 is the only uncorrected value…; after correction for multiplicity … this result does not retain significance. We therefore treat it as exploratory» — предварительно — `:53`.
- Дрожжи: CH17 +83% к контролю (205 против 112 на 100×), CH21 −21% (88), CH19 +5% — измерено, в циклах 2–3 — `:71`, `:73`.
- Морфологическая гипотеза CH19 «did not confirm the prediction» — измерено (отрицательный результат) — `:73`.
- Цикл 1 инвертирует порядок (CH21 самый плотный, +74%); «two of three cycles support…, one contradicts» — предварительно — `:75`.
- Растения: кале ≈ +34%, редис ≈ −21% (самоотчёт, n=3) — предварительно — `:95`, `:97`.
- Микроскопия: классификатор на DINOv2 — balanced accuracy 0.92, permutation p = 0.001; доля площади ядер +55% — предварительно («inflated by sample-level leakage (pseudoreplication)») — `:103`, `:105`.
- Перципиент: 6/10 верных (60%), p ≈ 0.38 — «does not distinguish treated from control above chance» — измерено (нулевой результат) — `:111`, `:113`.
- «reproducible but preliminary cross-system signal, not proof» — интерпретация авторов — `:13`.
- Дальнейшие контролируемые эксперименты (≥5 циклов дрожжей, заполненный RCT v8.3 для растений) — план — `:75`, `:117`.

## Ограничения и оговорки

**Заявленные самим репо/статьями:**
- Хаб — «not … an independent verification of its scientific claims» — `sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:206`–`:208`.
- 003, этика: нет записей об одобрении этического комитета, информированном согласии доноров и протоколе биобезопасности — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:145`.
- 003, конфликт интересов: авторы аффилированы с организацией, названной в статье правообладателем заявки KZ 2025/1095.1 (реестр: заявители — физлица); патент не выдан — `:149`.
- 003: девять ограничений, включая малые выборки, псевдорепликацию, закрытость излучателя («independent reproduction by an external group … is precluded») и «scale gap» (наблюдаемые +83%/+55% на порядки выше допустимого радикально-парным механизмом ~10 ppm) — `:137`.
- 003: все 13 ячеек планового RCT по растениям пусты — рандомизированное сравнение не проводилось — `:117`.
- 003: расхождение рисунка и текста — на рис. 1 есть детектор «Groq (LLM blinded)» ровно на 33.3%, которого нет в тексте — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:30`–`:35`.
- 002: номер выпуска — PDF «Issue №2», сайт «Issue 1 · Article 2»; не устранено — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/metadata.yaml:9`–`:14`.
- 002: пятый аспект авторы сами называют спекулятивным, без эмпирической верификации — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:15`.
- У статей 001/002/003 поля doi/publicIndex/файлы заполнялись в обход авторской панели (прямые записи в БД) — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:68`–`:74`.

**Внутренние несостыковки, найденные при чтении:**
- Название журнала: «ASRP Journal of Ontology & Complex Systems» (001/002) против «ASRP.science» (003) — `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:6`, `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:6`.
- 001: дата в шапке «Sept. 13, 2025» при DOI `asrp-2026-001` и публикации 2026-04-11 — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:5`.
- 001: «statistically significant» без единого p-значения; проценты в табл. 2–3 не сходятся с Pre/Post (мой пересчёт: QoL 58.7→74.9 = +27.6%, заявлено 19.11%) — `:83`, `:129`.
- 001: нет разделов об этике и конфликте интересов (в 003 они есть).
- 003: в аннотации «7 donors», при этом пул плазмы «from four tubes», один оператор — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:13`, `:41`.
- 003: §6 называет плазму и дрожжи «confirmed, though preliminary, empirical line», хотя §3 признаёт, что значимость не выдерживает поправки — `:121` против `:53`.
- 002: русская аннотация не содержит абзаца о шестом (нормативно-прогностическом) разделе, который есть в английской — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.ru.md:18`–`:20` против `content.en.md:17`.
- Метаданные хаба: `migrated_documents_count: 2`, а в каталоге 3 статьи (третья добавлена иначе) — `sources/research-hub/journal/documents/metadata.yaml:23`, `:25`.
- Написание фамилии: «Savelev» в тексте статей, «Savelyev» в metadata — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`, `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:16`.

## Связи с экосистемой ASRP

- [[asrp-science]] — журнал-издатель всех трёх статей; хаб — его зеркало — `sources/research-hub/journal/documents/metadata.yaml:9`
- [[pub-inspira-x-validation]] — это статья 001, DOI 10.66082/asrp-2026-001 — `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:2`
- [[inspira-x]] — 001 оценивает двухканальный пневмограф с биофидбеком, N=77 — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:27`
- [[inspira-x-patent]] — 001 поддерживает устройство заявки; сама статья патент не упоминает (связь через устройство) — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:37`
- [[valeria-ovseannicova]] — первый автор 001; соавтор 002, 003; оператор воспроизведения плазменного эффекта — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:41`
- [[denis-banchenko]] — первый автор 002 и 003, соавтор 001 — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3`
- [[mykhailo-kapustin]] — соавтор всех трёх — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:7`
- [[ivan-savelev]] — соавтор 001 и 002 — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`
- [[kyryl-zmiienko]] — соавтор 002 и 003 — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:7`
- [[alexander-ovsyannikov]] — возможно тот же человек, что автор 001 «Alexandr Ovseannicov» (тождество не установлено) — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`
- [[fbhfs-patent]] — источник воздействия в 003 — FBHFS, KZ 2025/1095.1; заявка, патент не выдан — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:27`, `:149`
- [[hyperbolic-blood-plasma]] — «аспект первый» 003: коагуляция плазмы — `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:31`
- [[hyperbolic-saccharomyces]] — «аспект второй» 003: рост дрожжей — `:57`
- [[hyperbolic-plants]] / [[hyperbolic-agricultural]] — «аспект третий» 003: растения, предварительные наблюдения — `:79`
- [[channel-19-21-taxonomy]] — CH19 «acceleration» / CH21 «deceleration» как программные идентификаторы каналов — `:19`
- [[ecp-2026-04-04-session]] — датасет плазмы имеет внутренний идентификатор ECP-2026-04-04 — `:41`
- [[osf]] — пре-регистрации osf.io/gwa9e и osf.io/vxkum — `:153`, `:155`
- [[arcanum12th-education]] — дрожжевая лабораторная работа проведена на когорте arcanum12th.education (апрель 2026) — `:67`
- [[asrp-too-pnir-kazakhstan]] — в статье «правообладатель» заявки FBHFS («ТОО ПИНР», BIN ***REMOVED***) (источник пишет так; реестр: заявители — физлица, ТОО — адрес/плательщик пошлин; решение владельца 2026-11-19) — `:149`
- [[kazpatent]] — заявка 1095.1 на экспертизе по существу — `:149`
- [[uap-reverse-engineering]] — 002 включает академическую UAP-литературу и DIA DIRD #26 (тематическая связь) — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:15`
- [[pub-forecasting-banchenko-technology]] / [[banchenko-technology-patent]] — 002 опирается на «Banchenko-Technology cycle» как межмозговой распределённый контур — `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:15`
- [[daat-crystal]] — НЕ упоминается ни в одной из трёх статей (в т.ч. в 001); черновик «Biophysical interactions of crystals with the human nervous system» не опубликован — `sources/research-hub/journal/documents/migration-skipped.md:27`

## Доказано / заявлено

> Глубокое чтение 2026-11-19, repo @`029ad605`. Префикс `J/` = `sources/research-hub/journal/documents/`. Входные данные: `materials/harvest/deep/asrp-science-journal.json` (не канон).

ASRP.science is ASRP's self-published journal; the repository mirrors its three DOI-registered articles (10.66082/asrp-2026-001 to -003): an uncontrolled pilot report on the Inspira-X breathing-biofeedback device (N=77), a theoretical and partly speculative article on reincarnation, and a combined report of preliminary experiments on a proprietary 'hyperbolic field' emitter in blood plasma, yeast and plants. Peer review is not documented, no raw data are included, and the authors themselves describe the experimental results as preliminary and not proof; the related Kazakh patent filing is an application, not a granted patent.

### Доказано (есть в репозитории)

- ASRP publishes under its own Crossref DOI prefix. (`J/archive/README_2026-11-19_pre-showcase.md:142`)
- All three DOIs were checked against the Crossref REST API by the repo owners. (`J/documents/README.md:34`)
- The journal DB is thin: 9 rows, 3 real articles, 7 'todo' placeholders (measured by the repo owners from a DB export). (`J/migration-skipped.md:5`)
- Live site and public GraphQL matched the DB export at check time (2 articles, 9 authors) before 003 was inserted. (`J/archive/README_2026-11-19_pre-showcase.md:98`)
- Article 003 itself documents its own negative/null results (CH19 morphology not confirmed; cycle 1 inverts; percipient at chance). (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:73`)
- Article 003 reports that the one significant plasma detector does not survive multiplicity correction. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:53`)

### Заявлено, но не доказано

- Journal is described as peer-reviewed; no review record exists in the repo. (`J/archive/README_2026-11-19_pre-showcase.md:55`)
- 001 concludes statistically significant superiority over other breathing methods; no test, p-value or comparator protocol is given. (`J/documents/inspira-x/content.en.md:129`)
- 001 claims the elderly effect is 'practically unattainable with other correction methods'; no comparison arm is described. (`J/documents/inspira-x/content.en.md:91`)
- 002 explicitly concedes lack of empirical proof for reincarnation. (`J/documents/reincarnation-interdisciplinary-research/content.en.md:13`)
- 002 aspect 5 is self-declared speculative, no empirical verification. (`J/documents/reincarnation-interdisciplinary-research/content.en.md:15`)
- 003 calls plasma + yeast 'a confirmed, though preliminary, empirical line' although its own plasma p-value fails correction. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:121`)
- 003 final statement: reproducible but preliminary signal, not proof. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:13`)
- 003 states external replication from published data is impossible (proprietary emitter). (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:137`)

### Статус сейчас

- Repo status 'built', mode Content Hub, last updated July 2026. (`J/metadata.yaml:18`)
- Disclaimer: repo is a mirror, not verification of the articles' scientific claims. (`J/archive/README_2026-11-19_pre-showcase.md:208`)
- 003 patent application is under examination; none granted. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:149`)
- 003 plasma line: no ethics approval / consent / biosafety protocol on record. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:145`)
- 002 issue number unresolved (PDF 'Issue No.2' vs site 'Issue 1 / Article 2'); pending editorial clarification. (`J/documents/reincarnation-interdisciplinary-research/metadata.yaml:14`)
- 002 full text only as a 34-page Russian PDF; the markdown holds the abstract only; no English full text exists. (`J/documents/reincarnation-interdisciplinary-research/metadata.yaml:35`)
- Yeast pre-registration osf.io/vxkum is not publicly accessible (HTTP 401). (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:155`)

### Связи по глубокому чтению

Только связи с цитатой; цель существует в памяти.

- [[channel-17]] — описывает: CH17 found a posteriori; exploratory (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:19`: «its effect a priori unknown and discovered a posteriori»)
- [[hyperbolic-field-theory]] — упоминает: authors disclaim physical meaning of the name (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:131`: «The term "hyperbolic field" itself has a correct physical meaning only in hyperbolic metamaterials [30]»)

### Поправки глубокого чтения

Сверка досье с полным клоном; приоритет над утверждениями выше о sparse-клоне. Формат: было → в репозитории → поправка.

- **Было:** 001 table problems: only QoL 19.11% vs recomputed +27.6% is noted. → **В репозитории:** More inconsistencies: text 'RR by more than 25%' vs Table 1 -24.70%; Table 3 RR 32.00% vs recomputed -27.6%; Table 4 Inspira-X row does not match Table 1/2 absolute changes; comparator rows have no described arms. (`J/documents/inspira-x/content.en.md:72`) → **Поправка:** Add these to the dossier's internal-inconsistency list for 001.
- **Было:** 002: 34-page RU PDF unread; role of 'Banchenko-Technology cycle' an open question; thin 'ties' only by theme. → **В репозитории:** PDF text read: 002 cites ASRP's own [44] lucid-dreaming (JBN.1000134), [45] dream sync (OSF BKFHX), [46] Forecasting (Hypothesis 2 = hyperbolic fields, 'inconclusive', R2~0.111), [47] OSF GWA9E preregistration (the origin of 003), [99] Arcanum12th, [100] Blokhin Cubbit Theory. §9 gives untested predictions P1-P4. (`J/documents/reincarnation-interdisciplinary-research/pdf/reincarnation-interdisciplinary-research.ru.pdf:p10`) → **Поправка:** Link pub-reincarnation to pub-forecasting-banchenko-technology, pub-lucid-dreaming-induction, pub-dream-synchronisation, arcanum12th-education, ilya-blokhin and to osf GWA9E; resolve the open question.
- **Было:** Dossier treats 002 as having no empirical results and 003 as the empirical paper; no cross-article consistency check. → **В репозитории:** 002 (May 2026) says ASRP experiments observe 'empirical correlates' (plant germination dynamics, plasma reaction rates) of hyperbolic-field time modulation; 003 (June 2026) says its plant photos 'carry no evidential weight' and the plasma p-value fails correction. 002 also tells readers the pre-registered results 'will be published' - 003 is that publication. (`J/documents/reincarnation-interdisciplinary-research/pdf/reincarnation-interdisciplinary-research.ru.pdf:p17`) → **Поправка:** Record 002 as overclaiming relative to 003; add forward link 002 -> 003 via OSF GWA9E.
- **Было:** Dossier summary of 003 §6: plasma + yeast 'confirmed' vs §3 p-value not retained (noted); FBHFS 'applicant' = rights holder LLP. → **В репозитории:** 003 §2 literally says FBHFS is 'protected by patent' while §11 says application only; and the article names ASRP LLP (ТОО ПИНР) as rights holder, which conflicts with the owner ruling that applicants are individuals. Facts only, not resolved. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:27`) → **Поправка:** Dossier: quote both §2 and §11 wording; mark LLP-as-rights-holder as 'per article, conflicts with owner ruling 2026-11-19'.
- **Было:** Dossier: 003 headline plasma numbers 78/65/41% listed as 'unblinded'. → **В репозитории:** The abstract opens with these unblinded figures; the paper's own method says the unblinded pass is subject to label priming, so the abstract's headline numbers are the weakest-evidence ones. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:13`) → **Поправка:** Add to dossier that the abstract headline rests on the unblinded pass; blinded best = Gemini 57.9% p=0.027, uncorrected.
- **Было:** Hub README says 3 articles, Crossref-verified. → **В репозитории:** Hub README table still marks 003 as '⚠ not yet registered' and the Overview/status lines still say '2 migrated / 2 active articles'; metadata.yaml says migrated_documents_count 2 and crossref_verified true for 003. (`J/archive/README_2026-11-19_pre-showcase.md:152`) → **Поправка:** Note the repo README is stale on 003 registration; trust metadata.yaml (Crossref-verified 2026-07-19).
- **Было:** Dossier: 'peer-reviewed' label is unsupported; open question who reviewed. → **В репозитории:** Confirmed: README calls the journal peer-reviewed; the repo seed table calls 001/002 'self-published, ASRP Science'; Reincarnation's own text says ASRP.science is 'собственным каналом' (the authors' own channel). No reviewer/editor/dates anywhere. (`J/archive/README_2026-11-19_pre-showcase.md:341`) → **Поправка:** Upgrade dossier wording: 'self-published; peer review undocumented' (answer to its open question: nothing in repo).
- **Было:** Dossier lists plants as [[hyperbolic-plants]]/[[hyperbolic-agricultural]] without noting the plant RCT status. → **В репозитории:** All 13 cells of the planned RCT (protocol v8.3, 6 crops, 8 substrates) are empty; the only dated comparison is a single replicate with mould on the control and unspecified channel. (`J/documents/chrono-regulatory-hyperbolic-field/content.en.md:117`) → **Поправка:** State in hyperbolic-agricultural/plants pages that no randomized plant comparison exists (per 003).


## Расхождения с памятью

- Память: `maps/publication-lineage.md:31` — 001 «текст локально недоступен (study-репо приватное)». Репо: полный текст EN/RU присутствует (`sources/research-hub/journal/documents/documents/README.md:23`).
- Память: `maps/publication-lineage.md:32` — 002 «текст локально недоступен», «entity нет», обоснований «—». Репо: есть аннотация EN/RU, 7 авторов, дата 2026-05-17, тип «Theoretical Article» (`sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/README.md:18`–`:20`).
- Память: `materials/identifiers.md:118` — 002 упоминается «только в `sources/research-hub/README.md`», отсюда отложенное создание entity. Репо даёт точное название и авторов — препятствие снято.
- Память: `materials/identifiers.md` и `maps/publication-lineage.md` не знают статью 003 (DOI 10.66082/asrp-2026-003). Репо: «Active, published, DOI-bearing articles | 3» (`sources/research-hub/journal/documents/documents/README.md:21`).
- Память: `maps/publication-lineage.md:61` — «Работы 8–9 изданы под собственным Crossref-префиксом … не независимая валидация». Репо: журнал назван «peer-reviewed» (`sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:55`), но тут же — дисклеймер об отсутствии независимой верификации (`:206`); противоречия по существу нет, но ярлык «peer-reviewed» в репо ничем не подкреплён.
- Память: `maps/overview.md:93` — ASRP.science «рецензируемый журнал». Репо добавляет полное название «ASRP Journal of Ontology & Complex Systems» и то, что БД журнала «genuinely thin»: 3 статьи + 7 заглушек (`sources/research-hub/journal/documents/archive/README_2026-11-19_pre-showcase.md:62`).
- Память: `maps/publication-lineage.md:31` — 001 датирована «2026». Репо: шапка «Sept. 13, 2025», БД 2026-04-11 (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:5`).
- Память: `materials/identifiers.md:61` — название 001 «Inspira-X clinical validation». Репо: Crossref-сверенное название «Clinical Validation of the Inspira-X System: A Methodology for Correcting Breathing Patterns via Biofeedback» (`sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:1`, `:29`).

## Открытые вопросы

- Кто и как рецензировал статьи (редколлегия, рецензенты, сроки)? Есть ли ISSN?
- 001: какие тесты дали «статистическую значимость»; было ли этическое одобрение; почему дата 2025 при DOI 2026?
- 002: что содержит 34-страничный русский текст (в markdown не перенесён); какова роль «Banchenko-Technology cycle»?
- 003: физические параметры поля (интенсивность, частота, доза); будет ли независимое воспроизведение; получено ли задним числом согласие доноров?
- Что такое детектор «Groq» на рис. 1 статьи 003?
- Кто такие авторы Nikolai Khorev, Uladzislau Semiletau, Galina Ovseannicova, Alexandr Ovseannicov (аффилиации в markdown не приведены)?
- Что это за «печатный выпуск Issue 07/2025», упомянутый на сайте?

## Что не прочитано

- `README.md` корня (368 строк) — прочитаны обзор, снимок хаба, дисклеймер и фрагмент приложения (grep + диапазоны 53–64, 88–100, 204–210, 256–264); история сборки в приложении — не полностью.
- `content.ru.md` статей 001 и 003 — не читались (EN прочитаны полностью); `content.ru.md` статьи 002 — прочитан.
- `images/figures/metadata.yaml` (141 строка) — только grep по расхождениям; `images/cover/metadata.yaml` ×3 — не читались.
- PDF, LaTeX, изображения — отсутствуют в текстовом клоне (в т.ч. 34-стр. PDF статьи 002).
