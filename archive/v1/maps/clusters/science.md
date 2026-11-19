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

Журнал asrp.science (ASRP — собственный Crossref-издатель, префикс 10.66082; «рецензируемый» — **[заявлено]**, сведений о
рецензировании нет — claims-ledger C26), research-хаб (3 потока: study-репо ↔ ResearchGate ↔ журнал), патентные заявки
(выданных патентов нет).

## Источники кластера (sources/)
Субмодули с первичными документами кластера (описания — из `index.md` § Источники). Папка может быть пуста → `git submodule update --init --checkout --depth 1 sources/<x>`. 🔒 = PII, не цитировать · ⬜ = стаб без контента.
- `sources/research-hub` — реестр публикаций (DOI), 14 study-репо (`studies/`), PDF-отчёты (`reports/`), журнал.
- `sources/legal/patents-hub` — патентный портфель: снимок кабинета Kazpatent, Atlant (вложенный субмодуль). Здесь: ground-truth статусов заявок: `patents/kazpatent/cabinet-status-2026-07-14.md`.
- `sources/legal/corporate` — корпоративные записи: 3 юрлица, 4 US Copyright, лицензии, ROR, снимки реестров. Здесь: US Copyright (`copyrights/<номер>/metadata.yaml`), ROR.
- `sources/website-content/science` — ⬜ стаб: сайт asrp.science (контент не извлечён).
- `sources/legal/grants` — ⬜ стаб: только README-спецификация грантов.

## Ключевые сущности
Подробные перечни — в тематических секциях ниже (публикации · исследования · патенты · theory-anchors · институции).
- [[asrp-science]] — журнал «ASRP Journal of Ontology & Complex Systems» (в статье 003 — «ASRP.science»); **[заявлено]** peer-review: в репо журнала нет ни рецензентов, ни дат подачи/принятия, ISSN не найден; **[факт]** 3 статьи с DOI `10.66082/asrp-2026-001…003` + 7 заглушек-черновиков, все статьи — авторства команды ASRP (`sources/research-hub/journal/documents/README.md:55`, `:62`, `:261` → [досье журнала](../studies/asrp-science-journal.md), claims-ledger C26)
- Досье первичных источников (2026-11-19) — исследования: [asrp-science-journal](../studies/asrp-science-journal.md) · [banchenko-dream-research](../studies/banchenko-dream-research.md) · [hyperbolic-platform](../studies/hyperbolic-platform.md) · [hyperbolic-blood-plasma](../studies/hyperbolic-blood-plasma.md) · [hyperbolic-saccharomyces](../studies/hyperbolic-saccharomyces.md) · [hyperbolic-agricultural](../studies/hyperbolic-agricultural.md) · [hyperbolic-daat-crystal](../studies/hyperbolic-daat-crystal.md) · [hyperbolic-emitter-programs](../studies/hyperbolic-emitter-programs.md) · [qtdsa](../studies/qtdsa.md) · [uap-reverse-engineering](../studies/uap-reverse-engineering.md) · [axionetic-art](../studies/axionetic-art.md); остальные — в [[rnd]].
- Досье патентных заявок: [fbhfs](../patents/fbhfs.md) · [inspira-x](../patents/inspira-x.md) · [gfs](../patents/gfs.md) · [biophotonic](../patents/biophotonic.md) · [axionetic](../patents/axionetic.md) · [drift](../patents/drift.md) · [body-food](../patents/body-food.md).
- Каналы кластера (канон — [[channels]]):
  - [[linkedin-group-asrp-science]] — linkedin · per-project group
  - [[tiktok-asrp-science]] — tiktok · 20 followers · 353 likes

## Публикации (ключ — DOI; см. `materials/identifiers.md`)
- [[pub-inspira-x-validation]] (DOI 10.66082/asrp-2026-001) · [[pub-bci-neural-review]] ·
  [[pub-gms-gfs-whitepaper]] (10.33140/JIBF.03.01.03) · [[pub-grivtsova-stress]] (10.58372/2835-6276.1206) ·
  [[pub-forecasting-banchenko-technology]] (10.33425/2690-8077.1119) · [[pub-dream-synchronisation]] ·
  [[pub-banchenko-market]] (10.55186/2413046X_2023_8_8_414) · [[pub-lucid-dreaming-induction]] (10.15761/JBN.1000134) ·
  [[pub-reincarnation]] (10.66082/asrp-2026-002; теоретическая, 2026-05-17) · [[pub-chrono-regulatory]] (10.66082/asrp-2026-003;
  **первая публикация по гиперболическому полю**, 2026-07-19; p=0.027 не выдерживает поправки на множественность, авторы:
  «not proof») · [[pub-banchenko-business-model]] (OSF 3k7tn).
- ⚠️ [[pub-inspira-x-validation]]: «clinical validation» — название статьи; по тексту это пилотное наблюдение N=77 «до/после»
  без контроля (claims-ledger C18). Все три статьи `10.66082/…` — самиздат, не независимая валидация → [досье журнала](../studies/asrp-science-journal.md).

## Исследования (research-хаб, поток 1)
- [[hyperbolic-blood-plasma]] · [[hyperbolic-saccharomyces]] · [[hyperbolic-agricultural]] ·
  [[hyperbolic-daat-crystal]] · [[hyperbolic-emitter-programs]] (видимость репо не установлена; каталог аудиопрограмм) ·
  [[uap-reverse-engineering]] · [[qtdsa]] (README-ТЗ метрологического детектора; связь с гиперболической линией сам репо
  отрицает — C24) · axionetic-art (study-репо проекта [[asrp-art]], отдельной страницы нет) · [[hyperbolic-field-platform]].
  Стадии по досье: плазма — «suggestive but inconclusive» (C19); дрожжи — 2 цикла из 3 (C20); агро — RCT не исполнен (C21);
  DAAT — людей не набирали (C16).
  Планируются (нет репо): [[hyperbolic-plants]], [[hyperbolic-fish-caviar]].

## Патенты (заявки; выданных нет; документация — репо `denisbanchenko` ⚠️)
⚠️ Прежний заголовок «портфель у ASRP ТОО ПНИР» снят 2026-11-19: по документам заявители — физлица-сооснователи, ТОО — адрес
переписки и плательщик пошлин, уступки нет (claims-ledger C13, C15; досье `maps/patents/*.md`).
- [[fbhfs-patent]] (KZ 2025/1095.1, экспертиза по существу) · [[inspira-x-patent]] (KZ 2025/0914.1, формальная экспертиза
  пройдена 2025-12-11) · [[gfs-patent]] (KZ 2025/1096.1, экспертиза по существу; предшественник 2024/1018.1 отозван 2025-04-01) ·
  [[biophotonic-patent]] (KZ 2025/1097.1, экспертиза по существу) · [[axionetic-patent]] (KZ 2025/0592.1; PCT/KZ2026/000010 —
  вх. «PCT 412362» — **считается изъятой с 2026-05-12**; предшественник 2024/0998.1 отозван 2025-03-14) ·
  [[drift-patent]] (KZ 2026/0347.1 = вх. № KZ 413554, формальная экспертиза; ⚠️ срок ответа ведомству истёк 2026-08-18) ·
  [[body-food-patent]] (только US Copyright; заявка Kazpatent документами не подтверждена — C27).
- ⚠️ Процессуальный риск: требование Kazpatent о патентном поверенном от 2026-05-18 — `materials/identifiers.md` § Kazpatent.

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
- [claims-ledger](../../materials/claims-ledger.md) — C1, C13, C15, C27 (патенты: заявление ≠ факт) · C16–C21 (исследования) · C26 (журнал).
- [glossary](../../materials/glossary.md) — концепции и именные методы · [chronology](../../materials/chronology.md) — даты.
- [hub-drafts/README](../hub-drafts/README.md) — черновики relation-синтезов по study-хабам (не канон).
- Связи и упоминания в источниках: [relations-ledger](../../materials/relations-ledger.md) (A→B с path:line) · [evidence-map](../../materials/evidence-map.md) (сущность → документы) · [aliases](../../materials/aliases.md) (написания в текстах).

## Открытые вопросы / TO VERIFY
> ⚠️ Тип издания фиксировать в метаданных: OAText/Opast/Science Excel числятся в pay-to-publish списках;
> мейнстрим портфеля — Moscow Economic Journal (ВАК). Честная внутренняя картина.

- Future entities без entity-страницы (см. секции выше): axionetic-art · crossref. (pub-reincarnation, hyperbolic-emitter-programs, qtdsa получили draft-страницы 2026-11.)
- Venue-флаг `pay-to-publish-flagged` для Opast и OAText стоит и в самом study-репо (`sources/research-hub/studies/banchenko-dream-research/metadata.yaml:29`, `:38`).
- RG `370913525` работы [[pub-lucid-dreaming-induction]]: study-репо — «removed: fabricated», другой файл хаба его содержит → owner-decision (`materials/identifiers.md` #8).
- ⚠️ в § Патенты: документация патентов — репо `denisbanchenko`; статусы сверять по `materials/identifiers.md` (caveat b, h).
