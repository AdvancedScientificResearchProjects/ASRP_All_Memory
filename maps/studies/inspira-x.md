---
title: "Study dossier — INSPIRA-X STUDY / ИССЛЕДОВАНИЕ INSPIRA-X"
title_ru: "Досье исследования — INSPIRA-X STUDY / ИССЛЕДОВАНИЕ INSPIRA-X"
type: moc
lang: ru
source: "sources/research-hub/studies/inspira-x/README.md"
related: ["[[inspira-x]]", "[[inspira-x-patent]]", "[[pub-inspira-x-validation]]"]
status: draft
updated: 2026-11-19
---
# INSPIRA-X STUDY / ИССЛЕДОВАНИЕ INSPIRA-X

> Досье собрано агентом-харвестером 2026-11-19 по ТЕКСТОВЫМ файлам репозитория исследования (данные, скрипты и PDF не читались). Это «что говорит сам репозиторий», с путями `sources/research-hub/…:строка` (папка субмодуля может быть пуста — см. `index.md` § Источники). `status: draft`: владельцем не утверждено. Обзор экосистемы — [overview](../overview.md).

## Суть

Репозиторий `Inspira-X_Study` — «многотрековый хаб» из двух треков: «Product & Hardware» (устройство, внутренний софт, два патента, roadmap) и «Clinical Validation» (статья валидации, методология биофидбека, «22 дыхательные методики»). Inspira-X описан как программно-аппаратная платформа дыхательной диагностики: двухканальный пневмограф (грудное + брюшное дыхание) + ЭКГ-синхронизация + ИИ-анализ дыхательных паттернов для медицины, спорта и реабилитации. Сам репозиторий — вторичный синтез: все факты взяты из одного data-pack (сбор 2026-07-10) и продуктовой страницы `asrp.tech/en/projects/inspira-x`; собственных данных, протоколов и кода в нём нет. Содержание клинической статьи (выборка, результаты) в study-репо отсутствует и помечено как гэп; оно есть только в смонтированном журнале `sources/research-hub/journal/documents/` (см. раздел «Результаты»). Репозиторий сам объявляет продукт «research-stage» и не сертифицированным медицинским изделием.

## Статус и хронология

- Статус репо: «ACTIVE / АКТИВЕН», режим «Hub» — `sources/research-hub/studies/inspira-x/README.md:13`, `sources/research-hub/studies/inspira-x/README.md:20`.
- Версия 1.0 (Hub structure), Last Updated «July 2026» — `sources/research-hub/studies/inspira-x/README.md:365`, `sources/research-hub/studies/inspira-x/README.md:372`.
- Итоговая строка статуса: оба трека заполнены; основной патент provisional (экспертиза по существу ожидается); краудфандинг в подготовке, даты нет — `sources/research-hub/studies/inspira-x/README.md:367`.
- Data-pack собран 2026-07-10 — `sources/research-hub/studies/inspira-x/intake/inspira-x-data-pack.md:1`.
- Видимость репо: private (поправка метаданных 2026-07-18) — `sources/research-hub/studies/inspira-x/metadata.yaml:19`.
- Период охвата: Трек 1 — 2025–2026, Трек 2 — 2026 — `sources/research-hub/studies/inspira-x/metadata.yaml:71`, `sources/research-hub/studies/inspira-x/metadata.yaml:83`.
- Пре-регистраций (OSF и т.п.) в репо нет; версионных тегов продукта нет («no live public API or versioned product page») — `sources/research-hub/studies/inspira-x/README.md:68`.
- Команда (по продуктовой странице): Denis Banchenko (CEO & Founder; Program Director), Mykhailo Kapustin (CTO & Founder), Valeria Ovseannicova (Chief Biomedical Engineer & Founder) — `sources/research-hub/studies/inspira-x/README.md:167`, `sources/research-hub/studies/inspira-x/README.md:168`, `sources/research-hub/studies/inspira-x/README.md:169`.
- Ivan Savelyev намеренно НЕ включён в команду хаба («not listed on the Inspira-X product page») — `sources/research-hub/studies/inspira-x/metadata.yaml:104`.
- Патент KZ 2025/0914.1 (No. 399693): «формальная экспертиза пройдена; по существу ожидается — PROVISIONAL», не сверено с кабинетом Kazpatent — `sources/research-hub/studies/inspira-x/metadata.yaml:34`, `sources/research-hub/studies/inspira-x/metadata.yaml:35`.
- Статья: журнал даёт две даты — шапка PDF «Sept. 13, 2025», запись БД `publication_date: 2026-04-11` — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:5`, `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:18`.

## Дизайн и протокол

Study-репо протокола не содержит. Ниже — (а) описание устройства из study-репо, (б) дизайн валидации из журнальной статьи.

**(а) Устройство (по продуктовой странице, заявлено):**
- Двухремневой носимый пневмограф с регулируемыми ремнями — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:57`.
- Растяжимые сенсоры на проводящей нити (smart-clothing) — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:58`.
- Модули обработки сигнала на микроконтроллере; ЭКГ-электрод для синхронизации сердечного ритма; передача данных на ПК-софт — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:59`, `:60`, `:61`.
- Софт: ИИ-адаптивный модуль интерпретации, нейросети для паттерн-анализа и рекомендаций, ПК-платформа — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:75`, `:76`, `:77`.
- Возможности: двухканальный мониторинг, ЭКГ-синхронизация, real-time биофидбек, «22 breathing methodologies», калибровка/визуализация — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:35`–`:41`.
- Модели/спецификации компонентов, частоты дискретизации, прошивка — в репо не указаны.

**(б) Валидационное исследование (журнал, статья 10.66082/asrp-2026-001):**
- Дизайн: «pilot observational research», набор «outside of clinical settings» — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:27`.
- Выборка N=77: взрослые n=44 (18–64), пожилые n=28 (65–82), дети n=5 (10–14) — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:27`, `:29`, `:30`, `:31`.
- Доля с хроническими/перенесёнными респираторными состояниями ≈ 48% — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:33`.
- Устройство в статье: двухканальный пневмограф (грудь + живот, эластичные ремни) с визуализацией в реальном времени — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:37`.
- Протокол: 4 недели, 6–7 сессий в неделю по 10–20 минут; режимы — статическое диафрагмальное дыхание под визуальным контролем, медленный вдох/выдох (pacing), паттерны 4-4-4-4 и 4-7-8 — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:41`–`:45`.
- Конечные точки (до/после): SpO₂, ЧД (RR), ЧСС (HR), FEV1, FVC, mMRC, QoL — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:49`.
- Контрольной группы, рандомизации, ослепления в тексте не описано; сравнение «систем коррекции» дано таблицей без описания групп и их n — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:109`–`:117`.

## Данные и артефакты

- В study-репо: только markdown/yaml-синтез (README, SPEC, STYLE_GUIDE, metadata, два MASTER-файла, patents, roadmap, каталоги, ecosystem-relations, intake).
- «No raw tool dumps, code, or API exports exist for Inspira-X»; `raw/` — только провенанс-указатель на продуктовую страницу, контрольных сумм нет — `sources/research-hub/studies/inspira-x/product-and-hardware/raw/PROVENANCE.md:3`, `:20`.
- Код, демо, публичный API не опубликованы — `sources/research-hub/studies/inspira-x/intake/inspira-x-data-pack.md:56`.
- Диаграмма `product-and-hardware/diagrams/inspira-x-signal-flow.mmd` упомянута, но в текстовом клоне отсутствует — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:84`.
- Список 22 методик в репо отсутствует: таблица-заглушка «1–22 TO VERIFY» — `sources/research-hub/studies/inspira-x/clinical-validation/analysis/breathing-methodologies.md:38`.
- Статья: полные тексты EN/RU + PDF + LaTeX-исходник лежат в журнале; первичных данных участников (сырые сигналы, индивидуальные таблицы) нет нигде — `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:22`–`:38`.
- Патентная документация — во внешних репо личного аккаунта `denisbanchenko/Kazpatent_*`, в study-репо не скопирована — `sources/research-hub/studies/inspira-x/product-and-hardware/catalog/sources.md:13`, `:14`.

## Результаты — как заявлено в репозитории

Study-репо результатов не содержит («does not provide the paper's abstract, sample size, or results») — `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:58`. Числа ниже — из журнальной статьи.

- SpO₂ 94.2±1.9 → 98.0±1.4 (+4.03%), N=77 — измерено (до/после, без контроля) — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:63`.
- ЧД 16.6±3.2 → 12.5±2.6 (−24.70%) — измерено — `:64`.
- ЧСС 78.4±9.8 → 71.6±8.9 (−8.67%) — измерено — `:65`.
- FEV1 81.1±14.7 → 86.8±13.9 (+7.03%); FVC 87.5±13.8 → 92.8±13.2 (+6.06%); FEV1/FVC 72.4 → 76.6 (+5.80%) — измерено — `:66`, `:67`, `:68`.
- Клинические шкалы (n=31): mMRC медиана 2 → 0–1; QoL 58.7 → 74.9 (+16.2) — измерено — `:82`, `:83`.
- «In 71% of patients with baseline dyspnea, a clinically significant reduction in symptoms» — измерено (критерий не определён) — `:87`.
- Пожилые (n=28): SpO₂ 93.8→97.0; ЧД 17.4→12.6; ЧСС 82.3→73.8; FEV1 74.2→82.1; QoL 55.1→73.4 — измерено — `:97`–`:101`.
- Сравнение режимов (Δ): Inspira-X (диафрагм.) SpO₂ +3.0 / RR −5.1 / HR −8.9 / QoL +19.4 против Buteyko/VEDB +2.2 / −4.0 / −6.5 / +15.2 и паттернов 4-4-4-4, 4-7-8 — измерено (группы и n не описаны) — `:113`–`:117`.
- «максимальный эффект у пожилых … practically unattainable with other correction methods» — интерпретация — `:91`.
- «statistically significant positive impact … was demonstrated» — интерпретация (в тексте нет ни одного p-значения, теста или доверительного интервала) — `:129`.
- Объяснение эффекта через автономную нервную систему и «сознательное вовлечение» — интерпретация (гипотеза авторов) — `:125`.
- Roadmap: автономная диагностика, cloud-аналитика, телемедицина, раннее выявление — план (без дат) — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/roadmap.md:14`–`:18`, `:31`.
- Краудфандинг Kickstarter-класса «в подготовке»; pre-launch donate-ссылка `asrp.tech/ru/donate/asrp`; pre-order'ы → ASRP LLC (Florida) — план — `sources/research-hub/studies/inspira-x/intake/inspira-x-data-pack.md:46`.

## Ограничения и оговорки

**Заявленные самим репо:**
- «not a certified medical device … All findings are preliminary» — `sources/research-hub/studies/inspira-x/README.md:352`.
- Патент 0914.1: «PROVISIONAL, not granted», подан в отдельном патентном аккаунте, отсутствует в аутентифицированном кабинете Kazpatent — `sources/research-hub/studies/inspira-x/README.md:283`, `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:122`.
- Сверка номеров патентов — «internal cross-check only», не независимая верификация — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:118`.
- Связь с ASRP.drift — «architectural/identity-level only. Zero engineered data-flow or schema» — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:37`.
- Связь с DAAT Crystal — «declarative — not a documented technical interface»; возможно «marketing label» — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:72`, `:79`.
- Независимых упоминаний в прессе нет — `sources/research-hub/studies/inspira-x/intake/inspira-x-data-pack.md:58`.
- Дата запуска краудфандинга не зафиксирована — `sources/research-hub/studies/inspira-x/intake/inspira-x-data-pack.md:57`.
- Статья self-published (ASRP — собственный Crossref-издатель, префикс 10.66082) — `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:17`.

**Внутренние несостыковки, найденные при чтении:**
- Название статьи: в study-репо «Methodology for Correcting Breathing Patterns via Biofeedback» (`sources/research-hub/studies/inspira-x/metadata.yaml:52`), в журнале — «Clinical Validation of the Inspira-X System: A Methodology for…» (`sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:1`).
- Авторство: study-репо называет только «Co-author Denis Banchenko» (`sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:21`); в журнале 6 авторов, первый — Valeria Ovseannicova, и среди них Ivan Savelev, которого хаб исключил из команды (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`).
- Гэп «sample size, results absent» (`sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:155`) устарел: текст статьи лежит в соседнем субмодуле журнала.
- Статья описывает устройство только как двухканальный пневмограф; ЭКГ-канал, ИИ-анализ, «22 методики» и DAAT Crystal в тексте статьи не упоминаются (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:37`) — значит, утверждение «paper validates … respiratory biosensor within the DAAT Crystal stack» (`sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:37`) текстом статьи не подкреплено.
- Арифметика статьи: текст — «decrease in RR by more than 25%», таблица — −24.70 (`content.en.md:72` против `:64`); в табл. 3 заявленные проценты не совпадают с пересчётом из Pre/Post (напр. ЧД 17.4→12.6 = −27.6%, заявлено 32.00%; QoL 55.1→73.4 = +33.2%, заявлено 28.48%) — `:98`, `:101`; в табл. 2 QoL +16.2 от 58.7 = 27.6%, заявлено 19.11% — `:83`. (Пересчёт мой, не из репо.)
- Табл. 4 даёт для Inspira-X ΔSpO₂ +3.0, а табл. 1 — 94.2→98.0 (+3.8 п.п.) — `:113` против `:63`; откуда взяты сравнительные группы, не сказано.
- В статье нет раздела об этике/информированном согласии при участии детей (n=5) и пожилых; нет заявления о конфликте интересов, хотя авторы — основатели и заявители патента.
- Шапка «Sept. 13, 2025» при DOI `asrp-2026-001` и дате публикации 2026-04-11 — `content.en.md:5`.
- README называет патентов «2 (1 primary + 1 complementary)», при этом оба — заявки, не выданные патенты — `sources/research-hub/studies/inspira-x/README.md:129`.

## Связи с экосистемой ASRP

- [[inspira-x-patent]] — основной патент устройства, заявка KZ 2025/0914.1 (No. 399693), provisional — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:18`
- [[biophotonic-patent]] — комплементарный нейродиагностический патент KZ 2025/1097.1, «не основной», без собственной сущности-проекта — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:35`
- [[pub-inspira-x-validation]] — статья валидирует устройство (Трек 2 → Трек 1) — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:118`
- [[daat-crystal]] — Inspira-X заявлен компонентом «respiratory biosensor» DAAT-стека (кристалл + Inspira-X + нейроинтерфейс) — `sources/research-hub/studies/inspira-x/README.md:244`
- [[hyperbolic-daat-crystal]] — протокол валидации DAAT (EEG/HRV/GSR) не сверен с каналами Inspira-X: папка была не выгружена — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:76`
- [[asrp-drift]] — Inspira-X = «module of» (респираторный модуль нейроинтеграции) — `sources/research-hub/studies/inspira-x/README.md:247`
- [[sports-nutrition-cluster]] — B2B-таргет: биофидбек как adjunct-продукт — `sources/research-hub/studies/inspira-x/README.md:249`
- [[asrp-too-pnir-kazakhstan]] — держатель ИС (BIN ***REMOVED***, Байконур) — `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:20`
- [[inspira-x-crowdfunding]] / [[crowdfunding-inspira-x]] — кампания Kickstarter-класса в подготовке — `sources/research-hub/studies/inspira-x/README.md:253`
- [[asrp-llc-florida]] — получатель pre-order'ов — `sources/research-hub/studies/inspira-x/README.md:255`
- [[kazpatent]] — ведомство; заявка 0914.1 вне аутентифицированного кабинета — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:122`
- [[asrp-science]] — издатель статьи (собственный Crossref-префикс 10.66082) — `sources/research-hub/studies/inspira-x/clinical-validation/catalog/publications.md:17`
- [[denis-banchenko]] — CEO & Founder, директор программы, соавтор статьи — `sources/research-hub/studies/inspira-x/README.md:167`
- [[mykhailo-kapustin]] — CTO & Founder — `sources/research-hub/studies/inspira-x/README.md:168`
- [[valeria-ovseannicova]] — Chief Biomedical Engineer & Founder; первый автор статьи — `sources/research-hub/studies/inspira-x/README.md:169`, `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`
- [[ivan-savelev]] — соавтор статьи, но не в команде хаба — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`
- [[gfs]], [[gms]] — «сиблинг»-репо, заводимые параллельно; Inspira-X единственный без публичного API — `sources/research-hub/studies/inspira-x/README.md:67`
- [[pub-forecasting-banchenko-technology]] — анти-коллизия: DOI 10.33425/2690-8077.1119 раньше ошибочно приписывался Inspira-X — `sources/research-hub/studies/inspira-x/README.md:303`
- [[arcanum12th-education]] — курс Breathing Practices рассмотрен и отклонён как несвязанный — `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:190`

## Расхождения с памятью

- Память: `maps/publication-lineage.md:31` — «текст локально недоступен (study-репо приватное)». Репо: полный текст EN/RU есть в журнальном субмодуле — «Documents with full body content | 2 (Inspira-X, …)» (`sources/research-hub/journal/documents/documents/README.md:23`). Память можно дополнить: N=77, пилотное наблюдательное, 4 недели.
- Память: `maps/clusters/rnd.md:229` — «Inspira-X: список 22 методик + метрики статьи (только с DOI-страницы)». Репо: метрики статьи теперь доступны в журнале; списка 22 методик нет ни в study-репо, ни в статье (в статье 3 режима тренировки + сравнение с Buteyko).
- Память: `maps/publication-lineage.md:31` датирует статью «2026». Журнал: шапка «Sept. 13, 2025», публикация 2026-04-11 (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:5`, `metadata.yaml:18`).
- Память: `maps/clusters/rnd.md:136` — «нейромодуль в ASRP.drift». Репо: «respiratory module» / «neuro-integration modules» — формулировки смешаны (`sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:30`, `README.md:247`).
- Память: `maps/clusters/rnd.md:72`–`73` — DAAT-исследование «bilateral-confirmed Inspira-X bundle». Репо Inspira-X: проверить это локально не удалось, папка DAAT была пуста (`sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:79`); и сама статья DAAT не упоминает.
- Память: `maps/overview.md:95` — «двухканальный пневмограф + ЭКГ», «заявка вне кабинета Kazpatent, стадия не верифицируема» — совпадает с репо (`sources/research-hub/studies/inspira-x/README.md:283`).
- Память: `materials/identifiers.md:61` — RG 404163473, DOI 10.66082/asrp-2026-001 — совпадает (`sources/research-hub/studies/inspira-x/metadata.yaml:56`).
- Память: `materials/identifiers.md:32` — registrant префикса «Advanced Scientific Research Projects LLC». Репо называет издателя «ASRP Science», журнал — «ASRP Journal of Ontology & Complex Systems» (`sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:6`).
- Добавление: в памяти нет авторского состава статьи (6 авторов, включая Alexandr Ovseannicov и Galina Ovseannicova) — `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3`.

## Открытые вопросы

- Какие именно 22 дыхательные методики поддерживает устройство и где они перечислены?
- Использовался ли ЭКГ-канал и ИИ-модуль в валидационном исследовании (в статье описан только пневмограф)?
- Какие статистические тесты и p-значения стоят за «statistically significant»; откуда группы сравнения табл. 4 и каков их размер?
- Было ли этическое одобрение и информированное согласие (в т.ч. для детей)?
- Существует ли серийный/предсерийный образец, сколько устройств изготовлено, какие компоненты (МК, сенсоры)?
- Каков текущий официальный статус заявки KZ 2025/0914.1 и в каком аккаунте она ведётся?
- Параметры краудфандинга: площадка, цель сбора, цена устройства, дата.
- Что именно Inspira-X передаёт в ASRP.drift и DAAT Crystal (схема данных)?

## Что не прочитано

- `SPEC.md` (368 строк) и `STYLE_GUIDE.md` (158) — проектные/шаблонные документы; SPEC просмотрен только grep-ом, STYLE_GUIDE не читался.
- `product-and-hardware/README.md`, `clinical-validation/README.md` — трек-README, дублируют MASTER-файлы; не читались построчно.
- `diagrams/*.mmd`, PDF/LaTeX статьи, изображения — отсутствуют в текстовом клоне.
- `content.ru.md` журнальной статьи — не читался (EN-версия прочитана полностью).
- Внешние патентные репо `denisbanchenko/Kazpatent_*` и продуктовая страница — вне доступа (без сети).
