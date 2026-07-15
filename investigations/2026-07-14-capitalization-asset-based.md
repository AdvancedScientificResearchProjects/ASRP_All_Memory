---
title: "Capitalization — asset-based synthesis (canon-only)"
title_ru: "Капитализация ASRP — asset-based синтез (только по канону)"
type: moc
lang: ru
status: draft
related: ["[[claims-ledger]]", "[[identifiers]]", "[[2026-07-14-moneyflow-geography]]", "[[2026-07-14-contracts-commerce-groundtruth]]", "[[2026-07-14-owner-decisions]]"]
updated: 2026-07-14
---

# Investigation 2026-07-14 — капитализация ASRP: asset-based синтез

**Метод (owner-approved scope):** asset-based оценка, **без** догрузки приватных субмодулей
(`sources/legal/corporate`, `sources/legal/contracts/asrp`) — только уже закэшированный/верифицированный
canon (`materials/`, `maps/clusters/commerce.md`, `investigations/2026-07-14-*`). Это НЕ рыночная
капитализация (нет акций/раунда/внешней оценки) — это **опись активов + честная разметка confidence**
по каждой цифре, которая всплывает в разговоре про «капитализацию».

Это первый явный valuation-синтез в каноне. Компонент опирается на уже сделанный claim-audit
([[claims-ledger]] C1–C7, [[2026-07-14-moneyflow-geography]]) — здесь ничего заново не верифицируется,
только собирается в одну рамку для решений владельца.

## 1. IP-портфель (единственный «твёрдый» актив на балансе)

Держатель — [[asrp-too-pnir-kazakhstan]] (BIN ***REMOVED***, Baikonur): **7 KZ-заявок + 1 PCT**
(canon-fix 2026-07-13, ранее двойной счёт «8»).

| Актив | Стадия (live-verify 2026-07-14) | Держатель по документам |
|---|---|---|
| KZ 2025/1095.1 — FBHFS (fractal hyperbolic biomedical) | Экспертиза по существу ✅ | ASRP ТОО / **но репо-доки на личном GitHub `denisbanchenko`** |
| KZ 2025/1096.1 — GFS | Экспертиза по существу ✅ | — |
| KZ 2025/1097.1 — Biophotonic | Экспертиза по существу ✅ | — |
| KZ 2025/0592.1 + PCT 412362 — Axionetic (ASRP.art) | Регистрация (кабинет-номер разошёлся, canon-fix h) | — |
| KZ 413554 — ASRP.drift | Формальная экспертиза (кабинет-номер разошёлся) | — |
| KZ 2025/0914.1 (№399693) — Inspira-X | ⚠️ НЕ в кабинете (иной ЭЦП-аккаунт?) | — |
| KZ-заявка Body Food | ⚠️ НЕ в кабинете | — |
| US Copyright ×4 (GFS/Foresight, Body Food, tarot, «Bearer of Souls») | granted | 3 из 4 на **Banchenko лично**, 1 на ASRP LLC |

**Governance-дисконт (структурный, не гипотетический):** 3 из 4 копирайтов и все 7 Kazpatent-репо-доков
числятся вне организации (личные аккаунты). Это единая точка отказа — юридически портфель ASRP ТОО, но
операционно/документально «одолжен» у основателя. Любая institutional-оценка (due diligence инвестора)
упрётся в это первым делом. См. `identifiers.md` caveat (b) и `2026-07-14-owner-decisions` #1.

**Стадийный вывод:** 6 из 7 KZ-заявок — **pending/pre-grant** (экспертиза по существу или формальная), не
выданные патенты. Экономически это call-option на будущую защиту, не готовый к монетизации актив. Только
US Copyright ×4 — granted и юридически завершены (но copyright ≠ patent-strength защита).

## 2. Реальный revenue-pipeline (самый надёжный числовой якорь в каноне)

Единственные цифры в каноне с **контрактным** (не founder-disclosed) провенансом — HFAS-сделки
([[2026-07-14-contracts-commerce-groundtruth]], commerce.md HFAS-раздел). Продукт HFAS продуктизирует
патент [[fbhfs-patent]] (KZ 2025/1095.1) вертикально (агро → косметология). Контрактует
[[asrp-llc-florida]], модель — базовый сбор + Δ-перформанс.

4 контрагента (MD ×3 + UA ×1 pilot), **все помечены источником как «Проект»/DRAFT — НЕ закрытая
выручка**:

| Сценарий | €/год | Опора |
|---|---|---|
| Пол | ≈120–140 тыс | 3 агро-сделки, минимальные тарифы |
| База | ≈430 тыс | средние тарифы, полная реализация |
| Оптимист | ≈1.5–2.5 млн | верхняя вилка Δ-бонусов |
| Потолок | до ≈7 млн | самим источником помечен «не гарантия» |

Это **projected**, не **realised** — но, в отличие от MONEY_FLOW-цифр ниже, имеет структуру реального
контракта (IDNO контрагентов, тарифная сетка, юрисдикция, арбитражная оговорка). Confidence: **medium**
(реальные подписанные условия, ноль подтверждённых платежей).

## 3. Заявленный (unverified) cash-in — founder-disclosed, НЕ включать в оценку без дисконта

Из `MONEY_FLOW.md` (upstream marketing one-pager, само-признание «numbers … deliberately omitted»),
унаследовано в commerce.md, аудировано в [[claims-ledger]]:

- **≈$165k cumulative patrons** (22+ contributors, 7 tiers) — C4, `founder-disclosed`, нет
  bank-statement/third-party.
- **$100k lead ticket** (Alexander Ovsyannikov) — C5, тот же статус.
- DAAT crystals → bank top-management + Forbes-list wearers, помечено «✅ realised» самим источником,
  но тем же файлом — «founder-disclosed» — внутреннее противоречие (C6).
- Affiliate/neurointerface-продажа — «proof-of-mechanism», без суммы/commission-statement (C7).

**Строгих `realised` цифр (third-party/чек/контракт) во всём MONEY_FLOW-слое: 0.** Это не значит «денег
нет» — значит, что для капитализации эти цифры **непригодны как есть**; правильная трактовка —
«заявленный founder track record», отдельная строка от IP/контрактов.

## 4. Нематериальные активы (option value, не revenue)

- DARPA BAA proposal-portal access (2025-09-16) — доступ, не merit-award.
- Tesla Business Program accreditation (2025-08-22).
- Crossref DOI-префикс `10.66082` — ASRP как собственный издатель (self-publisher status).
- ROR `03v7hjb52` — организационный профиль в научном реестре.
- Партнёрская сеть — 7 публичных (`asrp.tech/collaborations`) + 1 непубличный (Wirebee) —
  [[partnerships-registry]]. Woolf (аккредитация) и OSNOVA (контрактное сотрудничество) — единственные
  с репо-документами.
- Аутрич-пайплайн без подтверждённой монетизации: Cortical Labs (**downgraded to
  external-unverified** 2026-07-14 — 0 third-party подтверждений, вопреки 5 ASRP-авторским поверхностям),
  NSWC/NAVSEA, MJFF, NCI SBIR (submission → cancelled), Stanford/Nolan (admin handoff). Ценность —
  опциональная, не считается активом до конверсии в контракт.

## 5. Юридическая структура (держатели активов)

| Юрлицо | Роль | Статус |
|---|---|---|
| ASRP LLC (Sunbiz L17000209665, Florida) | операционная, держит US Copyright, USD-контракты, HFAS-контрактор | active |
| ASRP ТОО ПНИР (BIN ***REMOVED***, Kazakhstan) | держатель всего патентного портфеля | active |
| ASRP UK entity (Companies House 11022831) | — | **DISSOLVED 2019-03-26**, reinstatement НЕ подтверждён (caveat a закрыт 2026-07-14) |
| Молдова (Кишинёв) | адрес участников (Ovseannicova copyright-claimant + whitepaper) | **НЕ юрлицо** — реестрового ID не найдено, owner-decision leaning «адрес, не юрисдикция» |

3 факто-UBO независимо от юрисдикции: V. Ovsyannicova · M. Kapustin · D. Banchenko (commerce.md).

## 6. Сводка confidence по компонентам

| Компонент | Confidence | Почему |
|---|---|---|
| IP-портфель (наличие заявок/статус экспертизы) | **high** | LIVE-verified через аутентифицированный Kazpatent-кабинет 2026-07-14 |
| IP-портфель (денежная стоимость) | **none** | Патенты pending, нет лицензионных сделок/роялти-истории для сравнения |
| HFAS revenue-pipeline (структура контрактов) | **medium** | Реальные IDNO/тарифы, но 0 подтверждённых платежей |
| HFAS revenue-pipeline (итоговая €-цифра) | **low** | Diapазон пол→потолок ×50, сам источник — draft |
| Patrons/investors cash-in (≈$165k, $100k lead) | **low** | Founder-disclosed, 0 third-party, внутренние противоречия (C6) |
| Governance (personal-account IP risk) | **high** (риска) | Структурный факт, не предположение |
| Юрлица (юрисдикции, статус) | **high** | Sunbiz/BIN/Companies House — live-verified 2026-07-14 |

## Вывод

Единой цифры «капитализация ASRP = X» канон **честно не поддерживает** — и это не пробел ресерча, а
следствие того, что почти все денежные заявления в исходных материалах (MONEY_FLOW) — founder-disclosed
marketing-цифры без third-party опоры. То, что можно защитить перед скептичным читателем:
(1) IP-портфель из 7 pending KZ-заявок + 1 PCT + 4 granted US Copyright, с структурным governance-риском
(3/4 copyright и все патентные репо-доки — вне организации); (2) один реальный revenue-pipeline (HFAS,
€120k–7M/год diapазон, контрактно оформлен, 0 оплат подтверждено); (3) заявленный, но неверифицированный
founder track record (≈$165k patrons + $100k lead), который стоит показывать инвестору отдельной строкой
с пометкой «self-reported», а не смешивать с (1)/(2).

**Что подняло бы confidence, если понадобится реальная оценка:** (а) перенос IP-документации на
организационные аккаунты (закрывает governance-дисконт); (б) первый подтверждённый платёж по HFAS
(banking record или инвойс) переводит pipeline из projected в realised; (в) независимая верификация
хотя бы части patrons-цифры (даже частичный bank-statement) резко поднимает её confidence с `low` до
`medium`.

## Открытые owner-decisions, релевантные капитализации
- Patent-account governance (перенос IP-репо на org) — [[2026-07-14-owner-decisions]] #1.
- Молдова: адрес vs юрисдикция — не влияет на капитализацию напрямую, но влияет на periметр
  консолидации (сколько юрлиц входит в holding view).
