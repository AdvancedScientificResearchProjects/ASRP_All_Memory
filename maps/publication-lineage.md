---
title: "Publication Lineage — what each ASRP paper adds and which product it feeds"
title_ru: "Линия публикаций — что добавляет каждая работа ASRP и какой продукт она питает"
type: moc
lang: ru
source: "sources/research-hub/README.md"
related: ["[[pub-lucid-dreaming-induction]]", "[[pub-banchenko-market]]", "[[pub-dream-synchronisation]]", "[[pub-forecasting-banchenko-technology]]", "[[pub-grivtsova-stress]]", "[[pub-gms-gfs-whitepaper]]", "[[pub-bci-neural-review]]", "[[pub-inspira-x-validation]]", "[[pub-reincarnation]]", "[[pub-chrono-regulatory]]", "[[gfs]]", "[[gms]]", "[[kapusta-money]]", "[[asrp-exchange]]", "[[arcanum12th-bot]]"]
status: verified
updated: 2026-11-19
---

# Линия публикаций ASRP: что на чём стоит

Отвечает на вопросы «на каких публикациях основан X», «как работы связаны между собой», «какая у этого
эмпирическая база». Построено чтением PDF в `sources/research-hub/reports/<slug>/` (харвест 2026-11-19;
ссылка вида `…pdf:p4` = страница PDF). Номера/DOI — канон в `materials/identifiers.md` § DOI публикаций.
Общая картина экосистемы — [overview](./overview.md).

**Сверка 2026-11-19:** строки 8–10 заполнены по текстам статей журнала ASRP Science (досье
[asrp-science-journal](./studies/asrp-science-journal.md), пути `sources/research-hub/journal/documents/documents/<slug>/content.en.md:строка`);
строки 1–3 сверены с досье [banchenko-dream-research](./studies/banchenko-dream-research.md), 4 и 6 — с
[global-forecasting-system](./studies/global-forecasting-system.md) и [gms](./studies/gms.md). ⚠️ Нумерация строк здесь — хронологическая и
НЕ совпадает с номерами `#` в `materials/identifiers.md` § DOI (там статья о гиперболическом поле — #11).

## Цепочка (хронологически; каждая работа цитирует все предыдущие)

| # | Дата | Работа (entity) | DOI · журнал | Что добавляет | Что питает | Эмпирическая база (как заявлено) |
|---|---|---|---|---|---|---|
| 0 | 2018-08 | US Copyright TXu002114560 «Global Foresight System» | — (регистрация, не публикация) | фиксирует идею GFS за 6 лет до статьи; репо GFS (Track 4) приписывает второй номер VAu 001-625-508 — в реестре Copyright Office не подтверждён, см. `materials/identifiers.md` (не вносить как ID) | [[gfs]] | — |
| 1 | 2023-03 | [[pub-lucid-dreaming-induction]] | `10.15761/JBN.1000134` · Brain and Nerves (OAText) | **Banchenko Algorithm** — метод индукции осознанных сновидений (12 гипотез, дневник) | школа/курсы [[arcanum12th-education]] (по seed); study-репо связывает работу с [[arcanum12th-bot]] как «early methodology» (`sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:90`), а карточку курса считает промо без совпадения протокола (`sources/research-hub/studies/banchenko-dream-research/analysis/ecosystem-relations.md:49`); база всех следующих работ | 18 добровольцев, 7 завершили; без ЭЭГ (`banchenko-lucid-dreaming-induction.pdf:p4-5`). ⚠️ В study-репо n нет — только «90%» и «10%» (`…/MASTER_banchenko-algorithm.md:64-65`); при n=7 эти проценты требуют сверки по PDF |
| 2 | 2023-08 | [[pub-banchenko-market]] | `10.55186/2413046X_2023_8_8_414` · Moscow Economic Journal | **экономика**: NFT-токены авторов финансируют исследования сновидений («Banchenko-Market») | [[asrp-exchange]], [[kapusta-money]] — **вывод памяти**: study-репо таких связей не утверждает и называет трек «слоем финансирования исследований» (`sources/research-hub/studies/banchenko-dream-research/banchenko-market-economics/analysis/MASTER_banchenko-market.md:123-125`) | модельная статья; PDF в хабе отсутствует (`file: null`) |
| 3 | 2024-01 | [[pub-dream-synchronisation]] | `10.33140/IIMJ.02.01.06` · Intl Internal Medicine J (Opast) | **групповой слой + ИИ**: Mnemonic Dream Synchronization, тег-мемы, «ячейка Блохина», Kapustin Markers Algorithm / AI Dream Matching Model | [[arcanum12th-bot]] (дневник снов), matching-движок [[gfs]] | 8 участников, 366 снов, май–июль 2023 (`banchenko-dream-synchronization.pdf:p7`); до/после: 164/202 сна, осознанных 62/48 (число ОС **упало**), групповых 21/55 (`sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:18`, `:25`). Утверждение «тот же алгоритм Капустина переиспользован в GFS» кодом не подтверждено — в GFS-репо соответствие названо «conceptual, not a claim of 1:1 code correspondence» (`sources/research-hub/studies/global-forecasting-system/analysis/cross-track-synthesis.md:54`) |
| 4 | 2024-07 | [[pub-forecasting-banchenko-technology]] | `10.33425/2690-8077.1119` · Japan Journal of Research | **прогноз**: сопоставление дневников снов с новостями/биржей, «Beacons of Time», гипотеза H-поля, награды Kapusta; **впервые называет GFS** | [[gfs]], [[gfs-patent]], [[kapusta-money]] | 15 сновидцев с 2017 (число нигде в study-репо GFS не найдено — не подтверждено), 158 снов; сама статья даёт R²=0.111 при N=10 (Fig. 7) и незначимые коэффициенты (`forecasting-banchenko-technology.pdf:p8-9`; глубокое чтение GFS-репо @46b165a подтверждает, что R²=0.111 — цифра статьи 2024, не только сайта). В study-репо GFS число R²=0.111 приводится как заявление сайта (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:24`) — канон опирается на PDF (сильнее) |
| 5 | 2024-09 | [[pub-grivtsova-stress]] | `10.58372/2835-6276.1206` · AJMCRR | **физиология**: ЭЭГ→аудио альфа-нейротренинг; «Banchenko-Technology Set»; человек как биосенсор GFS | [[gfs]], линия ЭЭГ-диагностики ([[biophotonic-patent]]) | 25 пациентов центра «Стратегия», ЭЭГ до/после (`grivtsova-stress-diagnostics.pdf:p6-10`) |
| 6 | 2025-01 | [[pub-gms-gfs-whitepaper]] | `10.33140/JIBF.03.01.03` · J. of Investment, Banking and Finance (Opast) | **архитектура**: GMS как база ментальных структур, GFS — подпроект GMS, Mental Object, токенизация состояний на QRL, «криптовалюта» Kapusta, ASRP.exchange (⚠️ что именно Kapusta работает на QRL, study-репо GMS не находит ни в одном источнике — claims-ledger C25; нужна первичная цитата PDF) | [[gms]], [[gfs]], [[asrp-exchange]], [[kapusta-money]], [[quantum-resistant-ledger]] | нового эксперимента нет; «частично реализовано» — формулировка самой статьи (`gms-gfs-architectural-whitepaper.pdf:p12-13`) |
| 7 | 2025-10 | [[pub-bci-neural-review]] | без DOI (технический отчёт, RU) | **ландшафт железа**: каталог ЭЭГ-устройств и рынок BCI | [[asrp-drift]] (по реестру хаба; в тексте PDF drift не упомянут — ребро «reviews» в study-репо drift реестровое, не содержательное: сам репо признаёт, что PDF не прочитан, `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:51`, `:65`) | обзор, эксперимента ASRP нет |
| 8 | 2026-04 (шапка статьи: «Sept. 13, 2025»; запись БД 2026-04-11) | [[pub-inspira-x-validation]] — «Clinical Validation of the Inspira-X System: A Methodology for Correcting Breathing Patterns via Biofeedback», 6 авторов | `10.66082/asrp-2026-001` · ASRP Science («ASRP Journal of Ontology & Complex Systems», собственный импринт) | апробация устройства с биофидбеком: 4 недели тренировок, сравнение «до/после» | [[inspira-x]], [[inspira-x-patent]] | **N=77** (взрослые 44, пожилые 28, дети 5), пилотное наблюдательное, набор вне клиники; SpO₂ 94.2→98.0, RR 16.6→12.5, FEV1 81.1→86.8 (`sources/research-hub/journal/documents/documents/inspira-x/content.en.md:27`–`:33`, `:63`–`:66`). ⚠️ Контроль, рандомизация, ослепление и статистические тесты не описаны; «statistically significant» без p-значений; проценты в таблицах не сходятся с Pre/Post; разделов об этике и конфликте интересов нет. ЭКГ-канал, ИИ-анализ, «22 методики» и DAAT Crystal в тексте не упоминаются (`:37`) → claims-ledger C18 |
| 9 | 2026-05-17 | [[pub-reincarnation]] — «Reincarnation as an Object of Interdisciplinary Research and Its Legal, Social, and Political Implications…», 7 авторов | `10.66082/asrp-2026-002` · ASRP Science | **теоретическая рамка**: реинкарнация как междисциплинарный конструкт; пять аспектов + нормативный раздел о режиме CCAE; использует «Banchenko-Technology cycle» | — (продукта не питает) | выборки и эксперимента **нет**; пятый аспект сами авторы называют спекулятивным (`sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:13`–`:17`). В памяти — только аннотация: полный текст — 34-стр. русский PDF, английского полного текста не существует |
| 10 | 2026-07-19 | [[pub-chrono-regulatory]] — «Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants (Combined report on three experimental studies)», 4 автора | `10.66082/asrp-2026-003` · ASRP Science (в `identifiers.md` — #11) | **первая публикация по гиперболическому полю**: сводный отчёт трёх исследований; каналы CH0/CH17/CH19/CH21 — «software identifiers», параметры поля не раскрыты | [[hyperbolic-blood-plasma]], [[hyperbolic-saccharomyces]], [[hyperbolic-agricultural]], [[fbhfs-patent]] | плазма: 7 доноров, один оператор; неослеплённо CH19 78% / контроль 65% / CH21 41%; ослеплённо 11/19 = 57.9%, **p = 0.027 не выдерживает поправки на множественность** — «exploratory» (`sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:47`–`:53`). Дрожжи: CH17 +83% в циклах 2–3, **цикл 1 инвертирует порядок** (`:71`–`:75`). Растения: кале ≈ +34%, редис ≈ −21% (самоотчёт, n=3); перципиент 6/10, p ≈ 0.38 — нулевой результат; плановый RCT не проводился (`:95`–`:117`). Самооценка: «preliminary cross-system signal, not proof». Нет записей об этике/согласии доноров; авторы аффилированы с заявителями FBHFS; независимое воспроизведение исключено закрытостью излучателя (`:137`–`:149`) → claims-ledger C19–C21 |

## Ключевые связи (для ответа «как это связано»)

- **Методы → данные → прогноз → архитектура.** Работа 1 даёт метод вызова осознанных снов; работа 3 —
  синхронизацию группы и ИИ-модель сопоставления снов (Kapustin); работа 4 превращает дневники снов в
  прогнозы и вводит GFS; работа 6 описывает систему целиком (GMS ⊃ GFS, биржа состояний, Kapusta/QRL).
  Работа 2 и её «продолжение» (6) — экономический слой. Работа 5 добавляет ЭЭГ-физиологию.
- **Цитирование строго кумулятивное:** 3 цитирует 1; 4 цитирует 1, 2, 3; 5 цитирует 1–4; 6 цитирует 1–5 и
  называет себя продолжением работы 2 (`gms-gfs-architectural-whitepaper.pdf:p1,p4,p9`). Работа 9 использует
  понятие «Banchenko-Technology cycle»; цитирование в работах 8–10 по текстам не проверялось.
- **Люди.** D. Banchenko — corresponding author всех журнальных работ (в самиздат-статьях 8–10 — соавтор; состав 8: 6 авторов, 9: 7, 10: 4). M. Kapustin — соавтор с 2024-01
  (ИИ-модель). Ядро 2023–2024: Burilova, Shishkin, Mutsalkhanova-Yushchenko; в 2025 состав сменяется на
  Ovseannicova, Bilovodenko, Savelev, Sepehri, Grivtsova.
- **Патенты ↔ публикации.** Хаб связывает патентные заявки с исследованиями (study-репо), но НЕ с
  публикациями напрямую. Прямая линия есть только у GFS: работа 4 → заявка KZ 2025/1096.1 ([[gfs-patent]]).
- **Гиперболическое поле.** До 2026-07-19 у исследований H-поля публикаций не было; теперь есть **одна — работа 10**
  ([[pub-chrono-regulatory]], `10.66082/asrp-2026-003`): сводный отчёт по плазме, дрожжам и растениям под собственным
  DOI-префиксом ASRP. **Независимых рецензируемых публикаций по-прежнему НЕТ** (плановая журнальная статья по плазме,
  «апрель–май 2026», не вышла — `maps/studies/hyperbolic-blood-plasma.md`); по DAAT Crystal публикаций нет вовсе —
  людей ещё не набирали. Текстовый мост из ранних работ — гипотеза «мозг как антенна H-поля» в работе 4
  (`…forecasting…pdf:p12`). Доказательная база — репозитории исследований и OSF-регистрации (рамочные, не протоколы
  конкретных экспериментов), см. досье в `maps/studies/hyperbolic-*.md`, [[fbhfs-patent]], `maps/clusters/rnd.md`.
- **Аффилиация.** Во всех работах авторы указаны как «Advanced Scientific Research Projects & Association
  of Sleep Research Projects» — аббревиатура ASRP исторически идёт от исследований сна.

## Оговорки (обязательно упоминать при ссылке на результаты)

- Эмпирическая база мала и самоотчётна: выборки 18 (7 завершили), 8, 15 и 25 человек; ЭЭГ — только в
  работе 5. Работа 8 — N=77 без контрольной группы; работа 10 — 7 доноров / 3 цикла дрожжей / n=3 по растениям. Архитектурные работы (6, 7) новых экспериментов не содержат, но опираются на ранние как на
  установленный фундамент.
- В самих статьях есть арифметические несостыковки (работа 1: состав групп; работа 3: «−33%» при 62→48;
  работа 4: 86+34+16 ≠ 158). Цитируй цифры как «заявлено в статье».
- Работы 8–10 изданы под собственным Crossref-префиксом ASRP `10.66082` — это не независимая валидация. Журнал назван
  «peer-reviewed» (`sources/research-hub/journal/documents/README.md:55`), но сведений о рецензировании в репо нет, а записи
  статей вносились в БД напрямую, в обход авторской панели (claims-ledger C26). Слово «Clinical Validation» в названии
  работы 8 — название статьи, не установленный факт (C18).
- Venue работ 1 и 3 (OAText, Opast; Opast — также издатель работы 6) помечены в study-репо флагом `pay-to-publish-flagged`
  (`sources/research-hub/studies/banchenko-dream-research/metadata.yaml:29`, `:38`); та же оговорка — `maps/clusters/science.md` § Открытые вопросы.
- Venue работы 6: канон пишет «J. of Investment, Banking and Finance», study-репо GMS — «Journal of Investment Banking & Finance»
  (`sources/research-hub/studies/gms/metadata.yaml:31`); различие написания, DOI один.
- Работа 1: дата канона 2023-03, Crossref по study-репо даёт год 2022 (`sources/research-hub/studies/banchenko-dream-research/metadata.yaml:33`) — не сведено.
- Соавтор работы 1 «L. V. Saveliev» — не доказано, что это [[ivan-savelev]]; не объединять.
- В PDF работ 1 и 3 напечатаны имена участников с медицинскими данными — в память НЕ переносить
  (`memory-policy.md`), только агрегаты.
