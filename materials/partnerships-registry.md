---
title: "Partnerships Registry"
title_ru: "Реестр партнёрств"
type: moc
lang: en
source: "sources/website-content/tech/pages/collaborations/content.en.md"
status: verified
updated: 2026-11-19
---

# materials/partnerships-registry.md — реестр публичных партнёрств

- **Что здесь:** 9 публичных партнёров со страницы asrp.tech/collaborations + расхождение по непубличному Wirebee.
- **Ключ:** название партнёра (порядковый # строки; внешнего реестрового ID у партнёров нет — где есть домен, он указан).
- **Первичный источник:** `sources/website-content/tech/pages/collaborations/content.en.md` (страница collaborations) · `sources/partnerships-hub/README.md` (репо-доки партнёров; исходный инвентарь — `docs/06-inventory.md` §4a).
- **Связанные реестры:** [identifiers.md](identifiers.md) (ID/DOI) · [chronology.md](chronology.md) (даты аккредитаций) · [claims-ledger.md](claims-ledger.md) (заявления ≠ факты) · [glossary.md](glossary.md) · [aliases.md](aliases.md) · [channels.md](channels.md).

Все **9 публичных партнёров** с `asrp.tech/collaborations` (было 7; +Waverox +NeuroSputnik добавлены
2026-07-14 — на сайте значились, в реестре отсутствовали). Партнёрский слой памяти покрывает все,
даже если репо-доки есть не у всех. Репо-доки, у кого есть (Woolf/OSNOVA/Wirebee), подключены
субмодулями внутри `sources/partnerships-hub/` (хаб, по образцу research-hub/courses-hub).

| # | Партнёр | Тип | Репо-доки? | Примечание |
|---|---|---|---|---|
| 1 | **Neiry** (neiry.ru) | EEG / нейроинтерфейс | нет | возможная связь с SDK `capsule` — проверить (сам SDK — код, вне памяти) |
| 2 | **Medical Center «Strategy» / Grivtsova** [[irina-grivtsova]] | биомед / стресс-диагностика | нет | сшивается с публикацией #4 [[pub-grivtsova-stress]] (`10.58372/2835-6276.1206`); Grivtsova = член команды + соавтор + партнёр |
| 3 | **Rebis** (rebis.site) | нейроинтерфейс / consciousness-research | нет | неинвазивные интеллект. нейроинтерфейсы; проекты ASRP.art [[asrp-art]] + GMS [[gms]] (collaborations page) |
| 4 | **Woolf University** | образование / аккредитация | ✅ репо `woolf` | ⚠️ репо `woolf` = свалка вендоренных внешних проектов (код) — в память НЕ входит; партнёрство фиксируется здесь |
| 5 | **OSNOVA GmbH** | контрактное сотрудничество | ✅ `osnova-contract-docs` | contracts/ · governance/ · records/ · reference/ · templates/ · OSNOVA_ARCHIVE/ |
| 6 | **Tesla for Business** [[tesla-inc]] | корпоративная аккредитация | нет | Tesla Business Program [[tesla-business-program]] (аккредитация 2025-08-22, `type: accreditation`) |
| 7 | **DARPA** [[darpa]] | оборонный R&D | нет | BAA proposal-portal access [[darpa-baa-access]] (2025-09-16; НЕ merit-award, `type: accreditation`) |
| 8 | **Waverox** | нейроинтерфейс / когнитивная аналитика | нет | со-упомянут с Neiry на collaborations page (нейрофизиолог. исследования); ingest 2026-07-14 |
| 9 | **NeuroSputnik** | лаборатория нейротехнологий | нет | кластер Rebis/NeuroSputnik/Strategy: нейроархитектура, adaptive interfaces, collective intelligence; ingest 2026-07-14 |

## ⚠️ Расхождение: Wirebee
**Wirebee** (телефония / voice-AI) имеет репо-доки в org — `wirebee-memory` (прецедент паттерна:
ADR + investigations + materials + work-log) и `wirebee-contract-docs`, — но на **публичной странице
`asrp.tech/collaborations` НЕ значится**. Расхождение зафиксировано. Партнёрство реальное (документы
есть), но не публичное. Статус: `status/caveat`. Код `wirebee-core`/`wirebee-phone-platform` — вне памяти.
