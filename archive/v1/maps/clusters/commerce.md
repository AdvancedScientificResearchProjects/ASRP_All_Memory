---
title: "Cluster — Commerce & Lifestyle"
title_ru: "Кластер — Коммерция и лайфстайл"
type: moc
lang: en
cluster: commerce
status: verified
updated: 2026-11-19
---

# 💱 Commerce & Lifestyle

Монетизационный слой: рынок состояний сознания, живой текстиль, рейтинг-валюта, персонализированное
питание, розница. Расчётный слой — Kapusta.money / QRL (**[дизайн]**: в коде не реализовано, «Kapusta на QRL» не подтверждено — claims-ledger C11, C14, C25).

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/commerce-hub` — проектные документы commerce-кластера (Body Food System). Здесь: `documents/body-food-system/`.
- `sources/legal/contracts/asrp` — 🔒 договоры и сделки (HFAS): deals/, templates/, schemes/ — **PII — не цитировать** (PII контрагентов НЕ выписывать). Здесь: HFAS-сделки; в память — только non-PII (см. § HFAS).
- `sources/legal/corporate` — корпоративные записи: 3 юрлица, 4 US Copyright, лицензии, ROR, снимки реестров. Здесь: юрлица: `entities/<slug>/metadata.yaml`.
- `sources/ecosystem-map` — граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed. Здесь: `graph/MONEY_FLOW.md` (income streams).
- `sources/partnerships-hub` — партнёрские репо-доки (OSNOVA, Wirebee — вложенные субмодули).
- `sources/website-content/tech` — извлечённый контент asrp.tech: team, patents, collaborations, chronology, projects. Здесь: страницы `pages/` investors / patrons / projects.

## Ключевые сущности
- [[asrp-exchange]] (ASRP Market) — **[дизайн]** маркетплейс состояний сознания; по замыслу публикует прогнозы GFS;
  БД Mental Objects — subdomain [[stock-asrp]]; расчёты в [[kapusta-money]]. Кода биржи/токенов нет, домены мертвы (C14;
  [досье gms](../studies/gms.md)).
- [[kapusta-money]] — **[дизайн]** рейтинг-субстрат (НЕ просто валюта), механизм описан в заявке GFS; по замыслу мотивирует
  биосенсоры (arcanum12th-bot) и точных контрибьюторов. **[факт]:** в коде — целочисленный баланс за активность (C11); «на QRL» не
  подтверждено ни одним источником (C25; [досье GFS](../studies/global-forecasting-system.md)).
- [[asrp-fashion]] — живой биосовместимый текстиль (растения/бактерии/грибы); научная база — [[fbhfs-patent]] (**[заявлено]**: в тексте
  заявки и патент-репо про одежду ничего нет — [досье](../patents/fbhfs.md)).
- [[body-food-system]] — персонализированное питание на основе генетики; US Copyright TXu002116250 (2018-09-08, лично на основателя);
  KZ-заявка — **[заявлено]**, документами не подтверждена (по решению владельца — в другом месте/аккаунте, материалы pending; C27;
  [досье](../patents/body-food.md)).
  Проектные документы (Vision Document, v1.6, v1.8, 2018) — `sources/commerce-hub/documents/body-food-system/`.
  Из документ-анализа (`investigations/2026-07-16-bfs-document-analysis.md`, дословные цитаты file:line):
  **5 модулей** — автоматизация заведений / ДНК-анализ от НИИ-лабораторий / рекомендации блюд по генотипу /
  рейтинг заведений и поваров / рейтинг производителей-поставщиков — плюс отдельная концепция
  **«BFS-генетический паспорт»** (реестр ДНК-анализов с триггерами обновления). Конкуренты по модулям
  (BFS-заявление: «прямых комплексных конкурентов нет») — рестораны-автоматизация: **QuickResto, PosterPOS,
  iiko**; нутригенетика: **mcstatus.ru, treegene.kz**; consumer-калькулятор: **XBODYBUILD**. Планы
  международной экспансии — на уровне формулировки, без финансовых цифр. ⚠️ Тех-стек суб-модуля
  «BFS-Restaurant» (Java/Spring/MySQL) — 2018 draft-спецификация, НЕ подтверждён как актуальный. Бюджет/
  цена/SLA из документов — **шаблонные примеры, не канонизированы** (нет реальных цифр ни в одном файле).
- [[asrp-shop]] — B2C-витрина: DAAT Crystal + ASRP.fashion (домен не работает; исследование DAAT продукт не валидирует — C16).
- [[inspira-x-crowdfunding]] — Kickstarter-класс кампания для Inspira-X.
- [[youtube-asrpfashion]] — youtube · active

## Правовая структура (UBO)
ASRP — multi-jurisdiction group. Формальная регистрация на Banchenko в KZ — **legal-technical only**;
фактический UBO-triad: **V. Ovsyannicova · M. Kapustin · D. Banchenko** (независимо от юрисдикции).
- [[asrp-llc-florida]] (L17000209665, active 2017-10-10, reinstated 2025-06-10) — операционная/
  коммерческая: Tesla Business Program, DARPA BAA, USD-контракты.
- [[asrp-too-pnir-kazakhstan]] (BIN ***REMOVED***, Baikonur, 2024-01-27) — ⚠️ «патентодержатель: 7 KZ-заявок + 1 PCT» — **[заявлено]**
  (canon-fix 2026-07-13 убрал двойной счёт «8»; счёт «7 + 1» — по решению владельца). **[факт] 2026-11-19:** во всех заявках заявители —
  физлица-сооснователи, ТОО — адрес переписки и плательщик пошлин, уступки/лицензии нет; документировано 6 национальных заявок +
  2 отозванных предшественника + 1 PCT, считающаяся изъятой с 2026-05-12 (claims-ledger C13, C15; `materials/identifiers.md` § Kazpatent).
  Следствие для сделок: право ТОО распоряжаться заявками документами не подтверждено (вопрос юристу/владельцу); открыт
  процессуальный риск (требование о патентном поверенном 2026-05-18).
- [[asrp-uk-entity]] (11022831) — ⚠️ **DISSOLVED 2019-03-26**, reinstatement **опровергнут** (Companies House direct-verify 2026-07-14; identifiers.md caveat a) — не действующее юрлицо.
- ⚠️ **4-я гео-точка присутствия: Кишинёв/Молдова** (V. Ovsyannicova; claimant US Copyright VAu001586295) —
  **адрес/локация участника, НЕ юрисдикция** (молд. реестрового entity не найдено) → identifiers caveat (g).

## Income streams (harvest 2026-07-13 из `sources/ecosystem-map/graph/MONEY_FLOW.md`)
| # | Stream | Status | Mechanism |
|---|---|---|---|
| 1 | 💝 [[patrons]] | ✅ active | 7 tiers · lead $100k (Alexander Ovsyannikov) · cumulative **≈$165k** confirmed |
| 2 | 📰 [[affiliate-commission]] | 🟡 founder-disclosed | ASRP.media CPM/CPC + Amazon affiliate; «neurointerface sale realised» via banner — БЕЗ суммы/чека → claims-ledger C7 |
| 3 | 💎 [[direct-sales-daat]] | 🟡 founder-disclosed | DAAT crystals → bank top-management + Forbes-list wearers (0 third-party → claims-ledger C6; names withheld) |
| 4 | 💼 [[investors-non-equity]] | ✅ open | Co-operation models without share transfer — `asrp.tech/ru/investors` |
| 5 | 🚀 [[crowdfunding-inspira-x]] | 🟡 planned | Kickstarter-class on Inspira-X; donate live at `asrp.tech/ru/donate/asrp` |
| 6 | 🏛️ [[government-contracts]] | 🎯 target | DoD primes (Boeing-class), VA (Gulf War Syndrome), DARPA BAA **portal-access (НЕ merit-award)**, NCI SBIR FY26 ready |
| 7 | 📜 [[research-grants]] | 🔄 pipeline | UA/MD post-conflict soil-restoration; MJFF (neurodegenerative), cultured-meat foundations |
| 8 | 💼 B2B licensing | 🔄 outreach-intent | **Cortical Labs (blood plasma)** ⚠️ `external-unverified` — self-asserted (outreach), 0 third-party corroboration (verify 2026-07-14); long-tail neurointerface/fashion/agri vendors |

> ⚠️ **Evidence-caveat (T14/T24, 2026-07-14).** Эта таблица унаследована из `MONEY_FLOW.md` (upstream marketing
> one-pager, само-признание `MF:82` «numbers … deliberately omitted»). Денежные цифры стримов 1–3 —
> **founder-disclosed, НЕ подтверждены third-party** и вынесены в [[claims-ledger]] (C4 ≈$165k «confirmed»,
> C5 $100k lead, C6 DAAT «realised», C7 affiliate «proof-of-mechanism» без суммы/чека). Метки «✅ realised»
> здесь = самоаттестация источника, не верифицированная выручка. Реальная (но тоже DRAFT) выручка — ниже в
> секции HFAS-сделок. Строгих `realised` с внешней привязкой в MONEY_FLOW: **0**.

## Per-project revenue route
- 🛸 [[uap-reverse-engineering]] — DoD primes + DARPA + DoE + VA · target ~$2M/yr entry R&D · 🎯 target
- 🩸 [[hyperbolic-blood-plasma]] — biocomputing (Cortical Labs ⚠️ `external-unverified`, outreach-intent) + medcentres + pharma license · 🔄 pipeline · научная база: 7 доноров, «suggestive but inconclusive» (C19)
- 🌱 [[hyperbolic-agricultural]] — UA/MD post-conflict soil-restoration grants + agri-holdings royalty · 🔄 pipeline · научная база: RCT не исполнен, «no quantitative results», study-репо HFAS не упоминает (C21)
- 🌐 [[gfs]] — governments + private desks + B2C bettors via B2G direct + B2B API + ASRP.exchange UI · 🟡 active-dev · ⚠️ продуктовая плоскость API выключена 2026-08-06 (C9)
- 🎨 [[asrp-art]] — artists → galleries → collectors → auction houses (Phase-4 targets withheld pre-contact) · 🟡 active-dev (ярлык графа; по study-репо — спецификация, не реализовано, C17)
- 🧠 [[asrp-drift]] — clinical research + sports science + defense augmentation · 🟡 active-dev (ярлык графа; по study-репо кода/демо/данных нет, C23)
- 📰 [[asrp-media]] — advertisers + Amazon affiliates; neurointerface sale realised · ✅ realised
- 🎓 [[arcanum12th-education]] — B2C learners $9–499 courses + $5–50/mo subs + $29–99 certs; 30–70% rev-share · 🟡 active-dev

## HFAS — реальные B2B-сделки (⚠️ `sensitivity: internal`; harvest контрактов 2026-07-14)
_Провенанс: `investigations/2026-07-14-contracts-commerce-groundtruth` (GLM-5, verify мной). Non-PII:
корп-IDNO, тарифы, структура; имена подписантов/банк/контакты — НЕ фиксируются (memory-policy §sensitive-verified)._

**Продукт:** **HFAS** (Hyperbolic Field Agricultural Systems) — неинвазивная, неионизирующая полевая
обработка биоматериала; продуктизация заявки [[fbhfs-patent]] (KZ 2025/1095.1 — заявка на экспертизе по существу, не выданный патент; заявители — физлица, см. § Правовая структура; study-репо агро-исследования HFAS не упоминает — C21). Переприменяется по
вертикалям (агро → косметология).
**Модель:** гарантированный базовый сервисный сбор (€/кг·т·сессия) **+** переменное вознаграждение за
подтверждённый результат Δ (порог Δ≥5%, t-тест p<0.05; при Δ<5% возврат 50%). Контрактует [[asrp-llc-florida]]
(право Флорида, арбитраж ICDR/AAA). IP всегда у ASRP — клиент лицензии НЕ получает.

**4 сделки (⚠️ все = «Проект»/DRAFT, НЕ закрытая выручка):**
| Контрагент (юрлицо) | Вертикаль | Тариф | Юрисдикция |
|---|---|---|---|
| PAPA'S GROUP SRL (IDNO 1018600037808) | микрозелень, +25–35% биомассы | 3.00–4.20 €/кг | MD |
| Organic Protect SRL (IDNO 1016600041685; ≈AST-MEDICAL) ⚓ якорь | агро-входы/дистрибуция | 220–350 €/т | MD |
| ECO WALNUTS S.R.L. | ореховый сад (цикл 25–50 лет) | база €/партия + 20% Δ-урожая | MD |
| ФОП (имя=PII, не фиксируется) | трихология/hair (пилот), +30–39% | ~50–150 €/сессия | UA |

**Pipeline (⚠️ projected/draft, НЕ realised):** Пол ≈120–140 тыс → База ≈430 тыс → Оптимист ≈1,5–2,5 млн
→ Потолок до ≈7 млн €/год (3 агро-сделки; сам прогноз самопомечен «не гарантия»). Материализует
income-route [[hyperbolic-agricultural]]. **Это B2B-клиенты, НЕ партнёрства** (не в partnerships-registry);
hair-сделка расширяет HFAS в новую вертикаль (косметология) на том же патенте.

## Целевые рыночные кластеры (type: cluster)
- [[cultured-meat-cluster]] · [[big-pharma-functional-foods-cluster]] · [[bioreactor-algae-cluster]] ·
  [[seeds-agri-inputs-cluster]] · [[sports-nutrition-cluster]].

> ⚠️ Мёртвые домены: asrp.exchange (NXDOMAIN), asrp.market (NXDOMAIN), asrp.shop (TLS error) —
> контент существует только как project-страницы asrp.tech.
> **Re-checked 2026-08-11** (`dig`, два независимых резолвера; GFS study Трек 4): всё ещё мертвы, плюс
> **NXDOMAIN также** `stock.asrp.tech`, `asrp.dance`, `asrp.fashion` (последние два перечислены как
> «свойства ASRP» в футере-карте самой страницы `/projects/gms`). `kapusta.money` и `asrp.art` —
> **парковочные страницы регистратора** (TLS на apex падает; `http://` → Namecheap URL-forward → `www`
> → шаблон «has been recently registered»), т.е. зарегистрированы, но ни на что не указывают.
> Живы и отвечают 200: `asrp.tech`, `asrp.science`, `asrp.media`, `arcanum12th.education`,
> `globalforecastingsystem.store`.

## Сущности из харвеста источников (2026-11, draft)

Добавлены из кандидатов харвеста публикаций и study-репозиториев; не из граф-seed, владельцем не утверждены.

- [[osnova-gmbh]] — Публичный партнёр на asrp.tech/collaborations (контрактное сотрудничество)
- [[kz-media-license]] — медиа-лицензия РК KZ20VPY00087939 (2024-02-21); номер — `materials/identifiers.md:30`
- [[asrp-trademark-kz-94456]] — товарный знак логотипа ASRP, KZ № 94456; номер — `materials/identifiers.md:31`

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [claims-ledger](../../materials/claims-ledger.md) — C4–C7 (деньги: founder-disclosed ≠ факт), C2 (Cortical Labs), C15 (держатель патентов), C16/C19–C21 (научная база продуктов), C25 (Kapusta/QRL), C27 (Body Food).
- Досье (2026-11-19): заявки — [fbhfs](../patents/fbhfs.md) · [body-food](../patents/body-food.md) · [gfs](../patents/gfs.md); исследования — [hyperbolic-agricultural](../studies/hyperbolic-agricultural.md) · [hyperbolic-daat-crystal](../studies/hyperbolic-daat-crystal.md) · [gms](../studies/gms.md) · [global-forecasting-system](../studies/global-forecasting-system.md).
- [identifiers](../../materials/identifiers.md) — § Юридические лица (рег. номера, статусы; caveat a, g), US Copyright.
- [partnerships-registry](../../materials/partnerships-registry.md) — публичные партнёры (B2B-клиенты HFAS туда НЕ входят).
- [channels](../../materials/channels.md) — соц-каналы · [chronology](../../materials/chronology.md) — даты.
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
> ⚠️ Cortical Labs (income stream #8, blood-plasma route) — **`external-unverified`, downgrade 2026-07-14.**
> Присутствует в 5 ASRP-авторских слоях (entities + ecosystem-map + research-hub + **публичный сайт**
> chronology «переговоры 2025») — но **0 third-party/counterparty corroboration** (web) и **0 следов в
> subject-корпусе blood-plasma (554 файла)**. Механизм (cold-outreach) правдоподобен, факт engagement НЕ
> подтверждён. Формулировка «Q2 2026 active talks» переоценивала — понижено до outreach-intent. ⚠️ date drift:
> сайт «2025» vs граф «Q2 2026». (prov: `investigations/2026-07-14-cortical-labs-verification`)

- Income streams 1–3: цифры founder-disclosed, не подтверждены third-party (см. Evidence-caveat в § Income streams) → [[claims-ledger]] C4–C7.
- 4 HFAS-сделки — все «Проект»/DRAFT, НЕ закрытая выручка (см. § HFAS).
- 4-я гео-точка (Кишинёв/Молдова) — адрес участника, НЕ юрисдикция (см. § Правовая структура) → identifiers caveat (g).
