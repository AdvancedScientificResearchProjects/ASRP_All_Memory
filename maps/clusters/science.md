---
title: "Cluster — Science"
title_ru: "Кластер — Наука"
type: moc
lang: en
cluster: science
status: verified
updated: 2026-11-19
---

# 🔬 Science

Рецензируемый журнал asrp.science (ASRP — собственный Crossref-издатель, префикс 10.66082),
research-хаб (3 потока: study-репо ↔ ResearchGate ↔ журнал), патентный портфель.

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/research-hub` — реестр публикаций (DOI), 14 study-репо (`studies/`), PDF-отчёты (`reports/`), журнал.
- `sources/legal/patents-hub` — патентный портфель: снимок кабинета Kazpatent, Atlant (вложенный субмодуль). Здесь: ground-truth статусов заявок: `patents/kazpatent/cabinet-status-2026-07-14.md`.
- `sources/legal/corporate` — корпоративные записи: 3 юрлица, 4 US Copyright, лицензии, ROR, снимки реестров. Здесь: US Copyright (`copyrights/<номер>/metadata.yaml`), ROR.
- `sources/website-content/science` — ⬜ стаб: сайт asrp.science (контент не извлечён).
- `sources/legal/grants` — ⬜ стаб: только README-спецификация грантов.

## Ключевые сущности
Подробные перечни — в тематических секциях ниже (публикации · исследования · патенты · theory-anchors · институции).
- [[asrp-science]] — Peer-review scientific journal
- Каналы кластера (канон — [[channels]]):
  - [[linkedin-group-asrp-science]] — linkedin · per-project group
  - [[tiktok-asrp-science]] — tiktok · 20 followers · 353 likes

## Публикации (ключ — DOI; см. `materials/identifiers.md`)
- [[pub-inspira-x-validation]] (DOI 10.66082/asrp-2026-001) · [[pub-bci-neural-review]] ·
  [[pub-gms-gfs-whitepaper]] (10.33140/JIBF.03.01.03) · [[pub-grivtsova-stress]] (10.58372/2835-6276.1206) ·
  [[pub-forecasting-banchenko-technology]] (10.33425/2690-8077.1119) · [[pub-dream-synchronisation]] ·
  [[pub-banchenko-market]] (10.55186/2413046X_2023_8_8_414) · [[pub-lucid-dreaming-induction]] (10.15761/JBN.1000134) ·
  pub-reincarnation (10.66082/asrp-2026-002; future entity — нет отдельной страницы в графе-seed).

## Исследования (research-хаб, поток 1)
- [[hyperbolic-blood-plasma]] · [[hyperbolic-saccharomyces]] · [[hyperbolic-agricultural]] ·
  [[hyperbolic-daat-crystal]] · hyperbolic-emitter-programs (private, future entity) · [[uap-reverse-engineering]] ·
  qtdsa · axionetic-art (future entities — study-репо картографированы, но без отдельной страницы в графе-seed).
  Планируются (нет репо): [[hyperbolic-plants]], [[hyperbolic-fish-caviar]].

## Патенты (портфель у ASRP ТОО ПНИР; документация — репо `denisbanchenko` ⚠️)
- [[fbhfs-patent]] (KZ 2025/1095.1) · [[inspira-x-patent]] (KZ 2025/0914.1) · [[gfs-patent]] (KZ 2025/1096.1) ·
  [[biophotonic-patent]] (KZ 2025/1097.1) · [[axionetic-patent]] (KZ 2025/0592.1 + PCT 412362) ·
  [[drift-patent]] (KZ 413554) · [[body-food-patent]].

## Theory-anchors (научный каркас)
- [[three-dimensional-time]] (World Scientific 10.1142/S2424942425500045) · [[temporal-desynchronization]] ·
  [[channel-19-21-taxonomy]] · [[hyperbolic-dispersion-cancer]] · [[quantum-resistant-ledger]].

## Институции / OSF / реестры
- [[osf]] · [[kazpatent]] · crossref (future entity) · [[researchgate-lab]].
- [[uspto-copyright-office]] — U.S. patent and copyright registry

## Сущности из харвеста источников (2026-11, draft)

Добавлены из кандидатов харвеста публикаций и study-репозиториев; не из граф-seed, владельцем не утверждены.

- [[banchenko-algorithm]] — Именной метод индукции осознанных сновидений (12 гипотез, дневник снов, проверки реальности)
- [[mnemonic-dream-synchronization]] — Метод групповой синхронизации сновидений: совместный просмотр сериала + обсуждение в Telegram, поиск общих «тег-мемов» в дневниках снов
- [[kapustin-markers-algorithm]] — ИИ-модель М
- [[blokhin-dreaming-cell]] — Сетевая модель снов И
- [[ilya-blokhin]] — Соавтор публикации о синхронизации сновидений (2024)
- [[banchenko-dream-research]] — Study-репозиторий линии сновидений: три трека — индукция осознанных снов (Banchenko Algorithm), синхронизация сновидений (n=8, 366 снов), Banchenko-Market
- [[association-of-sleep-research-projects]] — Второе название в аффилиации авторов всех журнальных работ («Advanced Scientific Research Projects & Association of Sleep Research Projects») — показывает происхождение а
- [[ihna-ras]] — Институт РАН, с которым по публикациям в прессе проводился совместный эксперимент по осознанным сновидениям (2022)
- [[pub-reincarnation]] — Статья журнала ASRP Science, DOI 10.66082/asrp-2026-002 (собственный Crossref-префикс ASRP — не независимая валидация), опубликована 2026-05-17, 7 авторов
- [[pub-banchenko-business-model]] — Препринт OSF 10.31219/osf.io/3k7tn (2024-06) — NFT-вариант модели финансирования исследований

## Связанные реестры и обзоры
- [maps/overview.md](../overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта.
- [maps/publication-lineage.md](../publication-lineage.md) — линия публикаций: что на чём стоит.
- [identifiers](../../materials/identifiers.md) — DOI публикаций, Kazpatent / PCT (+ caveat h), US Copyright, ROR, ORCID.
- [claims-ledger](../../materials/claims-ledger.md) — C1, C13 (патенты: заявление ≠ факт).
- [glossary](../../materials/glossary.md) — концепции и именные методы · [chronology](../../materials/chronology.md) — даты.
- [hub-drafts/README](../hub-drafts/README.md) — черновики relation-синтезов по study-хабам (не канон).
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
> ⚠️ Тип издания фиксировать в метаданных: OAText/Opast/Science Excel числятся в pay-to-publish списках;
> мейнстрим портфеля — Moscow Economic Journal (ВАК). Честная внутренняя картина.

- Future entities без entity-страницы (см. секции выше): pub-reincarnation · hyperbolic-emitter-programs · qtdsa · axionetic-art · crossref.
- ⚠️ в § Патенты: документация патентов — репо `denisbanchenko`; статусы сверять по `materials/identifiers.md` (caveat b, h).
