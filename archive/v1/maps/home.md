---
title: "Home — Map of Maps"
title_ru: "Дом — карта карт"
type: moc
lang: en
status: verified
updated: 2026-11-19
---

# maps/home.md — MOC-of-MOCs (вторичный обзор; единая точка входа — `index.md`)

Вторичный обзорный слой навигации. Вопрос о знании → сначала [index.md](../index.md) (таблица «тип вопроса →
дом факта → источник»); отсюда — в обзоры, кластерные MOC, реестры и entity-страницы.

## Обзоры (читать первыми)
- [overview](overview.md) — чем занимается ASRP, как работает экосистема, 18 проектов сайта (факт / заявлено / дизайн).
- [publication-lineage](publication-lineage.md) — линия публикаций: что на чём стоит, эмпирическая база.
- [stories](stories/README.md) — слой смысла: по истории на каждое из 15 исследований (зачем, доказано / заявлено, откуда и куда, как говорить снаружи).
- [company-overview](company-overview.md) — картина компании на одной странице: доказано / заявлено, что работает, IP, как говорить снаружи, риски.
- [threads](threads/README.md) — сквозные нити между проектами (сон → прогноз, Kapusta/QRL, гиперболическое семейство, FBHFS, заявители vs «ТОО», стек Inspira-X/drift/DAAT, контур валидации, UAP, «соседство ≠ зависимость»).

## 6 кластеров экосистемы
Каждый MOC имеет один скелет: интро → Источники кластера (`sources/`) → Ключевые сущности → тематические секции →
Связанные реестры и обзоры → Открытые вопросы / TO VERIFY.
- 🎓 [[clusters/education]] — Arcanum12th, Telegram-бот, курсы, сертификация.
- 🔬 [[clusters/science]] — журнал asrp.science, публикации, исследования, патентный портфель.
- 📰 [[clusters/media]] — asrp.media, asrp.tech, пресса, соц-каналы.
- ⚙️ [[clusters/rnd]] — UAP, hyperbolic field, GFS, нейроинтерфейсы, биомед, AI.
- 🎨 [[clusters/consciousness]] — ASRP.art, ASRP.drift, GMS, ASRP.dance.
- 💱 [[clusters/commerce]] — ASRP.exchange, ASRP.fashion, Kapusta.money, Body Food System.

## Юрлица, команда, бенефициары
Эти entity-страницы не входят ни в один кластерный MOC (у них нет `cluster:`); факты — в
[identifiers](../materials/identifiers.md) § Юридические лица, контекст — [[clusters/commerce]] § Правовая структура (UBO).

**Юрлица (`legal-entity`, 3; рег. номера и статусы — только в identifiers):**
- [[asrp-llc-florida]] — ASRP LLC (Florida)
- [[asrp-too-pnir-kazakhstan]] — ASRP ТОО ПНИР (Kazakhstan)
- [[asrp-uk-entity]] — ASRP UK entity (dissolved 2019)

**Раскрытие бенефициаров (`legal-disclosure`, 1):**
- [[asrp-group-ubo]] — ASRP Group (UBO control) · Beneficial-ownership and joint strategic control rest with V. Ovseannicova, M. Kapustin, D. Banchenko regardless of formal jurisdictional registration

**Команда (`person·team`, 10):**
- [[aleksandr-gromyko]] — Aleksandr Gromyko
- [[alireza-sepehri]] — Alireza Sepehri · physics co-author · whitepaper
- [[andrii-kryliuk]] — Andrii Kryliuk
- [[denis-banchenko]] — Denis Y. Banchenko · Banchenko-Technology architect · UAP-adjacent oncology hypothesis
- [[irina-grivtsova]] — Irina V. Grivtsova · Scientific European Society Hanover member · stress diagnostics
- [[ivan-savelev]] — Ivan V. Savelev · Senior Researcher · DNA Resonance Research Foundation
- [[kyryl-zmiienko]] — Kyryl Zmiienko · Research analysis · plasma-data analyst · repositories · AI pipelines
- [[mykhailo-kapustin]] — Mykhailo M. Kapustin · AI Dream Match Search Model · platform engineering
- [[valeria-ovseannicova]] — Valeria A. Ovseannicova · plasma/agri/yeast protocol authorship + reproduction
- [[vlada-bilovodenko]] — Vlada Bilovodenko · risk + compliance · whitepaper co-author

**Прочие сущности вне кластерных MOC** (внешние лица, аккредитации, аутрич, события — полные списки по типам в
[index.md](../index.md) § Все сущности по типу): [[alexander-ovsyannikov]] · [[banchenko-technology-patent]] · [[calendar-admin-stanford]] · [[cultured-meat-outreach]] · [[czech-cellular-meat-partner]] · [[darpa-baa-access]] · [[garry-nolan]] · [[investor-outreach-log]] · [[lev-shishkin]] · [[natasha-cortical-labs-contact]] · [[nih-nci-contracting-specialist]] · [[olena-mutsalkhanova-yushchenko]] · [[tatyana-burilova]] · [[telegram-broadcast-2026-04-20]] · [[tesla-business-program]] · [[tesla-inc]].

## Реестры (materials/)
- [identifiers](../materials/identifiers.md) — внешние ID (юрлица, DOI, патенты, copyright) + caveat-флаги.
- [chronology](../materials/chronology.md) — летопись 2017→2026 (канон: asrp.tech/chronology).
- [glossary](../materials/glossary.md) — концепции и методы.
- [channels](../materials/channels.md) — ⭐ канонический реестр соц-каналов.
- [partnerships-registry](../materials/partnerships-registry.md) — 9 публичных партнёров.
- [claims-ledger](../materials/claims-ledger.md) — заявления ASRP (claim ≠ факт): patent-divergence, Cortical, MONEY_FLOW founder-disclosed.
- [open-questions](../materials/open-questions.md) — что не сходится внутри study-репо (по классам) и очередь решений владельца; не канон решений.
- [aliases](../materials/aliases.md) — как сущности называются в источниках (slug → написания EN/RU).
- [evidence-map](../materials/evidence-map.md) — где в источниках говорится о сущности (генерируется `scripts/link-harvest.py`).
- [relations-ledger](../materials/relations-ledger.md) — связи сущностей A→B из документов, с path:line (генерируется; `status: draft`).
- [presentations/gfs-founder-catalyst-2026](../materials/presentations/gfs-founder-catalyst-2026/README.md) — дек GFS (EN/RU PDF).

## Hub-Drafts (черновики relation-синтезов, НЕ канон)
- [hub-drafts/README](hub-drafts/README.md) — 4 черновика `ecosystem-relations` (UAP, agricultural, blood-plasma,
  saccharomyces). Только в памяти; целевые файлы в study-репо ещё не созданы — заливка в
  submodule-репозитории = отдельное решение владельца.

## Канон и правила
- [AGENTS.md](../AGENTS.md) — схема frontmatter + процессы Ingest/Query/Lint.
- [memory-policy](../memory-policy.md) — что входит / Conflict Rule / Trust Order.
- [_taxonomy](../_taxonomy.md) — 16 типов сущностей + namespaced-теги.
- [ADR-0001](../decisions/ADR-0001-second-memory-repository.md) — зачем вторая память.
- [ADR-0002](../decisions/ADR-0002-canonical-writable-layer.md) — канонический writable-слой и производный граф.
- [ADR-0003](../decisions/ADR-0003-research-method.md) — метод исследования: map→adversarial-verify + model-routing.
- [ADR-0004](../decisions/ADR-0004-ecosystem-access-model.md) — модель доступа экосистемы.

## Числа (сверено с `index.md`)
181 entity-страница (147 из seed + 34 ручные, в т.ч. [[uap-course-agent-team]] и draft-страницы из харвеста) · 16 типов · 6 кластерных MOC ·
9 реестров в `materials/` (+ 1 README презентации) · 4 ADR · 21 субмодуль в `sources/`.

> Онтология-seed: `ECOSYSTEM_GRAPH_SEED.md` (147 сущностей seed + 34 ручные entity-страницы = 181 страница) — исходник entity-страниц.
