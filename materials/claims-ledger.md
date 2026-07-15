---
title: "Claims Ledger"
title_ru: "Реестр заявлений (claims-ledger)"
type: moc
lang: en
status: draft
related: ["[[identifiers]]", "[[commerce]]", "[[memory-policy]]", "[[2026-07-14-handoff]]"]
updated: 2026-07-14
---

# materials/claims-ledger.md — реестр заявлений ASRP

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
| C1 | Патентные номера ASRP.art / drift на публичном сайте | публичный сайт (patents-страница) vs authenticated Kazpatent-кабинет | **divergent** | public | corroborated (обе стороны verified) | Сайт: `0592.1`, `413554`. Кабинет: `2026/000010`, `2026/0347.1`. → identifiers.md caveat (h). Сайт цитирует номера, которых у патентного офиса больше нет — **внешний liability**, не просто заметка. |
| C2 | «Cortical Labs» как партнёр/клиент ASRP | 5 ASRP-authored поверхностей (вкл. публичный сайт) + MONEY_FLOW:29 «Active talks … Q2 2026» | **unbacked** | public | unverifiable-offline | 0 third-party подтверждений; counterparty не реагировал. → commerce.md (downgrade `external-unverified` 2026-07-14). Дата claim «2025» vs commerce «Q2 2026» — тоже divergent. |
| C3 | Метрики/отзывы Arcanum 12 Academy (education-платформа) | education-backup DB (Arcanum 12 Academy) | **unbacked** | internal | seeded | Часть метрик/feedbacks — seeded (не органические пользователи). → investigations/2026-07-14-education-backup-harvest.md (⏳ дом в commerce не оформлен). Хранить нейтрально: «seeded», не «traction». |
| C4 | «≈$165k cumulative patrons confirmed» (22+ contributors) | `MONEY_FLOW.md:22` → **унаследовано в commerce.md:38** дословно | **unbacked** | internal | founder-disclosed | Слово «confirmed» — самоаттестация; нет bank-statement/third-party. **Канон унаследовал цифру без независимой верификации** (T14 2026-07-14). |
| C5 | «lead-tier $100k (Alexander Ovsyannikov)» | `MONEY_FLOW.md:22` → commerce.md:38 | **unbacked** | internal | founder-disclosed | Имя раскрыто, поступление не задокументировано. Тот же inherited-путь, что C4. |
| C6 | DAAT-кристаллы → bank top-management + Forbes-list wearers, стрим помечен «✅ realised» | `MONEY_FLOW.md:24` | **unbacked** | internal | founder-disclosed | Файл САМ помечает `(founder-disclosed; names not disclosed)` — но стрим при этом «✅ realised». Внутреннее противоречие; 0 third-party. |
| C7 | Affiliate-продажа нейроинтерфейса = «proof-of-mechanism» единственной realised-сделки | `MONEY_FLOW.md:68` | **unbacked** | internal | founder-disclosed | Нарратив «already operational», но **без суммы и без commission-statement** → не проходит строгий bar `realised`. |
| C8 | «temporal medicine»: «pilot tests striking — tissue synchronization даёт эффекты, недостижимые химией» | thought-leadership статья `sources/knowledge/arcanum12th-documents/…/time-as-medicine…/content.en.md:36` | **unbacked** | public | seeded | Медицинская efficacy-claim без trials/third-party. Сам док хеджирует (:74 «requires verification in controlled trials») → не подавать как результат. Связано с [[temporal-desynchronization]] (гипотеза). Ingest R2 2026-07-15. |

## MONEY_FLOW.md — диагноз (T14/T24, ingested 2026-07-14)

Исходная посылка «commerce.md не знает MONEY_FLOW» **оказалась неверной** (поймано GLM-5 + verified мной):
`commerce.md:35` прямо цитирует файл как источник, `:38` копирует `MONEY_FLOW:22` дословно. Т.е. диагноз не
«канон против файла», а **single-sourced founder-claims, размноженные в обе стороны** — канон унаследовал
цифры (≈$165k, $100k) без независимой верификации. Все 4 денежные цифры файла (`realised`-меток строгих: **0**)
внесены выше как C4–C7 (`unbacked`/`founder-disclosed`).

**MONEY_FLOW.md (upstream, read-only) устарел vs канон на 3 пунктах** — НЕ правим источник, фиксируем divergence:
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
