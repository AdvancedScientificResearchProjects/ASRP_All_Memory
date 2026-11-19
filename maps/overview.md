---
title: "Overview — what ASRP does and how the ecosystem works"
title_ru: "Обзор — чем занимается ASRP и как устроена экосистема"
type: moc
lang: ru
source: "sources/ecosystem-map/README.md"
related: ["[[gfs]]", "[[gms]]", "[[daat-crystal]]", "[[inspira-x]]", "[[asrp-drift]]", "[[asrp-art]]", "[[arcanum12th-education]]", "[[arcanum12th-bot]]", "[[kapusta-money]]", "[[asrp-exchange]]", "[[fbhfs-patent]]", "[[asrp-llc-florida]]", "[[asrp-too-pnir-kazakhstan]]", "[[asrp-group-ubo]]"]
status: verified
updated: 2026-11-19
---

# Обзор: чем занимается ASRP и как работает экосистема

Стартовая страница для разговора об ASRP «в целом» и о любом проекте. Каждое утверждение помечено:
**[факт]** — проверено по реестру/первичному документу; **[заявлено]** — так говорит сама ASRP (сайт, карта
экосистемы, whitepaper), независимого подтверждения нет; **[дизайн]** — описанная архитектура, в коде/жизни
не реализована или не подтверждена. Детали и номера — по ссылкам; статус заявлений — `materials/claims-ledger.md`.

## 1. Чем занимается ASRP (коротко)

**ASRP — Advanced Scientific Research Projects** — исследовательский холдинг вокруг «технологий сознания»:
изучение сновидений и изменённых состояний, нейроинтерфейсы и биосенсоры, прогнозирование по данным снов,
«гиперболические поля» в биомедицине и агро, плюс образование, медиа и собственный научный журнал.
Основатель и CEO — [[denis-banchenko]]; сооснователи — [[valeria-ovseannicova]] (CBE) и [[mykhailo-kapustin]] (CTO).

- **Юридически [факт]:** [[asrp-llc-florida]] (Florida, 2017, действующее операционное/контрактное юрлицо);
  [[asrp-too-pnir-kazakhstan]] (Казахстан, 2024; с ним связан патентный портфель); британская компания
  [[asrp-uk-entity]] **ликвидирована в 2019** (не действует). Бенефициары — трое основателей ([[asrp-group-ubo]]).
- **Шесть направлений (кластеров):**
  1. ⚙️ **R&D / deep tech** — прогнозирование [[gfs]] и синхронизация когнитивных процессов [[gms]]; платформа
     гиперболического поля ([[fbhfs-patent]]: плазма крови, дрожжи, агро); устройства [[inspira-x]] и
     [[daat-crystal]]; исследование [[uap-reverse-engineering]]. → `maps/clusters/rnd.md`
  2. 🔬 **Наука** — журнал [[asrp-science]], 10 публикаций (линия: [publication-lineage](./publication-lineage.md)),
     патентные заявки. → `maps/clusters/science.md`
  3. 🎓 **Образование** — школа/платформа [[arcanum12th-education]], Telegram-бот [[arcanum12th-bot]], курсы
     (15 репозиториев). → `maps/clusters/education.md`
  4. 📰 **Медиа** — [[asrp-media]], портфолио-сайт [[asrp-tech]], соцканалы, пресса. → `maps/clusters/media.md`
  5. 🎨 **Технологии сознания** — [[asrp-art]], [[asrp-drift]], [[asrp-dance]]. → `maps/clusters/consciousness.md`
  6. 💱 **Коммерция** — [[asrp-exchange]], [[asrp-fashion]], [[kapusta-money]], [[body-food-system]], [[asrp-shop]].
     → `maps/clusters/commerce.md`
- **Что реально есть сегодня [факт]:** два действующих юрлица; патентные **заявки** (7 в Kazpatent, по одной есть
  PCT; выданных патентов нет) и 4 регистрации US Copyright; 10 публикаций (2 — под собственным DOI-префиксом);
  сайты, курсы, медиа-архив, репозитории исследований; аккредитация Tesla Business Program и доступ к порталу
  DARPA BAA (это не контракт и не грант).
- **Что остаётся заявлением [заявлено]:** доходы (≈$165k от патронов, продажи DAAT, одна affiliate-сделка —
  со слов основателя, C4–C7); партнёрство с Cortical Labs (C2); «работающий продукт» GFS с биосенсорами (C9–C10).

## 2. Как работает экосистема (поток «данные → анализ → продукты → деньги»)

1. **Источники данных.** [[arcanum12th-education]] (курсы) и [[arcanum12th-bot]] (дневник снов) — вход для
   аудитории и, по замыслу, поток «сырых» данных: сны + биосенсоры (ЭЭГ, КГР, дыхание через [[inspira-x]]).
   **[дизайн]** — в коде GFS принимается только текст сна (claims-ledger C10).
2. **Анализ.** [[gms]] — мета-кластер (база «ментальных структур»); [[gfs]] — его подпроект: сопоставляет сны с
   событиями и выдаёт прогнозы (B2G/B2B). [[kapusta-money]] задуман как рейтинг-субстрат (точность прогноза ↔
   кредит). **[дизайн]** — в коде Kapusta это целочисленный баланс за активность (C11); публичный API GFS не
   отдаёт прогнозных маршрутов (C9).
3. **Объективизация и рынок.** «Mental Object» — состояние сознания, классифицированное ИИ и токенизированное на
   [[quantum-resistant-ledger]]; обращение — на [[asrp-exchange]] ([[stock-asrp]]); [[asrp-art]] сертифицирует
   произведения по нейрофизиологической реакции (SPR). **[дизайн]** — реализации токенов/биржи нет (C14).
4. **Гиперболическая платформа → продукты.** Заявка [[fbhfs-patent]] — общая научная база для исследований
   ([[hyperbolic-blood-plasma]], [[hyperbolic-agricultural]], [[hyperbolic-saccharomyces]], [[hyperbolic-daat-crystal]])
   и продуктов: [[daat-crystal]] (кристалл + Inspira-X + нейроинтерфейс + ИИ-слой [[asrp-drift]]),
   [[asrp-fashion]], агро-линия HFAS (черновые сделки — pipeline, не выручка). Результаты исследований —
   предварительные, журнальных публикаций по H-полю нет.
5. **Доверие и внимание.** Публикации и [[asrp-science]] дают научную легитимацию; [[asrp-media]] и соцканалы
   переводят её в охват; школа и бот конвертируют внимание в учеников и данные; каждый материал несёт баннер
   своего продукта или партнёрскую ссылку.
6. **Деньги.** Потоки: [[patrons]], [[direct-sales-daat]], [[affiliate-commission]] (помечены как действующие —
   **[заявлено]**, founder-disclosed); [[investors-non-equity]] (открыто), [[crowdfunding-inspira-x]] (планируется),
   [[government-contracts]] и [[research-grants]] (цели/pipeline). → `maps/clusters/commerce.md`
7. **Право и IP.** Контракты и USD-расчёты — через [[asrp-llc-florida]]; патентные заявки связаны с
   [[asrp-too-pnir-kazakhstan]] (в заявке GFS заявители — три физлица, C13); 3 из 4 US Copyright оформлены лично на
   основателя. → `materials/identifiers.md`

## 3. Проекты с сайта asrp.tech/projects (18) — карта для разговора

Источник списка и формулировок: `sources/website-content/tech/pages/projects/content.en.md`; статусы —
`…/pages/researches/content.en.md` (это ярлыки сайта, **[заявлено]**). По каждому проекту открой entity-страницу:
там связи графа, блок «Что говорят источники» (с путями) и «Упоминания в источниках».

| # | Проект (сайт) | Сущность | Что это | Статус (сайт) | IP / опора | Важная оговорка |
|---|---|---|---|---|---|---|
| 1 | Global Foresight (Forecasting) System | [[gfs]] | прогнозы по снам и биосенсорам (B2G/B2B) | Active | заявка KZ 2025/1096.1 ([[gfs-patent]]); US Copyright TXu002114560; работы 4 и 6 в lineage | C9/C10: API без прогнозов, биосенсоров в коде нет |
| 2 | Global Mental System | [[gms]] | синхронизация когнитивных процессов, мета-кластер | Development | whitepaper `10.33140/JIBF.03.01.03`; [[gms-patent]] без номера | архитектура, не реализация (C14) |
| 3 | ASRP.drift (PlayOne) | [[asrp-drift]] | нейроинтеграция для синхронизации команд | Development | заявка: сайт KZ 413554 = кабинет 2026/0347.1, формальная экспертиза ([[drift-patent]]) | ИИ-слой стека DAAT; партнёры — цели Phase-4 |
| 4 | ASRP.art | [[asrp-art]] | нейрофизиологическая оценка искусства (SPR) | Active | заявка: сайт KZ 2025/0592.1 (+PCT 412362) = кабинет 2026/000010, «Регистрация» ([[axionetic-patent]]) | Saatchi/аукционные дома — цели, не партнёры |
| 5 | ASRP.media | [[asrp-media]] | официальное СМИ: интервью, новости | — | медиа-лицензия KZ20VPY00087939 | — |
| 6 | ASRP.exchange | [[asrp-exchange]] | биржа состояний сознания / Mental Objects | — | работы 2 и 6 в lineage | [дизайн], домен не работает |
| 7 | ASRP.fashion | [[asrp-fashion]] | «живые» биосовместимые ткани | — | [[fbhfs-patent]] | — |
| 8 | ASRP.dance | [[asrp-dance]] | нейронаука движения | — | — | — |
| 9 | Arcanum12th | [[arcanum12th-education]] | образовательная платформа + бот | — | 15 course-репо | метрики платформы частично seeded (C3) |
| 10 | Kapusta.money | [[kapusta-money]] | рейтинг-субстрат / «валюта» экосистемы | — | работы 4 и 6 в lineage | C11: в коде — целочисленный баланс |
| 11 | ASRP.science | [[asrp-science]] | рецензируемый журнал | — | Crossref-префикс `10.66082` | самиздат ≠ независимая валидация |
| 12 | Body Food System | [[body-food-system]] | персональное питание по генетике | — | US Copyright TXu002116250 (лично на основателя, 2018) | KZ-заявка без номера |
| 13 | Inspira-X | [[inspira-x]] | двухканальный пневмограф + ЭКГ | — | заявка KZ 2025/0914.1 ([[inspira-x-patent]]); `10.66082/asrp-2026-001` | заявка вне кабинета Kazpatent, стадия не верифицируема |
| 14 | Hyperbolic Field DAAT Crystal Study | [[hyperbolic-daat-crystal]] → продукт [[daat-crystal]] | когнитивные/физиологические тесты с кристаллами DAAT | Active | [[fbhfs-patent]] KZ 2025/1095.1 | результаты «pending»; продажи — C6 |
| 15 | Hyperbolic Field Blood Plasma Study | [[hyperbolic-blood-plasma]] | плазма крови под H-полем | Active | [[fbhfs-patent]] | Cortical Labs — не подтверждено (C2) |
| 16 | Hyperbolic Field Saccharomyces Cerevisiae Study | [[hyperbolic-saccharomyces]] | дрожжи: кинетика ферментации | Active | [[fbhfs-patent]] | CH17 ≈ +83% — предварительно |
| 17 | Hyperbolic Field Agriculture Study | [[hyperbolic-agricultural]] | полевые агро-испытания; коммерция — HFAS | Active | [[fbhfs-patent]] | сделки — черновой pipeline |
| 18 | UAP Reverse Engineering Study | [[uap-reverse-engineering]] | теоретическая реконструкция UAP-технологий | Active | — | аутрич (DoE/LANL, NSWC) — заявлен ASRP |

Продукты/платформы — №1–13; исследования — №14–18. DAAT Crystal на сайте в списке проектов отдельной строкой
не стоит: он представлен исследованием №14.

## 4. Куда идти дальше

- Связи публикаций и что на чём стоит → [publication-lineage](./publication-lineage.md).
- Все связи «A → B» с источниками → `materials/relations-ledger.md`; где сущность упоминается → `materials/evidence-map.md`.
- Номера, DOI, статусы → `materials/identifiers.md`; «правда ли, что…» → `materials/claims-ledger.md`.
