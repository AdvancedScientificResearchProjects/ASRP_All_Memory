---
title: "Publication Lineage — what each ASRP paper adds and which product it feeds"
title_ru: "Линия публикаций — что добавляет каждая работа ASRP и какой продукт она питает"
type: moc
lang: ru
source: "sources/research-hub/README.md"
related: ["[[pub-lucid-dreaming-induction]]", "[[pub-banchenko-market]]", "[[pub-dream-synchronisation]]", "[[pub-forecasting-banchenko-technology]]", "[[pub-grivtsova-stress]]", "[[pub-gms-gfs-whitepaper]]", "[[pub-bci-neural-review]]", "[[pub-inspira-x-validation]]", "[[gfs]]", "[[gms]]", "[[kapusta-money]]", "[[asrp-exchange]]", "[[arcanum12th-bot]]"]
status: verified
updated: 2026-11-19
---

# Линия публикаций ASRP: что на чём стоит

Отвечает на вопросы «на каких публикациях основан X», «как работы связаны между собой», «какая у этого
эмпирическая база». Построено чтением PDF в `sources/research-hub/reports/<slug>/` (харвест 2026-11-19;
ссылка вида `…pdf:p4` = страница PDF). Номера/DOI — канон в `materials/identifiers.md` § DOI публикаций.
Общая картина экосистемы — [overview](./overview.md).

## Цепочка (хронологически; каждая работа цитирует все предыдущие)

| # | Дата | Работа (entity) | DOI · журнал | Что добавляет | Что питает | Эмпирическая база (как заявлено) |
|---|---|---|---|---|---|---|
| 0 | 2018-08 | US Copyright TXu002114560 «Global Foresight System» | — (регистрация, не публикация) | фиксирует идею GFS за 6 лет до статьи | [[gfs]] | — |
| 1 | 2023-03 | [[pub-lucid-dreaming-induction]] | `10.15761/JBN.1000134` · Brain and Nerves (OAText) | **Banchenko Algorithm** — метод индукции осознанных сновидений (12 гипотез, дневник) | школа/курсы [[arcanum12th-education]]; база всех следующих работ | 18 добровольцев, 7 завершили; без ЭЭГ (`banchenko-lucid-dreaming-induction.pdf:p4-5`) |
| 2 | 2023-08 | [[pub-banchenko-market]] | `10.55186/2413046X_2023_8_8_414` · Moscow Economic Journal | **экономика**: NFT-токены авторов финансируют исследования сновидений («Banchenko-Market») | [[asrp-exchange]], [[kapusta-money]] | модельная статья; PDF в хабе отсутствует (`file: null`) |
| 3 | 2024-01 | [[pub-dream-synchronisation]] | `10.33140/IIMJ.02.01.06` · Intl Internal Medicine J (Opast) | **групповой слой + ИИ**: Mnemonic Dream Synchronization, тег-мемы, «ячейка Блохина», Kapustin Markers Algorithm / AI Dream Matching Model | [[arcanum12th-bot]] (дневник снов), matching-движок [[gfs]] | 8 участников, 366 снов, май–июль 2023 (`banchenko-dream-synchronization.pdf:p7`) |
| 4 | 2024-07 | [[pub-forecasting-banchenko-technology]] | `10.33425/2690-8077.1119` · Japan Journal of Research | **прогноз**: сопоставление дневников снов с новостями/биржей, «Beacons of Time», гипотеза H-поля, награды Kapusta; **впервые называет GFS** | [[gfs]], [[gfs-patent]], [[kapusta-money]] | 15 сновидцев с 2017, 158 снов; сама статья даёт R²=0.111 и незначимые коэффициенты (`forecasting-banchenko-technology.pdf:p8-9`) |
| 5 | 2024-09 | [[pub-grivtsova-stress]] | `10.58372/2835-6276.1206` · AJMCRR | **физиология**: ЭЭГ→аудио альфа-нейротренинг; «Banchenko-Technology Set»; человек как биосенсор GFS | [[gfs]], линия ЭЭГ-диагностики ([[biophotonic-patent]]) | 25 пациентов центра «Стратегия», ЭЭГ до/после (`grivtsova-stress-diagnostics.pdf:p6-10`) |
| 6 | 2025-01 | [[pub-gms-gfs-whitepaper]] | `10.33140/JIBF.03.01.03` · J. of Investment, Banking and Finance (Opast) | **архитектура**: GMS как база ментальных структур, GFS — подпроект GMS, Mental Object, токенизация состояний, Kapusta на QRL, ASRP.exchange | [[gms]], [[gfs]], [[asrp-exchange]], [[kapusta-money]], [[quantum-resistant-ledger]] | нового эксперимента нет; «частично реализовано» — формулировка самой статьи (`gms-gfs-architectural-whitepaper.pdf:p12-13`) |
| 7 | 2025-10 | [[pub-bci-neural-review]] | без DOI (технический отчёт, RU) | **ландшафт железа**: каталог ЭЭГ-устройств и рынок BCI | [[asrp-drift]] (по реестру хаба; в тексте PDF drift не упомянут) | обзор, эксперимента ASRP нет |
| 8 | 2026 | [[pub-inspira-x-validation]] | `10.66082/asrp-2026-001` · ASRP Science (собственный импринт) | клиническая валидация Inspira-X | [[inspira-x]], [[inspira-x-patent]] | текст локально недоступен (study-репо приватное) |
| 9 | 2026 | «Reincarnation as an Object of Interdisciplinary Research» (entity нет) | `10.66082/asrp-2026-002` · ASRP Science | — | — | текст локально недоступен |

## Ключевые связи (для ответа «как это связано»)

- **Методы → данные → прогноз → архитектура.** Работа 1 даёт метод вызова осознанных снов; работа 3 —
  синхронизацию группы и ИИ-модель сопоставления снов (Kapustin); работа 4 превращает дневники снов в
  прогнозы и вводит GFS; работа 6 описывает систему целиком (GMS ⊃ GFS, биржа состояний, Kapusta/QRL).
  Работа 2 и её «продолжение» (6) — экономический слой. Работа 5 добавляет ЭЭГ-физиологию.
- **Цитирование строго кумулятивное:** 3 цитирует 1; 4 цитирует 1, 2, 3; 5 цитирует 1–4; 6 цитирует 1–5 и
  называет себя продолжением работы 2 (`gms-gfs-architectural-whitepaper.pdf:p1,p4,p9`).
- **Люди.** D. Banchenko — corresponding author всех журнальных работ. M. Kapustin — соавтор с 2024-01
  (ИИ-модель). Ядро 2023–2024: Burilova, Shishkin, Mutsalkhanova-Yushchenko; в 2025 состав сменяется на
  Ovseannicova, Bilovodenko, Savelev, Sepehri, Grivtsova.
- **Патенты ↔ публикации.** Хаб связывает патентные заявки с исследованиями (study-репо), но НЕ с
  публикациями напрямую. Прямая линия есть только у GFS: работа 4 → заявка KZ 2025/1096.1 ([[gfs-patent]]).
- **Гиперболическое поле.** У исследований H-поля (плазма, агро, дрожжи, DAAT) журнальных публикаций НЕТ;
  единственный текстовый мост — гипотеза «мозг как антенна H-поля» в работе 4 (`…forecasting…pdf:p12`).
  Их доказательная база — репозитории исследований и OSF-пререгистрация, см. [[fbhfs-patent]],
  `maps/clusters/rnd.md`.
- **Аффилиация.** Во всех работах авторы указаны как «Advanced Scientific Research Projects & Association
  of Sleep Research Projects» — аббревиатура ASRP исторически идёт от исследований сна.

## Оговорки (обязательно упоминать при ссылке на результаты)

- Эмпирическая база мала и самоотчётна: выборки 18 (7 завершили), 8, 15 и 25 человек; ЭЭГ — только в
  работе 5. Архитектурные работы (6, 7) новых экспериментов не содержат, но опираются на ранние как на
  установленный фундамент.
- В самих статьях есть арифметические несостыковки (работа 1: состав групп; работа 3: «−33%» при 62→48;
  работа 4: 86+34+16 ≠ 158). Цитируй цифры как «заявлено в статье».
- Работы 8–9 изданы под собственным Crossref-префиксом ASRP `10.66082` — это не независимая валидация.
- Соавтор работы 1 «L. V. Saveliev» — не доказано, что это [[ivan-savelev]]; не объединять.
- В PDF работ 1 и 3 напечатаны имена участников с медицинскими данными — в память НЕ переносить
  (`memory-policy.md`), только агрегаты.
