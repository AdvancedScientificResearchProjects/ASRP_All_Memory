---
title: "Claims Ledger"
title_ru: "Реестр заявлений (claims-ledger)"
type: moc
lang: en
source: "sources/ecosystem-map/graph/MONEY_FLOW.md"
related: ["[[identifiers]]", "[[commerce]]", "[[memory-policy]]", "[[2026-07-14-handoff]]"]
status: draft
updated: 2026-11-19
---

# materials/claims-ledger.md — реестр заявлений ASRP

- **Что здесь:** то, что ASRP сам заявляет о себе (сайт, деки, whitepaper, MONEY_FLOW), с оценкой согласованности и проверенности — claim ≠ факт.
- **Ключ:** номер заявления `C<n>` (C1…C14); ссылаться как «claims-ledger C13».
- **Первичный источник:** `sources/ecosystem-map/graph/MONEY_FLOW.md` (C4–C7 и блок «MONEY_FLOW устарел»; в тексте — `MONEY_FLOW.md:<строка>` / `MF:<строка>`) · `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md` (C1) · `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md` (C8). C9–C14 — код и живые поверхности вне `sources/` (provenance в строке).
- **Связанные реестры:** [identifiers.md](identifiers.md) (факты/ID) · [chronology.md](chronology.md) (даты) · [partnerships-registry.md](partnerships-registry.md) · [glossary.md](glossary.md) · [aliases.md](aliases.md) · [channels.md](channels.md); нарратив — [[commerce]], [[rnd]].

**Третий тип истины** (см. research-backlog §7 / §13). `materials/identifiers.md` хранит **факты**
(внешние ID, проверяемые против живого реестра). `maps/clusters/*` хранят **нарратив**. Этот файл хранит
**claim ASRP** — то, что холдинг САМ заявляет о себе на своих поверхностях (сайт, деки, платформа,
контракты, whitepaper). Claim — это ДАННЫЕ о том, что заявлено, **≠ истина**. Дом для расхождений, которые
иначе смешиваются с фактами по кластерам.

Инвариант: сюда попадает всё, что (а) ASRP утверждает публично/внутренне, и (б) либо не проверяемо против
третьей стороны, либо расходится между поверхностями. Проверяемый и согласованный факт → уходит в
`identifiers.md`, не сюда.

## Легенда

**agreement** — согласованность между поверхностями и/или с внешней реальностью:
- `consistent` — все поверхности говорят одно, но без third-party подтверждения (self-consistent claim).
- `divergent` — поверхности противоречат друг другу или канону.
- `unbacked` — держится на слове фаундера/ASRP, third-party опоры нет (та же категория, что понизила Cortical).

**verify_state** ∈ `{seeded, verified, corroborated, stale, dead, unverifiable-offline}` (см. §10.1 backlog).
**sensitivity** ∈ `{public, internal}` (см. [[memory-policy]] M3). `internal` = приватный репо, без PII контрагентов.

## Реестр

| # | Claim | Поверхности (где ASRP это заявляет) | agreement | sensitivity | verify_state | Provenance / примечание |
|---|---|---|---|---|---|---|
| C1 | Патентные номера ASRP.art [[axionetic-patent]] / drift [[drift-patent]] на публичном сайте | публичный сайт (patents-страница) vs authenticated Kazpatent-кабинет | **divergent** | public | corroborated (обе стороны verified) | Сайт: `0592.1`, `413554`. Кабинет: `2026/000010`, `2026/0347.1`. → identifiers.md caveat (h). Сайт цитирует номера, которых у патентного офиса больше нет — **внешний liability**, не просто заметка. |
| C2 | «Cortical Labs» [[cortical-labs]] как партнёр/клиент ASRP ([[cortical-labs-outreach]]) | 5 ASRP-authored поверхностей (вкл. публичный сайт) + MONEY_FLOW:29 «Active talks … Q2 2026» | **unbacked** | public | unverifiable-offline | 0 third-party подтверждений; counterparty не реагировал. → commerce.md (downgrade `external-unverified` 2026-07-14). Дата claim «2025» vs commerce «Q2 2026» — тоже divergent. |
| C3 | Метрики/отзывы Arcanum 12 Academy (education-платформа [[arcanum12th-education]]) | education-backup DB (Arcanum 12 Academy) | **unbacked** | internal | seeded | Часть метрик/feedbacks — seeded (не органические пользователи). → investigations/2026-07-14-education-backup-harvest.md (⏳ дом в commerce не оформлен). Хранить нейтрально: «seeded», не «traction». |
| C4 | «≈$165k cumulative patrons confirmed» (22+ contributors) [[patrons]] | `MONEY_FLOW.md:22` → **унаследовано в commerce.md:38** дословно | **unbacked** | internal | founder-disclosed | Слово «confirmed» — самоаттестация; нет bank-statement/third-party. **Канон унаследовал цифру без независимой верификации** (T14 2026-07-14). |
| C5 | «lead-tier $100k (Alexander Ovsyannikov [[alexander-ovsyannikov]])» | `MONEY_FLOW.md:22` → commerce.md:38 | **unbacked** | internal | founder-disclosed | Имя раскрыто, поступление не задокументировано. Тот же inherited-путь, что C4. |
| C6 | DAAT-кристаллы ([[daat-crystal]], стрим [[direct-sales-daat]]) → bank top-management + Forbes-list wearers, стрим помечен «✅ realised» | `MONEY_FLOW.md:24` | **unbacked** | internal | founder-disclosed | Файл САМ помечает `(founder-disclosed; names not disclosed)` — но стрим при этом «✅ realised». Внутреннее противоречие; 0 third-party. |
| C7 | Affiliate-продажа нейроинтерфейса = «proof-of-mechanism» единственной realised-сделки ([[affiliate-commission]]) | `MONEY_FLOW.md:68` | **unbacked** | internal | founder-disclosed | Нарратив «already operational», но **без суммы и без commission-statement** → не проходит строгий bar `realised`. |
| C8 | «temporal medicine»: «pilot tests striking — tissue synchronization даёт эффекты, недостижимые химией» | thought-leadership статья `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md` (:36) | **unbacked** | public | seeded | Медицинская efficacy-claim без trials/third-party. Сам док хеджирует (:74 «requires verification in controlled trials») → не подавать как результат. Связано с [[temporal-desynchronization]] (гипотеза). Ingest R2 2026-07-15. |
| C9 | GFS [[gfs]] — «работающий продукт» с публичным API | публичный сайт `globalforecastingsystem.store` (планы Free/Pro/Enterprise, `/api/public/plans` → 200) + org-профиль + gfs-website | **divergent** | public | verified (live-probe 2026-08-11) | **Живой API не отдаёт ни одного analyze/forecast/predict-маршрута.** Работающий процесс сам публикует 24 пути / 33 операции на `/api/docs-json`; исторический путь `/gfs-api` → **410 Gone** (выключен 2026-08-06 как security-fix: неаутентифицированный прокси, ~77 маршрутов, `POLYMARKET_PRIVATE_KEY` в env). Модуль `forecast-requests` описан спекой и **не построен**. Итог: биллинг-плоскость без продуктовой. → GFS study, `ecosystem-reconciliation/analysis/call-graph.md` |
| C10 | «GFS анализирует данные биосенсоров (ЭЭГ, КГР, ВНС)» | `gfs-website:pages/index.vue:187-189`; entity [[gfs]]; whitepaper | **unbacked** | public | verified-absent (code, 2026-08-11) | `/analyze` принимает только free-text `dream_text` + дату + язык. Repo-wide grep по `biosensor/eeg/gsr/galvanic/astrolog/natal`: **0 кодовых хитов**. Совпадает с уже зафиксированным self-flag `rnd.md:66-71`. ⚠️ Три возможные причины отсутствия, **не смешивать**: не построено / запрет биоданных в git ([[memory-policy]]) / **явный научный отказ** — соседняя фича Climate-Solar в собственных доках называет астрологию и биоритмы «pseudoscience» и помечена «🔴 Architecture Only (0%)». |
| C11 | Kapusta = рейтинг-субстрат, точность прогноза ↔ кредит (механизм под GFS-патентом) | `commerce.md`, `rnd.md`, entity [[kapusta-money]], whitepaper, `asrp.tech/projects/kapusta.money` | **unbacked** | public | verified-absent (code, 2026-08-11) | В коде Kapusta = одна колонка Postgres `INTEGER users.balance` (миграция **2021-06-23**), `+N` за публикацию сна, `−N` за ИИ-интерпретацию/картинку; лидерборд «Лига сновидцев» сортирует по balance, т.е. **по частоте постинга, а не по точности**. В `gfs-api`/`gfs-model` — **0** упоминаний kapusta/reward/reputation для людей. Колонка **старше** whitepaper → брендинг, вероятно, надет на уже существующие очки. TO VERIFY: коммит, вводящий `*_KAPUSTA_*`. |
| C12 | GFS [[gfs]] — победитель хакатона Theta EuroCon 2025 ([[theta-hackathon-berlin]]) | org-профиль README («Hackathon Wins», бейдж со ссылкой на Devpost **как доказательство**) | **divergent** | public | verified (Devpost, 2026-08-11) | На самой Devpost-странице **награды нет**, а её тег «Built For» = **«Build Resilient Apps with Polkadot Cloud»**, подача **2025-10-19** (Theta EuroCon был 7–11 сентября). GFS study победы **никогда не заявлял** и отдельно фиксирует, что на AstanaHub отбор НЕ прошли. **Собственное процитированное доказательство противоречит утверждению.** |
| C13 | Патент GFS «держит ASRP ТОО ПНИР» ([[asrp-too-pnir-kazakhstan]]) | `identifiers.md`, entity [[gfs-patent]], GFS study (~10 мест) | **divergent** | internal | verified (patent repo README, 2026-08-11) | В самой заявке **заявители — три физлица** (Овсянникова В.А., Банченко Д.Ю., Капустин М.М.); ТОО фигурирует только как адрес для переписки; документа об уступке прав не найдено. Также: первая заявка **KZ 329742 (2024/1018.1) ОТОЗВАНА 2025-04-01** (пропущен срок ответа на формальную экспертизу), переподана как **KZ 412106 (2025/1096.1)** 2025-11-08 — истории отзыва в каноне не было. |
| C14 | «Кода кошелька/токенов/биржевого расчёта в организации нет» ([[gms]], [[quantum-resistant-ledger]], [[kapusta-money]]) | вывод самой реконсиляции (не заявление ASRP) — заносится, чтобы не закрепился как факт | **divergent** | internal | verified (code, 2026-08-11) | Узкое чтение верно: дизайна GMS/Mental-Object/QRL/Kapusta-токена не реализует ничто (сплошной обход манифестов 220 репо по 15 chain-библиотекам + `.sol`/`.vy` → 0 хитов). **Широкое чтение неверно:** `gfs-model/app/services/betting/` (40+ файлов, 54 из последних 100 коммитов) подписывает ордера **реальным приватным ключом** (`py_clob_client`, EOA/Gnosis-Safe, `chain_id=137`) и рассчитывается против **Polymarket**; есть таблица `dream_bets`. Нулевое пересечение с брендингом Kapusta/GMS — это фича GFS. |

Исходная посылка «commerce.md не знает MONEY_FLOW» **оказалась неверной** (поймано GLM-5 + verified мной):
`commerce.md:35` прямо цитирует файл как источник, `:38` копирует `MONEY_FLOW:22` дословно. Т.е. диагноз не
«канон против файла», а **single-sourced founder-claims, размноженные в обе стороны** — канон унаследовал
цифры (≈$165k, $100k) без независимой верификации. Все 4 денежные цифры файла (`realised`-меток строгих: **0**)
внесены выше как C4–C7 (`unbacked`/`founder-disclosed`).

**MONEY_FLOW.md (`sources/ecosystem-map/graph/MONEY_FLOW.md`, upstream, read-only) устарел vs канон на 3 пунктах** — НЕ правим источник, фиксируем divergence:
- `MF:14` «8 patents» — канон исправил на «7 KZ + 1 PCT» (double-count fix 2026-07-13).
- `MF:15` «UK undergoing reinstatement» — канон: UK **DISSOLVED 2019** (reinstatement опровергнут 2026-07-14).
- `MF:59` «Global **Forecasting** System» — офиц. US-Copyright title = «Fore**sight**» (identifiers.md).
Само-признание файла: `MF:82` «Numbers without explicit anchors are deliberately omitted» → это marketing
one-pager, не финотчёт. Полный разбор: `investigations/2026-07-14-moneyflow-geography.md`.

## Инвариант циркуляции
Новый claim обнаружен в research → строка сюда с `verify_state` и provenance (file:line). Если позже claim
получает third-party подтверждение → мигрирует в `identifiers.md`/`commerce.md` как факт, здесь помечается
`→ promoted`. Если опровергнут → `dead` + примечание. Ledger отслеживает **жизненный цикл заявления**, не
только его текущий статус.
