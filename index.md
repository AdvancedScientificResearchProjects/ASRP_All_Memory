---
title: "Index — Master Catalog"
title_ru: "Индекс — мастер-каталог"
type: moc
lang: en
status: verified
updated: 2026-11-19
---

# index.md — курируемый мастер-каталог

> Сгенерировано `scripts/gen-index.py` из frontmatter `maps/`, `materials/`, `decisions/`, корня. НЕ редактировать руками — перегенерировать после изменений.

## С чего начать — маршрутизация вопроса

Единая точка входа. Найди тип вопроса → открой «дом факта» → подтверди источником. Затем, если нужно: `maps/clusters/<cluster>.md` (MOC) → `maps/entities/<slug>.md`.

**Порядок доверия:** источник в `sources/` (или живой реестр) > реестр `materials/` > MOC `maps/clusters/` > entity-страница `maps/entities/` > `investigations/`, `docs/` (снимки, НЕ канон). При расхождении прав тот, кто левее; расхождение называй в ответе. Заявления ASRP о себе (доход, партнёрства, победы) — сверяй с `materials/claims-ledger.md`.

| Вопрос про… | Дом факта (читать) | Источник-подтверждение |
|---|---|---|
| Обзор: чем занимается ASRP, как устроена экосистема, «расскажи о проекте X» | `maps/overview.md` (факт / заявлено / дизайн; таблица 18 проектов сайта) → `maps/entities/<slug>.md` | `sources/ecosystem-map/README.md` · `sources/website-content/tech/pages/projects/` |
| Исследование или патент в деталях: дизайн, выборка, результаты, стадия, формула | `maps/studies/<slug>.md` · `maps/patents/<slug>.md` · `maps/courses/<slug>.md` (досье по первоисточнику) | `sources/research-hub/studies/<slug>/` · `sources/legal/patents-hub/patents/kazpatent/documents/` |
| Общая картина компании: что такое ASRP, что доказано vs заявлено, что работает сегодня, IP-статус, как говорить снаружи, риски (напр. подготовка краудфандинга) | `maps/company-overview.md` (одна страница; каждое утверждение со ссылкой на историю / нить / реестр; не канон) | `maps/stories/README.md` · `maps/threads/README.md` · `materials/identifiers.md` · `materials/claims-ledger.md` |
| Как связаны проекты между собой: цепочка «сон → прогноз», Kapusta/QRL, гиперболическое семейство и каналы, FBHFS как хаб, «ТОО держит» vs заявители, стек Inspira-X/drift/DAAT, журнал ↔ исследования, UAP-рёбра, «соседство ≠ зависимость» | `maps/threads/README.md` → `maps/threads/<нить>.md` (сквозные нити с отметками ✅/🟡/❌; не канон) | истории `maps/stories/<slug>.md` → `materials/relations-ledger.md` · `materials/claims-ledger.md` |
| Смысл / зачем / как говорить о проекте снаружи: зачем исследование, что доказано vs заявлено, откуда и куда ведёт цепочка (✅/🟡/❌) | `maps/stories/README.md` → `maps/stories/<slug>.md` (одна история на исследование; не канон) | досье `maps/studies/<slug>.md` → `sources/research-hub/studies/<slug>/` |
| Статьи школы и СМИ: серии, темы, какая статья о каком курсе / исследовании / патенте | `maps/articles/README.md` → `maps/articles/school.md` · `maps/articles/media.md` (связи проверены цитатой) | `sources/knowledge/arcanum12th-documents/documents/` · `sources/knowledge/media-documents/documents/` |
| Как связаны публикации, на чём основан продукт, какая эмпирическая база | `maps/publication-lineage.md` | `sources/research-hub/reports/<slug>/*.pdf` |
| Как X связано с Y; где X упоминается в источниках; как X называется в текстах | `materials/relations-ledger.md` (связи A→B с path:line) · `materials/evidence-map.md` · `materials/aliases.md` | пути в самих реестрах |
| Где лежит код/репозиторий проекта; какие репозитории есть у организации | `materials/repositories.md` (262 репо → сущность → путь в `sources/`) | `materials/repositories.json` (снимок GitHub API) |
| Юрлица: рег. номера, EIN/BIN, статус, участники | `materials/identifiers.md` § Юридические лица | `sources/legal/corporate/entities/<slug>/metadata.yaml` |
| Патенты: номера, стадии, заявители | `materials/identifiers.md` § Kazpatent / PCT (+ caveat h) · `materials/claims-ledger.md` C1, C13 | `sources/legal/patents-hub/patents/kazpatent/cabinet-status-2026-07-14.md` |
| US Copyright, товарный знак, ROR, ORCID, лицензии | `materials/identifiers.md` § Реестровые / US Copyright | `sources/legal/corporate/copyrights/<номер>/metadata.yaml` |
| Публикации: DOI, журнал, дата, авторы | `materials/identifiers.md` § DOI публикаций → `maps/entities/pub-*.md` | `sources/research-hub/reports/<slug>/metadata.yaml` · `sources/research-hub/README.md` |
| Что не сходится / открытые вопросы: расхождения цифр и статусов внутри study-репо, устаревшая документация, неподтверждённые патентные статусы, очередь решений владельца | `materials/open-questions.md` (по исследованиям, с классом: data-inconsistency / documentation-stale / legal-status / needs-owner; раздел «Решения владельца — очередь») · граница доказанного — `materials/claims-ledger.md` S-строки | `guide/OPEN.md` и `guide/EVIDENCE.md` в репо `github.com/AdvancedScientificResearchProjects/<репо>` (ветка main) |
| «Правда ли, что…»: партнёрство, доход, победа, работающий продукт | `materials/claims-ledger.md` (заявление ≠ факт) | см. колонку Provenance в реестре |
| Деньги: доход, патроны, сделки, pipeline | `maps/clusters/commerce.md` + `materials/claims-ledger.md` C4–C7 | `sources/ecosystem-map` (MONEY_FLOW) · `sources/legal/contracts/asrp` (private) |
| Даты и хронология | `materials/chronology.md` | `sources/website-content/tech/pages/chronology/` |
| Партнёры | `materials/partnerships-registry.md` | `sources/partnerships-hub` · `sources/website-content/tech` |
| Люди: роль, связи, соавторство | `maps/entities/<slug>.md` (списки «Команда» / «Внешние лица» ниже) | `sources/website-content/tech/pages/team/` · `sources/ecosystem-map/whitepaper/README.md` |
| Проекты и исследования: что это, результаты | `maps/clusters/rnd.md` (или MOC кластера) → `maps/entities/<slug>.md` | `sources/research-hub/studies/<study>` · `sources/research-hub/README.md` |
| Курсы и образование | `maps/clusters/education.md` | `sources/courses-hub` · `sources/website-content/arcanum12th` |
| Термины и именные методы | `materials/glossary.md` | — |
| Соцсети и каналы | `materials/channels.md` | `sources/ecosystem-map/README.md` |
| Пресса и публичные упоминания | `maps/clusters/media.md` | `sources/press/press-mentions/` · `sources/knowledge/media-documents` |
| Договоры и контрагенты | `maps/clusters/commerce.md` (без PII — см. `memory-policy.md`) | `sources/legal/contracts/asrp` (private) |
| Правила записи, PII, схема frontmatter | `AGENTS.md` · `memory-policy.md` · `_taxonomy.md` | — |

## Карты по кластерам экосистемы

### 🎓 Education
MOC: [Cluster — Education](./maps/clusters/education.md)

Сущности: [[arcanum12th-education]], [[arcanum12th-bot]], [[banchenko-tarot-copyright]], [[tiktok-arcanum12th]], [[uap-course-agent-team]], [[woolf-university]], [[youtube-arcanum12th]]

### 🔬 Science
MOC: [Cluster — Science](./maps/clusters/science.md)

Сущности: [[asrp-science]], [[association-of-sleep-research-projects]], [[banchenko-algorithm]], [[pub-banchenko-business-model]], [[banchenko-dream-research]], [[blokhin-dreaming-cell]], [[ilya-blokhin]], [[ihna-ras]], [[kapustin-markers-algorithm]], [[kazpatent]], [[linkedin-group-asrp-science]], [[mnemonic-dream-synchronization]], [[osf]], [[pub-reincarnation]], [[researchgate-lab]], [[tiktok-asrp-science]], [[uspto-copyright-office]]

### 📰 Media
MOC: [Cluster — Media](./maps/clusters/media.md)

Сущности: [[asrp-media]], [[asrpart-exp-001]], [[dohoo]], [[facebook-asrp-tech]], [[gitex-ai-central-asia-2026]], [[instagram-asrp-media]], [[linkedin-asrp-llc]], [[linkedin-asrp-second-company]], [[medium-planned]], [[pinterest-boards-planned]], [[pinterest-hourly-automation]], [[telegram-asrptech]], [[telegram-electronics-md]], [[tiktok-asrp-media]], [[tiktok-asrp-tech]], [[tiktok-ovseannikova]], [[traktor-camp-6]], [[uap-proof-of-concept-berlin-2026]], [[vk-planned]], [[vidrush]], [[x-asrptech]], [[youtube-asrpmedia]], [[youtube-asrptech]], [[asrp-tech]]

### ⚙️ R&D / Deep Tech
MOC: [Cluster — R&D / Deep Tech](./maps/clusters/rnd.md)

Сущности: [[astanahub-digital-bridge-2025]], [[bob-lazar]], [[boeing]], [[channel-17]], [[channel-19-21-taxonomy]], [[pub-chrono-regulatory]], [[cortical-labs]], [[cortical-labs-outreach]], [[darpa]], [[dna-resonance-research-foundation]], [[doe-los-alamos]], [[ecp-2026-04-04-session]], [[gfs-code-repositories]], [[gfs]], [[gfs-patent]], [[gms-patent]], [[grivtsova-method]], [[hyperbolic-dispersion-cancer]], [[hyperbolic-emitter-programs]], [[hyperbolic-fish-caviar]], [[hyperbolic-plants]], [[hyperbolic-field-platform]], [[hyperbolic-field-theory]], [[hyperbolic-agricultural]], [[hyperbolic-blood-plasma]], [[hyperbolic-daat-crystal]], [[hyperbolic-saccharomyces]], [[inspira-x]], [[jinr-dubna]], [[inspira-x-patent]], [[fbhfs-patent]], [[biophotonic-patent]], [[drift-patent]], [[mjff-outreach]], [[strategy-medical-center]], [[michael-j-fox-foundation]], [[nci-sbir-fy26]], [[nci-nih]], [[nswc-ihd]], [[nswc-ihd-outreach]], [[neiry]], [[qtdsa]], [[quantum-resistant-ledger]], [[rebis]], [[stanford-nolan]], [[stanford-university]], [[temporal-desynchronization]], [[theta-hackathon-berlin]], [[three-dimensional-time]], [[us-doe-lanl]], [[va]], [[uap-reverse-engineering]], [[vadim-chernobrov]]

### 🎨 Consciousness Technology
MOC: [Cluster — Consciousness Technology](./maps/clusters/consciousness.md)

Сущности: [[asrp-art]], [[asrp-dance]], [[asrp-drift]], [[daat-crystal]], [[gms]], [[koniku]], [[linkedin-group-asrp-art]], [[mental-object]], [[neurable]], [[paradromics]], [[spr-sensing-platform]], [[saatchi]], [[tiktok-asrp-art]], [[auction-house-a]], [[auction-house-b]], [[youtube-asrpart]]

### 💱 Commerce & Lifestyle
MOC: [Cluster — Commerce & Lifestyle](./maps/clusters/commerce.md)

Сущности: [[asrp-trademark-kz-94456]], [[asrp-exchange]], [[asrp-fashion]], [[asrp-shop]], [[affiliate-commission]], [[big-pharma-functional-foods-cluster]], [[bioreactor-algae-cluster]], [[body-food-system]], [[crowdfunding-inspira-x]], [[cultured-meat-cluster]], [[direct-sales-daat]], [[government-contracts]], [[inspira-x-crowdfunding]], [[investors-non-equity]], [[kz-media-license]], [[kapusta-money]], [[osnova-gmbh]], [[patrons]], [[research-grants]], [[seeds-agri-inputs-cluster]], [[sports-nutrition-cluster]], [[youtube-asrpfashion]], [[stock-asrp]]

## Все сущности по типу (`maps/entities/`)

Строка = wikilink на страницу — название · факт-однострочник (из entity-страницы). Счётчик в заголовке — число entity-СТРАНИЦ, а не объектов реального мира. Полные списки — в `materials/identifiers.md`: патентных заявок Kazpatent — 7 (по одной из них, Axionetic, есть ещё международная PCT; это НЕ «8 патентов», выданных патентов нет), публикаций — 10, US Copyright — 4.

### Проекты (30)
- [[asrp-art]] — ASRP.art · [дизайн] Платформа измерения реакций зрителей на произведения искусства («Neurophysiological art valuation (SPR)» – формулировка сайта). ⚠️ [факт]…
- [[asrp-dance]] — ASRP.dance · Movement neuroscience · cortical activation
- [[asrp-drift]] — ASRP.drift (PlayOne) · [дизайн] Neurointegration for team synchronisation (EEG-нейрофидбек + AI-аналитика – как описано). ⚠️ [факт] study-репо:…
- [[asrp-exchange]] — ASRP.exchange / ASRP Market · [дизайн] Consciousness-state marketplace: описан в whitepaper GMS/GFS как отдельная БД и биржа токенизированных состояний. ⚠️ Кода биржи/токенов нет,…
- [[asrp-fashion]] — ASRP.fashion · Living biocompatible textiles (plant/bacteria/fungi)
- [[asrp-media]] — ASRP.media · Official media + science-popularising content
- [[asrp-science]] — ASRP.science · Scientific journal — self-published (ASRP); «peer-review» заявлено, но в репо журнала нет рецензентов, редакторов, дат рецензирования и ISSN…
- [[asrp-shop]] — ASRPshop · B2C storefront for DAAT crystals + ASRP.fashion
- [[arcanum12th-education]] — Arcanum12th.education · Educational platform · raw biological-data source (genetic, EEG, GSR, ANS)
- [[arcanum12th-bot]] — Arcanum12th_BOT · Dreams journal (текст снов) → GFS. ⚠️ «biosensor data» — только заявление графа/реестров: в коде 4 репозиториев бота биосенсорного кода нет; в старом…
- [[banchenko-dream-research]] — Banchenko Dream Research Study · Study-репозиторий линии сновидений: три трека — индукция осознанных снов (Banchenko Algorithm), синхронизация сновидений (n=8, 366 снов),… · `draft`
- [[body-food-system]] — Body Food System · Genetics-based personalised nutrition
- [[daat-crystal]] — DAAT Crystal · [заявлено] Premium cognitive-enhancement device · crystal+Inspira-X+neurointerface – продуктовый стек существует только как заявление сайта/графа. ⚠️… · `external-unverified`
- [[gfs]] — GFS — Global Forecasting System · Dream analysis → forecasts (B2G/B2B); биосенсорный вход – [дизайн]. ⚠️ [факт] код принимает только текст сна; с 2026-08-06 /gfs-api выключен (410), у…
- [[gms]] — Global Mental System (GMS) · [дизайн] Cognitive process synchronisation · meta-cluster: архитектура по whitepaper 10.33140/JIBF.03.01.03. ⚠️ Кода и API нет («no GMS code / API…
- [[hyperbolic-emitter-programs]] — Hyperbolic Field Emitter Programs · Каталог аудиопрограмм (MP3/M4A) для излучателей гиперболического поля, организованный по «древу сефирот»: 8 активных программ, 138 файлов; активные… · `draft`
- [[hyperbolic-fish-caviar]] — Hyperbolic Field Fish Caviar Study · [дизайн] Планируемое исследование икры рыб (aquaculture embryonic kinetics): study-репо нет, данных нет; OSF-регистрация 10.17605/OSF.IO/JGT3H…
- [[hyperbolic-plants]] — Hyperbolic Field Plants Study · [дизайн] Планируемое исследование растений (germination + growth kinetics): study-репо нет; OSF-регистрация 10.17605/OSF.IO/JGT3H (заявл. 2026-04-22)…
- [[hyperbolic-field-platform]] — Hyperbolic Field Platform Study (FBHFS umbrella) · Зонтичный теоретико-синтетический репозиторий гиперболической платформы: общий механизм T₊/T₀/T₋ для семян, плазмы, дрожжей и когнитивных тестов;… · `draft`
- [[hyperbolic-agricultural]] — Hyperbolic_Field_Agricultural_Study · [дизайн] Агро-исследование «гиперболического поля»: RCT-протокол v8.3 (13 групп × 6 культур) написан, но не исполнен – статус репо «Protocol…
- [[hyperbolic-blood-plasma]] — Hyperbolic_Field_BloodPlasma_Study · Исследование свёртывания плазмы крови под «гиперболическим полем»: 7 доноров, 101 фото, каналы 0/19/21, руководитель и дизайн эксперимента — V.…
- [[hyperbolic-daat-crystal]] — Hyperbolic_Field_DAAT_Crystal_Study · [дизайн] Пакет протоколов (не отчёт о результатах): кристаллы, выращенные под эмиттером, vs идентичный sham, двойной слепой AB/BA-кроссовер,…
- [[hyperbolic-saccharomyces]] — Hyperbolic_Field_SaccharomycesCerevisiae_Study · Исследование дрожжей под «гиперболическим полем» (репо Hyperbolic_Field_SaccharomycesCerevisiae_Study; каналы CH0/17/19/21): CH17 +83% по счёту… · `draft`
- [[inspira-x]] — Inspira-X · Dual-channel pneumograph + ECG (как заявлено; статья описывает только двухканальный пневмограф) · «DAAT Crystal stack» – [заявлено]. ⚠️ Единственная…
- [[inspira-x-crowdfunding]] — Inspira-X crowdfunding · Kickstarter-class campaign
- [[kapusta-money]] — Kapusta.money · [дизайн] Rating-system substrate (NOT just a currency) · механизм описан в заявке GFS. ⚠️ [факт] в коде Kapusta – целочисленный баланс users.balance…
- [[qtdsa]] — QTDSA — Quantum-Grade Time Deviation Sensor Array · Концепт-спецификация детектора нестабильности массива осцилляторов (FPGA + TDC, цель ≤10–50 пс, 8–64 каналов). Репозиторий состоит из одного README;… · `draft`
- [[uap-reverse-engineering]] — UAP_Reverse_Engineering_Study · Мультитрековое (11 треков) исследование-свод архивов о UAP + ECP/AI-разбор одного артефакта UAP-FRAG-001 (7/10 совпадений, слепота нарушена у 2 из 3… · `draft`
- [[asrp-tech]] — asrp.tech · Projects & patents portfolio site
- [[stock-asrp]] — stock.asrp.* subdomain · Mental Objects database, neurointerface ingest

### Публикации (11)
- [[pub-bci-neural-review]] — BCI Systems and Neural Interfaces — ASRP Research Group Technical Review · ResearchGate: https://www.researchgate.net/publication/396126506 · status: 🟡 Technical Report (journal article in preparation)
- [[pub-banchenko-business-model]] — Banchenko Business Model (NFT-funding) · Препринт OSF 10.31219/osf.io/3k7tn (2024-06) — NFT-вариант модели финансирования исследований; строка #10 реестра публикаций; текст в подключённых… · `draft`
- [[pub-dream-synchronisation]] — Banchenko's Mnemonic Dream Synchronization Method (Blokhin Cell Concept) · International Internal Medicine Journal 2(1) (Opast), 2024-01 · journal DOI 10.33140/IIMJ.02.01.06 · OSF preprint 10.31219/osf.io/mgpxn ·…
- [[pub-banchenko-market]] — Banchenko-Market — Funding for Fundamental Science via Blockchain · Moscow Economic Journal 8(8), 2023-08 · DOI 10.55186/2413046X_2023_8_8_414 · ResearchGate: https://www.researchgate.net/publication/378492156 ·…
- [[pub-chrono-regulatory]] — Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants · Статья журнала ASRP Science, DOI 10.66082/asrp-2026-003 (собственный префикс ASRP; Crossref-проверка в памяти не проводилась), онлайн с 2026-07-19, 4… · `draft`
- [[pub-forecasting-banchenko-technology]] — Forecasting Social, Geopolitical and Economic Events — Banchenko-Technology · ResearchGate: https://www.researchgate.net/publication/381995064 · status: ✅ Article · July 2024 · DOI 10.33425/2690-8077.1119 · 14 authors
- [[pub-grivtsova-stress]] — Grivtsova stress diagnostics & management · ResearchGate: https://www.researchgate.net/publication/394039715 · status: ✅ Article (American Journal of Medical and Clinical Research & Reviews,…
- [[pub-inspira-x-validation]] — Inspira-X Clinical Validation — Methodology for Correcting Breathing Patterns via Biofeedback · Статья «Clinical Validation of the Inspira-X System: A Methodology for Correcting Breathing Patterns via Biofeedback», DOI 10.66082/asrp-2026-001…
- [[pub-reincarnation]] — Reincarnation as an Object of Interdisciplinary Research · Статья журнала ASRP Science, DOI 10.66082/asrp-2026-002 (собственный Crossref-префикс ASRP — не независимая валидация), опубликована 2026-05-17, 7… · `draft`
- [[pub-lucid-dreaming-induction]] — Research on methods of inducing lucid dreaming (Banchenko Algorithm) · journal «Brain and Nerves» (OAText, ISSN 2515-012X), vol. 8, pp. 1-8, published 2023-03-24 · DOI 10.15761/JBN.1000134 · authors (4): D. Y. Banchenko,…
- [[pub-gms-gfs-whitepaper]] — Technological Transformations — GMS / GFS architectural whitepaper · ResearchGate: https://www.researchgate.net/publication/388438082 · status: ✅ Article (Journal of Investment Banking and Finance, Jan 2025) · DOI…

### Патенты (9)
- [[banchenko-technology-patent]] — Banchenko-Technology Set (Kazpatent) · Kazpatent · combined methods (dream-sync, mnemonic sync, GFS, market)
- [[gfs-patent]] — GFS — Global Forecasting System (Kazpatent) · Заявка Kazpatent KZ 2025/1096.1 (вх. № KZ 412106; не выданный патент): подана 2025-11-08 по переписке (кабинет: 2025-11-07), стадия «Экспертиза по…
- [[gms-patent]] — GMS — Global Mental System (Kazpatent) · Kazpatent · meta-cluster architecture · `draft`
- [[axionetic-patent]] — KZ 2025/0592.1 (+ PCT/KZ2026/000010, deemed withdrawn) — Axionetic Sensing Reactions Platform in Art (ASRP.art) · Семейство из трёх заявок на «Платформу ноогенетического измерения реакций на искусство» (выданного патента нет): национальная KZ 2025/0592.1 (вх. №…
- [[inspira-x-patent]] — KZ 2025/0914.1 — Inspira-X Respiratory Analysis · Заявка Kazpatent KZ 2025/0914.1 «ИНСПИРА-Х (INSPIRA-X)» (399693 – входящий «внутренний» номер заявки, НЕ номер патента): подана 2025-09-20,… · `external-unverified`
- [[fbhfs-patent]] — KZ 2025/1095.1 — Fractal Biomedical Hyperbolic Field System (FBHFS) · Заявка Kazpatent KZ 2025/1095.1 (не выданный патент): подана 2025-11-08 по письму ведомства (кабинет: 2025-11-07), формальная экспертиза пройдена…
- [[biophotonic-patent]] — KZ 2025/1097.1 — Biophotonic Neurodiagnostic System · Заявка Kazpatent KZ 2025/1097.1 (не выданный патент), офиц. название «Биофотонная оптическая нейродиагностическая система»: подана 2025-11-08, стадия…
- [[drift-patent]] — KZ 2026/0347.1 (вх. № KZ 413554) — ASRP.drift Neurointegration · Заявка Kazpatent KZ 2026/0347.1 (на сайте – входящий № KZ 413554; та же заявка, owner-ruling: перенумерация – identifiers.md caveat h), краткое…
- [[body-food-patent]] — US Copyright TXu002116250 — Body Food System · US Copyright Office registration TXu002116250 (2018-09-08 по сертификату; README патент-репо пишет «2024» без источника) – a COPYRIGHT, not a patent…

### Теоретический каркас (14)
- [[banchenko-algorithm]] — Banchenko Algorithm · Именной метод индукции осознанных сновидений (12 гипотез, дневник снов, проверки реальности); определён в публикации 2023 г. (DOI… · `draft`
- [[blokhin-dreaming-cell]] — Blokhin's Dreaming Cell Concept · Сетевая модель снов И. С. Блохина (Dreaming Cell / Dream Honeycombs / Dream Network); применена в публикации о синхронизации сновидений (2024). Не… · `draft`
- [[channel-17]] — CH17 (channel 17) · Канал 17 эмиттера гиперболического поля. В emitter-programs — CHANNEL_17 «The Star» (путь Netzach → Hod;… · `draft`
- [[channel-19-21-taxonomy]] — Channel-19 / Channel-21 taxonomy · [заявлено] Channel-19 = acceleration kinetics (T₊, Δt > 0) · Channel-21 = deceleration kinetics (T₋, Δt < 0) · used internally; T-notation used in…
- [[grivtsova-method]] — Grivtsova stress diagnosis and correction method · ЭЭГ→аудио альфа-нейротренинг И. В. Гривцовой: запись ЭЭГ преобразуется в аудиофайл, который пациент слушает месяц; публикация 2024 г. (DOI… · `draft`
- [[hyperbolic-dispersion-cancer]] — Hyperbolic Dispersion Materials for Cancer Detection · External peer-reviewed paper supporting the hyperbolic-fields × oncology framing
- [[hyperbolic-field-theory]] — Hyperbolic field (H-field) theory · Теоретическая рамка всей линии FBHFS: гиперболическая (финслерова) геометрия поля, восходящая к работам Д. Павлова и С. Кокарева; в публикациях ASRP… · `draft`
- [[kapustin-markers-algorithm]] — Kapustin Markers Algorithm / AI Dream Matching Model · ИИ-модель М. Капустина для сопоставления и поиска совпадений в текстах снов (она же «модель Arcanum12th»); введена в публикации о синхронизации… · `draft`
- [[mental-object]] — Mental Object · Центральное понятие архитектуры GMS: устойчивое состояние сознания, классифицированное ИИ и токенизируемое на квантово-устойчивом реестре; определено… · `draft`
- [[mnemonic-dream-synchronization]] — Mnemonic Dream Synchronization Method (Banchenko) · Метод групповой синхронизации сновидений: совместный просмотр сериала + обсуждение в Telegram, поиск общих «тег-мемов» в дневниках снов; описан в… · `draft`
- [[quantum-resistant-ledger]] — Quantum Resistant Ledger (QRL) · Quantum-resistant blockchain for secure transmission and storage of Mental Objects · substrate for Kapusta.money settlement layer
- [[spr-sensing-platform]] — SPR — Sensing Platform of Reactions · Название метода ASRP.art в маркетинговых текстах: оценка произведения по нейрофизиологической реакции зрителя. В самом репозитории исследования… · `draft`
- [[temporal-desynchronization]] — Temporal-desynchronization hypothesis · Primary pathogenic factor in UAP-adjacent oncology = temporal desynchronization of biological processes (NOT classical mutagenic damage); therapy =…
- [[three-dimensional-time]] — Three-Dimensional Time framework · World Scientific · DOI 10.1142/S2424942425500045 · mathematical formalism extending physical time from one to three dimensions; provides theoretical…

### Институции (29)
- [[association-of-sleep-research-projects]] — Association of Sleep Research Projects · Второе название в аффилиации авторов всех журнальных работ («Advanced Scientific Research Projects & Association of Sleep Research Projects») —… · `draft`
- [[boeing]] — Boeing · DoD prime · congressional disclosures on reverse-engineering spend
- [[cortical-labs]] — Cortical Labs · Melbourne biocomputing pioneer (DishBrain · neuron-silicon)
- [[czech-cellular-meat-partner]] — Czech cellular-meat partner (name withheld) · Czech cultured-meat partner (placeholder pending public confirmation)
- [[darpa]] — DARPA · U.S. Defense Advanced Research Projects Agency
- [[dna-resonance-research-foundation]] — DNA Resonance Research Foundation · Внешняя аффилиация И. В. Савельева (CSO ASRP, Senior Researcher фонда) по таблице авторов whitepaper. Свидетельство:… · `draft`
- [[ihna-ras]] — Institute of Higher Nervous Activity and Neurophysiology RAS (IHNA RAS) · Институт РАН, с которым по публикациям в прессе проводился совместный эксперимент по осознанным сновидениям (2022); упоминается в прессе об ASRP и в… · `draft`
- [[jinr-dubna]] — JINR Dubna · Joint Institute for Nuclear Research · international (~31 member countries) · element-115 synthesis · institutional context
- [[kazpatent]] — Kazpatent · Kazakhstan patent office
- [[koniku]] — Koniku · Biohybrid neural-silicon systems · Phase-4 ASRP.drift / DAAT cognitive-stack target
- [[strategy-medical-center]] — Medical Center / Stress Relief Center «Strategy» · Центр И. В. Гривцовой (стресс-диагностика, альфа-нейротренинг); источник выборки публикации 2024 г.; значится публичным партнёром на… · `draft`
- [[michael-j-fox-foundation]] — Michael J. Fox Foundation · Neurodegenerative-disease research foundation
- [[nci-nih]] — NIH / NCI · National Institutes of Health · National Cancer Institute
- [[nswc-ihd]] — NSWC IHD / NAVSEA · Naval Surface Warfare Center Indian Head Division · DoD RDT&E
- [[neiry]] — Neiry · Производитель ЭЭГ-нейроинтерфейсов (neiry.ru); публичный партнёр на asrp.tech/collaborations; устройства Neiry описаны в обзоре BCI и названы… · `draft`
- [[neurable]] — Neurable · Consumer-grade neurointerface vendor · Phase-4 target
- [[osnova-gmbh]] — OSNOVA GmbH · Публичный партнёр на asrp.tech/collaborations (контрактное сотрудничество); репо-доки osnova-contract-docs подключены в… · `draft`
- [[osf]] — Open Science Framework (OSF) · Pre-registration platform for ASRP studies
- [[paradromics]] — Paradromics · High-bandwidth BCI implant vendor · Phase-4 target
- [[rebis]] — Rebis · Разработчик неинвазивных нейроинтерфейсов (rebis.site; интерфейс Hermes, 16-канальный ЭЭГ); публичный партнёр на asrp.tech/collaborations по проектам… · `draft`
- [[saatchi]] — Saatchi (Gallery + Art) · Saatchi Gallery (London brick-and-mortar) and Saatchi Art (online platform) · ASRP.art Phase-4 target · NOT the Saatchi & Saatchi advertising agency
- [[stanford-university]] — Stanford University · UAP-adjacent oncology research
- [[tesla-inc]] — Tesla Inc. · Tesla Business Program · corporate enterprise accreditation
- [[auction-house-a]] — Top-tier auction house A (Phase-4) · Top-tier international auction house · ASRP.art Phase-4 institutional partnership target · name withheld pre-contact
- [[auction-house-b]] — Top-tier auction house B (Phase-4) · Top-tier international auction house · ASRP.art Phase-4 target · name withheld pre-contact
- [[us-doe-lanl]] — U.S. Department of Energy / LANL · Los Alamos National Laboratory · UAP-adjacent reverse-engineering history
- [[va]] — U.S. Department of Veterans Affairs · Gulf War Syndrome veterans programmes
- [[uspto-copyright-office]] — USPTO / U.S. Copyright Office · U.S. patent and copyright registry
- [[woolf-university]] — Woolf University · Публичный партнёр на asrp.tech/collaborations (образование / аккредитация). Репозиторий woolf в организации — свалка вендоренного кода, в память не… · `draft`

### Команда (10)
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

### Внешние лица (12)
- [[alexander-ovsyannikov]] — Alexander Ovsyannikov · Lead patron of ASRP — likely family relation to V. Ovseannicova
- [[bob-lazar]] — Bob Lazar · Historical lineage anchor for UAP reverse-engineering claims (S-4, element-115)
- [[calendar-admin-stanford]] — Calendar admin (Stanford) · Manages Dr. Nolan's calendar; contact provided on request under NDA
- [[garry-nolan]] — Dr. Garry Nolan · UAP-adjacent oncology · The Phenomenon of Disclosure
- [[ilya-blokhin]] — Ilya S. Blokhin · Соавтор публикации о синхронизации сновидений (2024); автор концепции «ячейки сновидений»; в статье указан как Founder & CEO центра нейротехнологий… · `draft`
- [[lev-shishkin]] — Lev Shishkin · Dream-synchronisation paper co-author + patron
- [[nih-nci-contracting-specialist]] — NIH/NCI Contracting Specialist · Contact via official NIH SBIR portal · NCI SBIR FY26 track
- [[natasha-cortical-labs-contact]] — Natasha (Cortical Labs contact) · Communicated 2026-Q2 about active review of ASRP plasma research
- [[olena-mutsalkhanova-yushchenko]] — Olena Mutsalkhanova-Yushchenko · Banchenko-Technology forecasting paper co-author + patron
- [[robert-cardillo]] — Robert Cardillo · Posted the 11-case scientist-cluster LinkedIn analysis · April 2026
- [[tatyana-burilova]] — Tatyana Burilova · Whitepaper co-author (Banchenko-Technology + dream-sync) AND patron tier $5k
- [[vadim-chernobrov]] — Vadim Chernobrov · Field-research lineage referenced inside the UAP study (chernobrov-archive)

### Финансирование (7)
- [[affiliate-commission]] — Affiliate / commission · ASRP.media + ASRP.science + Arcanum12th + YouTube banner placements; canonical worked example: neurointerfa…
- [[crowdfunding-inspira-x]] — Crowdfunding (Inspira-X) · Kickstarter-class crowdfunding campaign in preparation for Inspira-X dual-channel pneumograph+ECG; pre-launch donate link already live at…
- [[direct-sales-daat]] — Direct sales (DAAT crystals) · DAAT crystals (premium tier) sold via asrp.tech + (forthcoming) ASRPshop + Arcanum12th community; pilot signals: bank top-management cohort acquired…
- [[government-contracts]] — Government contracts · DoD primes (Boeing-class subcontracts), VA (Gulf War Syndrome programmes), DARPA-class R&D (BAA portal active), NCI SBI…
- [[investors-non-equity]] — Investors (non-equity) · joint-activity agreements, advance-against-deliverable, structured loans — published on asrp.tech/ru/investors; deliberately preserves UBO control …
- [[patrons]] — Patrons (≈$165k cumulative) · Recurring philanthropic contributions across 7 tiers on asrp.tech/ru/patrons (Principal Philanthropist → Individual Contributor); cumulative ≈$165k —…
- [[research-grants]] — Research grants · UA/MD post-conflict soil-restoration grants for the agricultural study, royalty-model pilots with agri-holdings, foundation outbound (MJFF for…

### Аутрич (8)
- [[cortical-labs-outreach]] — Cortical Labs — active negotiations (2026-Q2) · ⚠️ Self-asserted, external-unverified – 0 third-party подтверждений, контрагент не реагировал (claims-ledger C2;… · `external-unverified`
- [[cultured-meat-outreach]] — Cultured-meat outreach (private) · Track to FDA/EU-accredited and scaling cultured-meat producers; entry pitch: biological response modulation → shorter doubling time → lower media…
- [[doe-los-alamos]] — DoE / Los Alamos — first-reader event · [заявлено] «U.S. Department of Energy / Los Alamos National Laboratory segment was the first federal reader of the UAP_Reverse_Engineering_Study repo… · `external-unverified`
- [[investor-outreach-log]] — Investor outreach log — pending material · Approximately ten interested investors / family offices in conversation; deck prevents close. Source list to be shared by founder.
- [[mjff-outreach]] — MJFF — neurodegenerative outreach (private) · Feb 28 / Mar 2 2026 correspondence dates · no public signal yet
- [[nci-sbir-fy26]] — NCI SBIR FY26 — submission then systemic cancellation · Submitted 22 Aug 2025 (Notice 75N91025R00005) · NCI cancelled October 2025 due to SBIR/STTR statutory-authorization expiry · materials retained for…
- [[nswc-ihd-outreach]] — NSWC IHD — Cardillo LinkedIn engagement · [заявлено] April 2026 · Cardillo posted 11-case scientist-cluster analysis · ASRP responded with UAP + plasma repos · «feedback received» –… · `external-unverified`
- [[stanford-nolan]] — Stanford / Nolan Lab — admin handoff (Feb 2026) · [заявлено] Feb 4 2026 LinkedIn DM · Nolan replied 'Sounds interesting' · directed to admin · detailed letter sent + plasma fibrin photo with T₊/T₀/T₋… · `external-unverified`

### События (8)
- [[asrpart-exp-001]] — ASRPART-EXP-001 · Черновик (v0.1) экспериментального дизайна исследования axionetic-art: оценка внутрисубъектной разницы ответа на целевое произведение против… · `draft`
- [[astanahub-digital-bridge-2025]] — AstanaHub / Digital Bridge 2025 — Industry 4.0 Pitch Battle · GFS submitted; did not pass selection stage
- [[ecp-2026-04-04-session]] — ECP-2026-04-04 session · ECP-сессия 2026-04-04: по UAP-репо – завершённая сессия по артефакту UAP-FRAG-001 (протокол ECP v2.0). ⚠️ «Producing the dataset later cited in… · `external-unverified`
- [[gitex-ai-central-asia-2026]] — GITEX AI Central Asia & Caucasus (4–5 May 2026, Almaty) · Технологическая конференция (ИИ, облака, кибербезопасность), Алматы, 4–5 мая 2026; на странице событий asrp.tech участниками названы Banchenko,… · `draft`
- [[telegram-broadcast-2026-04-20]] — Telegram broadcast 2026-04-20 — Forbes-list wearers · named DAAT Crystal individual wearers from Forbes list (names not disclosed)
- [[theta-hackathon-berlin]] — Theta Network Hackathon — Berlin · GFS presented at European conference and hackathon
- [[traktor-camp-6]] — Traktor CAMP 6 (5–7 June 2026, Moldova) · Ежегодный международный кемп для предпринимателей, Молдова, 5–7 июня 2026; на странице событий asrp.tech участниками названы Kapustin, Ovseannicova,… · `draft`
- [[uap-proof-of-concept-berlin-2026]] — UAP Proof of Concept session (21 May 2026, Berlin) · Сессия «Unidentified Aerial Phenomena: Proof of Concept for a New Class of Energy and Propulsion Technologies», Берлин, 21 мая 2026; спикер Georg… · `draft`

### Целевые кластеры (рынок) (5)
- [[big-pharma-functional-foods-cluster]] — Big-pharma / functional-foods cluster · Phase-3 functional-drinks + Phase-5 pharma adjunct targets
- [[bioreactor-algae-cluster]] — Bioreactor / algae-producers cluster · bioreactor and algae-production partners for Phase-3 scale-up of FBHFS biological products
- [[cultured-meat-cluster]] — Cultured-meat target cluster · pitch: biological-response modulation → shorter…
- [[seeds-agri-inputs-cluster]] — Seeds & agri-inputs cluster · Phase-3 large-scale agri pilots for FBHFS
- [[sports-nutrition-cluster]] — Sports-nutrition cluster · Sports-nutrition brands as B2B targets for Inspira-X biofeedback + DAAT cognitive-stack adjunct positioning

### Каналы (24)
- [[facebook-asrp-tech]] — Facebook /asrp.tech/ · facebook · ASRP. AI technologies
- [[instagram-asrp-media]] — Instagram @asrp.media · instagram · media content (login-gated)
- [[linkedin-group-asrp-art]] — LinkedIn group — ASRP.art · linkedin · per-project group
- [[linkedin-group-asrp-science]] — LinkedIn group — ASRP.science · linkedin · per-project group
- [[linkedin-asrp-llc]] — LinkedIn — ADVANCED SCIENTIFIC RESEARCH PROJECTS LLC · linkedin · company page · 50+ followers
- [[linkedin-asrp-second-company]] — LinkedIn — ASRP (second company) · linkedin · second company page
- [[medium-planned]] — Medium (planned per-project) · Per-project long-form text publications
- [[pinterest-boards-planned]] — Pinterest boards (planned) · Per-project Pinterest boards · SEO automation engine via Pinterest hourly cron
- [[researchgate-lab]] — ResearchGate Lab · researchgate · academic profile
- [[telegram-asrptech]] — Telegram @ASRPtech · telegram · main announcements channel
- [[telegram-electronics-md]] — Telegram @electronics_MD · telegram · engineering updates
- [[tiktok-arcanum12th]] — TikTok @arcanum12th · tiktok · new
- [[tiktok-asrp-art]] — TikTok @asrp.art · tiktok · 12 followers · 34 likes
- [[tiktok-asrp-media]] — TikTok @asrp.media · tiktok · 325 followers · 2499 likes
- [[tiktok-asrp-science]] — TikTok @asrp.science · tiktok · 20 followers · 353 likes
- [[tiktok-asrp-tech]] — TikTok @asrp.tech · tiktok · 6014 followers · 51.4K likes
- [[tiktok-ovseannikova]] — TikTok @ovseannikova · tiktok · personal (V. Ovseannicova)
- [[vk-planned]] — VK (planned) · RU-speaking audience for all projects
- [[x-asrptech]] — X (Twitter) @ASRPtech · x · news & announcements
- [[youtube-asrpart]] — YouTube @ASRPart · youtube · active
- [[youtube-asrpfashion]] — YouTube @ASRPfashion · youtube · active
- [[youtube-asrpmedia]] — YouTube @ASRPmedia · youtube · 18 subs
- [[youtube-asrptech]] — YouTube @ASRPtech · youtube · 447 subs · 22 videos · 27K views (since Jan 2018)
- [[youtube-arcanum12th]] — YouTube @Arcanum12th · youtube · active

### Контент-тулинг (5)
- [[dohoo]] — DOHOO — multi-platform publisher class · Cross-platform auto-posting with Video-to-Text + ChatGPT per-platform adaptation
- [[gfs-code-repositories]] — GFS code repositories (gfs-model / gfs-api / gfs-website / gfs-mcp) · Приватные репозитории кода GFS (созданы 2026-08-06): gfs-model (Python/FastAPI, движок), gfs-api (NestJS BFF), gfs-website (Nuxt 3), gfs-mcp (71… · `draft`
- [[pinterest-hourly-automation]] — Pinterest hourly-automation — SEO discovery class · Hourly cron · 3 boards parallel · ≈15-day ramp-up to first US traffic
- [[uap-course-agent-team]] — UAP Course Agent Team · Multi-agent team that builds ASRP's flagship capstone course on UAP reverse engineering.
- [[vidrush]] — Vidrush — AI production class · Text-prompt → full documentary video; reference example for ASRP content factory's AI production layer

### Юрлица (3)
- [[asrp-llc-florida]] — ASRP LLC (Florida) · Advanced Scientific Research Projects LLC · Florida #L17000209665 · operational/commercial entity (Tesla Business Program, DARPA BAA, USD contracting)
- [[asrp-uk-entity]] — ASRP UK entity (dissolved 2019) · ADVANCED SCIENTIFIC RESEARCH PROJECTS LTD · Companies House 11022831 · incorporated 2017-10-19 · DISSOLVED 2019-03-26 — reinstatement REFUTED (direct…
- [[asrp-too-pnir-kazakhstan]] — ASRP ТОО ПНИР (Kazakhstan) · Kazakhstan ТОО (BIN ***REMOVED***, Baikonur, 27 Jan 2024). ⚠️ «Holds the patent portfolio: 7 KZ + 1 PCT» – [заявлено] (формулировка графа; счёт – по…

### Аккредитации (2)
- [[darpa-baa-access]] — DARPA BAA proposal-portal access · explicitly clarified
- [[tesla-business-program]] — Tesla Business Program accreditation · Corporate-enterprise accreditation

### Раскрытия (4)
- [[asrp-group-ubo]] — ASRP Group (UBO control) · Beneficial-ownership and joint strategic control rest with V. Ovseannicova, M. Kapustin, D. Banchenko regardless of formal jurisdictional registration
- [[asrp-trademark-kz-94456]] — ASRP trademark KZ certificate No. 94456 · Товарный знак логотипа ASRP (не продукта), Казахстан, 2024-09-30; номер и реквизиты живут ТОЛЬКО в реестре. Свидетельство:… · `draft`
- [[banchenko-tarot-copyright]] — Banchenko tarot book/course copyright TXu 2-122-428 · US Copyright, зарегистрирован 2018-10-23 на Banchenko лично; номер, название и статус — ТОЛЬКО в реестре. К репо tarot-курса не привязан (репо номер… · `draft`
- [[kz-media-license]] — KZ media license KZ20VPY00087939 (2024-02-21) · Лицензия на СМИ asrp.media (Казахстан), выдана 2024-02-21; номер и реквизиты живут ТОЛЬКО в реестре. Свидетельство:… · `draft`

## Досье по первоисточникам (`maps/studies/`, `maps/patents/`, `maps/courses/`)

Что говорит сам репозиторий исследования / сама патентная заявка: дизайн, выборка, результаты «как заявлено», оговорки, расхождения с остальной памятью — всё с путями. `status: draft` — не утверждено владельцем.

- [Досье курса — ИИ-агенты — от теории к живым системам](./maps/courses/ai-agents.md)
- [Досье курса — Артефакты как высокотехнологичные устройства: амулеты, талисманы, магические машины - производство и использование (репо artifacts, рабочее имя «Артефакты как устройства»)](./maps/courses/artifacts.md)
- [Досье курса — Body Building / Биомеханика, техника и тренировочный процесс (репо body-building)](./maps/courses/body-building.md)
- [Досье курса — Дыхательные практики (репо breathing-practices)](./maps/courses/breathing-practices.md)
- [Досье курса — Протоколы связи и телеметрия (Communication Protocols & Telemetry)](./maps/courses/communication-protocols.md)
- [Досье курса — Программирование встроенных систем (Embedded Systems Programming)](./maps/courses/embedded-systems.md)
- [Досье курса — Нейроинженерия: Метафизическая активация экстрасенсорного восприятия путем разблокировки малоактивных областей головного мозга (репо extrasensory; EN: Neuroengineering: Metaphysical Activation of Extrasensory Perception)](./maps/courses/extrasensory.md)
- [Досье курса — Финслерова геометрия](./maps/courses/finsler-geometry.md)
- [Досье курса — Осознанные Сновидения: Первые Трансцендентальные Врата Онейрологии и Онейрогерменевтики (репо lucid-dreams)](./maps/courses/lucid-dreams.md)
- [Досье курса — Основы микроэлектроники и цифровой логики (Electronics and Microelectronics / Электроника и микроэлектроника)](./maps/courses/microelectronics.md)
- [Досье курса — Робототехника (системное проектирование роботов)](./maps/courses/robotics.md)
- [Досье курса — RTOS и встраиваемые операционные системы](./maps/courses/rtos-embedded-os.md)
- [Досье курса — Безопасность, SSH и отладка](./maps/courses/security-ssh-debugging.md)
- [Досье курса — Курс по технологии взаимодействия и синергии в системе Таро как области исследования: семиотика, метаанализ и герменевтика в исследовании сознания через архетипы (репо tarot, рабочее имя «Таро: семиотика и герменевтика»)](./maps/courses/tarot.md)
- [Досье курса — UAP Reverse Engineering: Engineering Course on Observation, Forensics, Propulsion Hypotheses and Technical Reconstruction / Реверс-инжиниринг UAP: инженерный курс по наблюдению, форензике, движительным гипотезам и технической реконструкции](./maps/courses/uap-reverse-engineering.md)
- [Досье патентной заявки — ПЛАТФОРМА НООГЕНЕТИЧЕСКОГО ИЗМЕРЕНИЯ РЕАКЦИЙ НА ИСКУССТВО](./maps/patents/axionetic.md)
- [Досье патентной заявки — БИОФОТОННАЯ ОПТИЧЕСКАЯ НЕЙРОДИАГНОСТИЧЕСКАЯ СИСТЕМА](./maps/patents/biophotonic.md)
- [Досье патентной заявки — Body Food System (BFS) / Система Питания Человеческого Тела](./maps/patents/body-food.md)
- [Досье патентной заявки — ПЛАТФОРМА НЕЙРОИНТЕГРАЦИОННОГО ИЗОМОРФНОГО РЕЗОНАНСА ДЛЯ РЕЗОНАНСНОЙ ИНТЕГРАТИВНОЙ ФУНКЦИОНАЛЬНОЙ ТРАНСКОМУНИКАЦИИ (ПНИРдрифт)](./maps/patents/drift.md)
- [Досье патентной заявки — ФРАКТАЛЬНАЯ БИОМЕДИЦИНСКАЯ СИСТЕМА ГИПЕРБОЛИЧЕСКИХ ПОЛЕЙ (FBHFS / ФБСГП)](./maps/patents/fbhfs.md)
- [Досье патентной заявки — ГЛОБАЛЬНАЯ СИСТЕМА ПРОГНОЗИРОВАНИЯ (GFS)](./maps/patents/gfs.md)
- [Досье патентной заявки — ИНТЕЛЛЕКТУАЛЬНЫЙ НЕЙРОСЕТЕВОЙ СПЕЦИАЛИЗИРОВАННЫЙ ПРОГРАММНЫЙ ИНСТРУМЕНТ РЕСПИРАТОРНОГО АНАЛИЗА ХАРАКТЕРИСТИК (ИНСПИРА-Х / INSPIRA-X)](./maps/patents/inspira-x.md)
- [Досье исследования — ASRP.drift — Neurointegration Platform Study / ASRP.drift — исследование нейроинтеграционной платформы](./maps/studies/asrp-drift.md)
- [Досье исследования — ASRP.science Documents / Документы ASRP.science](./maps/studies/asrp-science-journal.md)
- [Досье исследования — ASRP.art — Axionetic Sensing Reactions Platform in Art](./maps/studies/axionetic-art.md)
- [Досье исследования — BANCHENKO DREAM RESEARCH STUDY / ИССЛЕДОВАНИЕ СНОВИДЕНИЙ БАНЧЕНКО](./maps/studies/banchenko-dream-research.md)
- [Досье исследования — GLOBAL FORECASTING SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ СИСТЕМЫ ПРОГНОЗИРОВАНИЯ](./maps/studies/global-forecasting-system.md)
- [Досье исследования — GLOBAL MENTAL SYSTEM STUDY / ИССЛЕДОВАНИЕ ГЛОБАЛЬНОЙ МЕНТАЛЬНОЙ СИСТЕМЫ](./maps/studies/gms.md)
- [Досье исследования — Hyperbolic Field Agricultural Study / Исследование Влияния Гиперболических Полей на Сельское Хозяйство](./maps/studies/hyperbolic-agricultural.md)
- [Досье исследования — Hyperbolic Field Blood Plasma Study / Исследование Плазмы Крови после воздействия Гиперболических Полей](./maps/studies/hyperbolic-blood-plasma.md)
- [Досье исследования — Hyperbolic Field DAAT Crystal Study](./maps/studies/hyperbolic-daat-crystal.md)
- [Досье исследования — Hyperbolic Field Emitter Programs](./maps/studies/hyperbolic-emitter-programs.md)
- [Досье исследования — Hyperbolic Field Platform Study / Исследование платформы гиперболических полей](./maps/studies/hyperbolic-platform.md)
- [Досье исследования — Hyperbolic Field Saccharomyces Cerevisiae Study / Исследование Влияния Гиперболических Полей на Saccharomyces Cerevisiae](./maps/studies/hyperbolic-saccharomyces.md)
- [Досье исследования — INSPIRA-X STUDY / ИССЛЕДОВАНИЕ INSPIRA-X](./maps/studies/inspira-x.md)
- [Досье исследования — QTDSA — Quantum-Grade Time Deviation Sensor Array / Массив сенсоров отклонения времени квантового класса](./maps/studies/qtdsa.md)
- [Досье исследования — UAP REVERSE ENGINEERING STUDY / ИССЛЕДОВАНИЕ ПО РЕВЕРС-ИНЖИНИРИНГУ НАЯ (Reverse Engineering Hub)](./maps/studies/uap-reverse-engineering.md)

## Истории исследований (`maps/stories/`)

Слой смысла: зачем проект, что доказано / заявлено, откуда и куда, как говорить снаружи. Вход — [maps/stories/README.md](./maps/stories/README.md). `status: draft` — не канон.

- [История — ASRP.drift (PlayOne): платформа нейроинтеграции, концепция и заявка](./maps/stories/asrp-drift.md)
- [История — ASRP.science: самоиздаваемый журнал, три статьи с DOI](./maps/stories/asrp-science-journal.md)
- [История — ASRP.art (Axionetic): спецификация и аудит, не работающая платформа](./maps/stories/axionetic-art.md)
- [История — исследование сновидений Банченко: метод ОС, пилот синхронизации, модель финансирования](./maps/stories/banchenko-dream-research.md)
- [История — Global Forecasting System (GFS): прогнозы по снам, продуктовая плоскость выключена](./maps/stories/global-forecasting-system.md)
- [История — GMS (Global Mental System): архитектура токенизации состояний сознания, реализации нет](./maps/stories/gms.md)
- [История — гиперболическое поле и растения: запланированный RCT и пилотные анализы изображений](./maps/stories/hyperbolic-agricultural.md)
- [История — гиперболическое поле и плазма крови: нешифрованные фото, слабые сигналы](./maps/stories/hyperbolic-blood-plasma.md)
- [История — кристалл DAAT: пакет протоколов будущего исследования на людях, данных нет](./maps/stories/hyperbolic-daat-crystal.md)
- [История — программы эмиттера гиперболического поля: каталог аудио по Древу Сефирот](./maps/stories/hyperbolic-emitter-programs.md)
- [История — Hyperbolic Field Platform: теоретический зонтик над семейством Hyperbolic_Field_*](./maps/stories/hyperbolic-platform.md)
- [История — гиперболическое поле и пекарские дрожжи: сигнал плотности, а не кинетики ферментации](./maps/stories/hyperbolic-saccharomyces.md)
- [История — Inspira-X: дыхательный биофидбек-прибор, пилотная статья, патентные заявки](./maps/stories/inspira-x.md)
- [История — QTDSA: массив осцилляторов для измерения отклонения времени, стадия концепции](./maps/stories/qtdsa.md)
- [История — хаб UAP reverse engineering: один собственный эксперимент и десять компиляционных треков](./maps/stories/uap-reverse-engineering.md)

## Нити и картина компании (`maps/threads/`, `maps/company-overview.md`)

Сквозной слой смысла: [maps/company-overview.md](./maps/company-overview.md) — картина компании; вход в нити — [maps/threads/README.md](./maps/threads/README.md). `status: draft` — не канон.

- [Нить — заявители физлица против формулировки «ТОО держит»](./maps/threads/applicants-vs-too.md)
- [Нить — цепочка «сон → прогноз» (метод Банченко → бот → GFS)](./maps/threads/dream-forecast-chain.md)
- [Нить — FBHFS (KZ 2025/1095.1) как хаб гиперболической линии](./maps/threads/fbhfs-hub.md)
- [Нить — семейство «гиперболического поля» и таксономия каналов](./maps/threads/hyperbolic-family.md)
- [Нить — «стек» Inspira-X / Drift / DAAT: маркетинговая связка против интерфейсов](./maps/threads/inspira-drift-daat-stack.md)
- [Нить — Kapusta.money, QRL и слой токена/биржи](./maps/threads/kapusta-qrl.md)
- [Нить — «списки соседей» не зависимости (QTDSA и «Related Research Repositories»)](./maps/threads/sibling-lists-not-dependencies.md)
- [Нить — UAP: рёбра только из графа (институции и связи с экосистемой)](./maps/threads/uap-graph-only-edges.md)
- [Нить — самоопубликованный контур валидации (журнал ↔ исследования)](./maps/threads/validation-loop.md)

## Реестры (`materials/`)

- [Aliases Registry](./materials/aliases.md)
- [Social Channels Registry](./materials/channels.md)
- [Chronology](./materials/chronology.md)
- [Claims Ledger](./materials/claims-ledger.md)
- [Evidence Map](./materials/evidence-map.md)
- [Glossary](./materials/glossary.md)
- [Deep-read findings of study repositories (inputs)](./materials/harvest/deep/README.md)
- [Identifiers Registry](./materials/identifiers.md)
- [Open Questions Registry](./materials/open-questions.md)
- [Partnerships Registry](./materials/partnerships-registry.md)
- [GFS — Techstars Founder Catalyst 2026 application deck](./materials/presentations/gfs-founder-catalyst-2026/README.md)
- [Relations Ledger](./materials/relations-ledger.md)
- [Repositories Registry](./materials/repositories.md)

## Канон (корень + decisions/)

- [AGENTS.md](./AGENTS.md) — контракт: схема frontmatter, 3 процесса, именование (`CLAUDE.md` наследует его)
- [ONBOARDING — ASRP second-memory (asrp.memory)](./ONBOARDING.md)
- [Taxonomy](./_taxonomy.md)
- [ADR-0001 — Second Memory Repository](./decisions/ADR-0001-second-memory-repository.md)
- [ADR-0002 — Canonical Writable Layer & Derived Graph](./decisions/ADR-0002-canonical-writable-layer.md)
- [ADR-0003 — Research method: map→adversarial-verify + model-routing](./decisions/ADR-0003-research-method.md)
- [ADR-0004 — Ecosystem access model: one Person, product-local Grants, permissions in code](./decisions/ADR-0004-ecosystem-access-model.md)
- [Work Log](./log.md)
- [Memory Policy](./memory-policy.md)
- [maps/overview.md](./maps/overview.md) — обзор: чем занимается ASRP, как работает экосистема, 18 проектов сайта · [maps/publication-lineage.md](./maps/publication-lineage.md) — линия публикаций
- [maps/home.md](./maps/home.md) — вторичный обзорный MOC-of-MOCs · [maps/hub-drafts/](./maps/hub-drafts/README.md) — черновики relation-синтезов
- [ECOSYSTEM_GRAPH_SEED.md](./ECOSYSTEM_GRAPH_SEED.md) — граф-seed (исходник entity-страниц) · [docs/](./docs/README.md) — проектный бриф (исторический, НЕ канон)

## Investigations (снимки исследований — НЕ канон)

Статус циркуляции каждого файла — в [investigations/README.md](./investigations/README.md). Факт из investigation считается каноном только после переноса в реестр/MOC.

- [Fable Second-Opinion Review of the Liveness Audit (2026-07-10)](./investigations/2026-07-10-fable-review.md)
- [Liveness Audit — asrp.memory (2026-07-10)](./investigations/2026-07-10-liveness-audit.md)
- [Ecosystem Relations Mapping — 5 Private Study Hubs (2026-07-11)](./investigations/2026-07-11-ecosystem-relations-mapping.md)
- [Ecosystem Relations Mapping — Hyperbolic Field Platform (2026-07-11)](./investigations/2026-07-11-hyperbolic-platform-ecosystem-relations.md)
- [Handoff — ecosystem-relations harvest & насыщение (2026-07-13)](./investigations/2026-07-13-handoff.md)
- [Kumu-Migration Assessment — seed vs kumu.json source-of-truth (2026-07-13)](./investigations/2026-07-13-kumu-migration-assessment.md)
- [Ecosystem Relations — media-documents corpus (2026-07-13)](./investigations/2026-07-13-media-documents-relations.md)
- [Ecosystem Relations — Press + Arcanum12th Knowledge + Canon-Drift + 6-Hub Bilateral (2026-07-13)](./investigations/2026-07-13-press-knowledge-drift-bilateral.md)
- [Ecosystem Relations Mapping — UAP Hub + Hyperbolic Agricultural (2026-07-13)](./investigations/2026-07-13-uap-agricultural-ecosystem-relations.md)
- [Banchenko biography — press harvest (verified snapshot)](./investigations/2026-07-14-banchenko-biography.md)
- [Capitalization — asset-based synthesis (canon-only)](./investigations/2026-07-14-capitalization-asset-based.md)
- [Contracts harvest — commerce ground-truth (verified snapshot)](./investigations/2026-07-14-contracts-commerce-groundtruth.md)
- [Cortical Labs engagement — bilateral verification (verified snapshot)](./investigations/2026-07-14-cortical-labs-verification.md)
- [DOI/research anomaly resolution — web verification (verified snapshot)](./investigations/2026-07-14-doi-resolution.md)
- [Education-backup harvest — Arcanum 12 Academy DB (verified snapshot)](./investigations/2026-07-14-education-backup-harvest.md)
- [Handoff — research round + first canonization + hub-distribution (2026-07-14)](./investigations/2026-07-14-handoff.md)
- [M1 cheap-ingest — design (GLM judge-panel synthesis, owner-approval pending)](./investigations/2026-07-14-m1-cheap-ingest-design.md)
- [MONEY_FLOW claim-audit + whitepaper geography (T14/T24 + T16)](./investigations/2026-07-14-moneyflow-geography.md)
- [Open owner-decisions — evidence + recommendation (for ruling)](./investigations/2026-07-14-owner-decisions.md)
- [person·external candidates — interview corpus consolidation (P1)](./investigations/2026-07-14-person-candidates.md)
- [Presentations + doc-dump harvest (verified snapshot)](./investigations/2026-07-14-presentations-docdump-harvest.md)
- [Research backlog + model-routing + ready-to-run prompts](./investigations/2026-07-14-research-backlog.md)
- [Session reflection (orchestrator) — method, model-routing, and what I'd change](./investigations/2026-07-14-session-reflection-orchestrator.md)
- [Session report (Fable) — research round + first canonization + hub-distribution](./investigations/2026-07-14-session-report-fable.md)
- [Wave-1 harvest — website + courses/partnerships + DOI-verify (verified)](./investigations/2026-07-14-wave1-website-courses-doi.md)
- [Wave-2 harvest — arcanum-deep + axionetic-refs (verified, low-yield)](./investigations/2026-07-14-wave2-arcanum-axionetic.md)
- [Ф3 kumu-migration — execution prep (ordered plan + upstream diffs)](./investigations/2026-07-15-f3-prep.md)
- [Handoff & full onboarding — asrp.memory second-memory (2026-07-15)](./investigations/2026-07-15-handoff.md)
- [Ф3 kumu-migration — readiness diagnostic (R1)](./investigations/2026-07-15-kumu-migration-readiness.md)
- [PII-author dossier — owner-decision #2 (per-name classification)](./investigations/2026-07-15-pii-author-dossier.md)
- [Arcanum Landing Engine — full-stack AI landing system (case-study source)](./investigations/2026-07-16-arcanum-landing-engine.md)
- [Body Food System — document analysis (v1.6, v1.8, Vision Document)](./investigations/2026-07-16-bfs-document-analysis.md)
- [CourseKit → SDK: a direction to capture (2026-07-19)](./investigations/2026-07-19-course-kit-sdk-concept.md)
- [Fable work-plan for asrp.memory (2026-07-19)](./investigations/2026-07-19-fable-workplan.md)
- [Readiness audit — canon health, backlog status, Phase-1 sibling repos (2026-07-19)](./investigations/2026-07-19-readiness-audit.md)
- [Ecosystem access model — grounded research (2026-08-21)](./investigations/2026-08-21-access-model-research.md)
- [Agent navigability of asrp.memory — before/after on the golden set](./investigations/2026-11-19-agent-navigability.md)
- [Meaning-layer eval — 12 questions](./investigations/2026-11-19-meaning-eval.md)

## Источники (`sources/`, git submodules)

Bulk-контент и первичные документы. Папка может быть ПУСТА (приватные субмодули, `update=none`): проверь `git submodule status`, затем `git submodule update --init --checkout --depth 1 sources/<x>` (флаг `--checkout` обязателен; предразрешено, см. AGENTS.md). Внутри — сначала паспорт (`README.md` / `metadata.yaml`), потом Grep.

| путь | репозиторий | что внутри | update | SHA |
|---|---|---|---|---|
| `sources/commerce-hub` | `asrp.commerce-hub` | проектные документы commerce-кластера (Body Food System) | `none` | `da1a50a247` |
| `sources/courses-hub` | `asrp.courses-hub` | 15 course-репо школы Arcanum12th (вложенные субмодули `courses/`) | `none` | `b6dc01a06a` |
| `sources/ecosystem-map` | `ASRP_ecosystem_marketing` | граф экосистемы (kumu), whitepaper, MONEY_FLOW, маркетинговая карта — исходник seed | `checkout` | `63d1f1c48b` |
| `sources/knowledge/arcanum12th-documents` | `arcanum12th-documents` | статьи/документы Arcanum12th (EN/RU, по темам) | `none` | `0d6b219aef` |
| `sources/knowledge/av-archive` | `asrp.av-archive` | ⬜ стаб: только README-спецификация аудио/видео-архива | `none` | `19f641ac43` |
| `sources/knowledge/books` | `asrp.books` | ⬜ стаб: только README-спецификация книг | `none` | `122fc72a34` |
| `sources/knowledge/brand` | `asrp.brand` | бренд-система: логотипы, токены, brand-system.md | `none` | `79a2378d56` |
| `sources/knowledge/media-documents` | `asrp.media-documents` | редакционные материалы ASRP.media (EN/RU, по темам) | `none` | `5b611654e5` |
| `sources/knowledge/presentations` | `presentations` | деки ASRP (master / research / investor), исходники и планы | `none` | `e36377a2a8` |
| `sources/legal/contracts/asrp` | `asrp.contracts` | 🔒 договоры и сделки (HFAS): deals/, templates/, schemes/ — PII контрагентов НЕ выписывать | `none` | `5802e284e0` |
| `sources/legal/corporate` | `asrp.corporate-records` | корпоративные записи: 3 юрлица, 4 US Copyright, лицензии, ROR, снимки реестров | `none` | `9d1582dedf` |
| `sources/legal/data-dumps/education-backup` | `arcanum12th.education-backup` | 🔒 дамп БД Arcanum 12 Academy — содержит PII студентов, НЕ цитировать | `none` | `c97ebd6107` |
| `sources/legal/grants` | `asrp.grants` | ⬜ стаб: только README-спецификация грантов | `none` | `a5af738552` |
| `sources/legal/patents-hub` | `asrp.patents-hub` | патентный портфель: снимок кабинета Kazpatent, Atlant (вложенный субмодуль) | `none` | `6bb06cb6a1` |
| `sources/partnerships-hub` | `asrp.partnerships-hub` | партнёрские репо-доки (OSNOVA, Wirebee — вложенные субмодули) | `none` | `3ac8f79e5e` |
| `sources/press` | `asrp.press` | упоминания в прессе: 29 записей (`press-mentions/`, index.json) | `none` | `d04c7be692` |
| `sources/research-hub` | `asrp.research-hub` | реестр публикаций (DOI), 14 study-репо (`studies/`), PDF-отчёты (`reports/`), журнал | `none` | `c3085f0d12` |
| `sources/website-content/arcanum12th` | `arcanum12th-website-content` | извлечённый контент сайта arcanum12th (каталог курсов, страницы) | `none` | `6fe9639395` |
| `sources/website-content/media` | `asrp.media-website-content` | извлечённый контент сайта asrp.media | `none` | `812179e8c7` |
| `sources/website-content/science` | `asrp.science-website-content` | ⬜ стаб: сайт asrp.science (контент не извлечён) | `none` | `1c22ecd375` |
| `sources/website-content/tech` | `asrp.tech-website-content` | извлечённый контент asrp.tech: team, patents, collaborations, chronology, projects | `none` | `8ff85869b3` |

_Всего субмодулей: 21._

