---
title: "Kapusta.money"
title_ru: "Kapusta.money — субстрат рейтинговой системы"
type: project
lang: en
source: "ECOSYSTEM_GRAPH_SEED.md"
cluster: commerce
related: ["[[gfs]]", "[[arcanum12th-bot]]", "[[arcanum12th-education]]", "[[asrp-exchange]]", "[[pub-banchenko-market]]", "[[quantum-resistant-ledger]]"]
status: verified
updated: 2026-11-19
---

# Kapusta.money

**Что:** [дизайн] Rating-system substrate (NOT just a currency) · механизм описан в заявке GFS. ⚠️ [факт] в коде Kapusta – целочисленный баланс `users.balance` за активность (+1 за опубликованный сон), а не рейтинг точности (claims-ledger C11); «работает на QRL»: ни одно study-репо этого не утверждает, но whitepaper p.13 пишет «Our cryptocurrency, based on the Quantum Resistant Ledger (QRL)» — нарратив whitepaper, не код (C25; `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13`). Статус: не развёрнуто / концептуально — по реконсиляции GFS эмиссия и биржа не реализованы (`sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:50-53`). Источник: `maps/studies/global-forecasting-system.md`, `maps/studies/gms.md`; `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198`.

**Тип:** `project` (см. `_taxonomy.md`)

**Канон и источник:** MOC кластера в `maps/clusters/` (контекст, статус) · заявления о продукте сверяй с `materials/claims-ledger.md` · первичка: `sources/research-hub/studies/` (исследования), `sources/website-content/tech/pages/` (сайт)

## Связи

**Исходящие:**
- --[motivates biological sensors]--> [[arcanum12th-bot]]
- --[promotes accurate contributors]--> [[arcanum12th-education]]

**Входящие:**
- [[gfs]] --[rating substrate · accuracy ↑/↓ ↔ Kapusta credit]-->
- [[asrp-exchange]] --[settles transactions in]-->
- [[pub-banchenko-market]] --[blockchain-funding architecture]-->
- [[quantum-resistant-ledger]] --[substrate for]-->

<!-- harvest:start -->
## Что говорят источники

📄 **Досье по первоисточнику:** [Досье исследования — GLOBAL FORECASTING SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ СИСТЕМЫ ПРОГНОЗИРОВАНИЯ](../studies/global-forecasting-system.md) — читай его первым: дизайн, выборка, результаты и оговорки с путями.

Связи, заявленные в документах (показано 16 из 22; все — `materials/relations-ledger.md`). «Документ говорит» ≠ подтверждённый факт.

- [[gfs-patent]] → *claims user rewards in* → [[kapusta-money]] — `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:5`
- KZ 329742 (2024/1018.1) → *claimed user rewards in* → [[kapusta-money]] — `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/docs/claims/2024-11-27_Claims_KZ329742_v1_Original_RU.docx:13`
- [[kapusta-money]] → *is described as rating substrate under* → [[gfs-patent]] — `sources/research-hub/studies/global-forecasting-system/README.md:142`
- [[pub-gms-gfs-whitepaper]] → *introduces* → [[kapusta-money]] — `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jibf-whitepaper.md:32`
- [[kapusta-money]] → *is implemented only as* → integer users.balance gamification points — `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53`
- [[asrp-exchange]] → *settles in* → [[kapusta-money]] — `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:56`
- [[kapusta-money]] → *is not stated to run on* → [[quantum-resistant-ledger]] — `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198`
- [[kapusta-money]] → *intended native settlement/attestation substrate for* → [[asrp-art]] — `sources/research-hub/studies/axionetic-art/docs/integrations/KAPUSTA_INTEGRATION.md:31`
- [[kapusta-money]] → *has no live integration with* → [[asrp-art]] — `sources/research-hub/studies/axionetic-art/docs/integrations/KAPUSTA_INTEGRATION.md:7`
- [[kapusta-money]] → *payment token in legacy flow* → [[asrp-art]] — `sources/research-hub/studies/axionetic-art/TECHNICAL_SPECIFICATION.md:94`
- [[asrp-art]] → *uses KAPUSTA as optional anchoring (not live)* → [[kapusta-money]] — `sources/research-hub/studies/axionetic-art/README.md:59`
- [[kapusta-money]] → *is the reward cryptocurrency of* → Dream Diary / dream-forecasting system — `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p5`
- [[kapusta-money]] → *is based on* → [[quantum-resistant-ledger]] — `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13`
- [[kapusta-money]] → *is named in honour of* → [[mykhailo-kapustin]] — `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13`
- [[kapusta-money]] → *will be emitted against consciousness states of participants of* → [[gms]] — `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13`
- [[kapusta-money]] → *rating-system substrate of* → [[gms]] — `sources/ecosystem-map/README.md:168`
<!-- harvest:end -->

<!-- evidence:start -->
## Упоминания в источниках

Топ документов по числу упоминаний (всего документов: 7; полная карта — `materials/evidence-map.md`). Упоминание ≠ подтверждённый факт.

- `sources/ecosystem-map/README.md` (карта экосистемы, whitepaper) ×54
- `sources/ecosystem-map/graph/MONEY_FLOW.md` (карта экосистемы, whitepaper) ×12
- `sources/ecosystem-map/whitepaper/README.md` (карта экосистемы, whitepaper) ×8
- `sources/website-content/tech/pages/projects/` (сайт asrp.tech) ×8
- `sources/website-content/media/pages/footer-nav/` (сайт asrp.media) ×1
- `sources/website-content/media/pages/landing/` (сайт asrp.media) ×1
<!-- evidence:end -->

---
_Сгенерировано `scripts/gen-entities.py` из `ECOSYSTEM_GRAPH_SEED.md`. Не редактировать вручную секцию «Связи» — перегенерировать._
