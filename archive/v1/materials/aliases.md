---
title: "Aliases Registry"
title_ru: "Реестр алиасов сущностей"
type: moc
lang: en
status: verified
updated: 2026-11-19
---

# materials/aliases.md — как сущности называются в источниках

- **Что здесь:** словарь «сущность → все её написания в текстах источников» (EN/RU, транслитерации, аббревиатуры, имена репо, ID).
- **Ключ:** slug entity-страницы (`maps/entities/<slug>.md`); одна строка = одна сущность.
- **Первичный источник:** написания сверены grep-ом по корпусу харвеста: `sources/research-hub` · `sources/ecosystem-map` · `sources/website-content` · `sources/press` · `sources/knowledge/media-documents` · `sources/knowledge/arcanum12th-documents` (договоры и дампы БД не читаются — `memory-policy.md`).
- **Связанные реестры:** [glossary.md](glossary.md) (значения терминов) · [identifiers.md](identifiers.md) (ID/DOI) · [evidence-map.md](evidence-map.md) и [relations-ledger.md](relations-ledger.md) (генерируются из этого файла — не редактировать) · [chronology.md](chronology.md) · [channels.md](channels.md) · [partnerships-registry.md](partnerships-registry.md) · [claims-ledger.md](claims-ledger.md).

Словарь «slug → написания в текстах» (EN/RU, транслитерации, аббревиатуры). Две задачи:
1. **Поиск:** прежде чем грепать источники по сущности — возьми отсюда все её написания.
2. **Обучение связей:** вход для `scripts/link-harvest.py`, который по этим алиасам строит
   `materials/evidence-map.md` (сущность → документы-источники) и кандидатов в новые связи.

Правила: алиасы разделены `;`. Алиас из ≤5 заглавных латинских букв/цифр (GFS, GMS, QRL…) ищется
с учётом регистра и как отдельное слово; остальные — без учёта регистра. Не добавляй сюда алиасы,
совпадающие с обычными словами. Новая сущность → добавь строку; найдено новое написание → допиши.
Сущности без строки (каналы, плейсхолдеры) в харвесте не участвуют.

| slug | aliases |
|---|---|
| arcanum12th-education | Arcanum12th.education; arcanum12th.education; Arcanum 12 Academy; 12thArcanum; Arcanum12th |
| arcanum12th-bot | Arcanum12th_BOT; Arcanum12th bot; Telegram-бот Arcanum; dream journal bot; Arcanum12thBot |
| asrp-art | ASRP.art; ASRP Art; Axionetic Sensing Reactions Platform; SPR-сертифик |
| asrp-dance | ASRP.dance |
| asrp-drift | ASRP.drift; PlayOne; ASRP Drift; ASRP_Drift_Study |
| asrp-exchange | ASRP.exchange; ASRP Market; ASRP Exchange |
| asrp-fashion | ASRP.fashion; ASRP Fashion |
| asrp-media | ASRP.media; asrp.media |
| asrp-science | ASRP.science; asrp.science; ASRP Science |
| asrp-shop | ASRPshop; ASRP shop |
| asrp-tech | asrp.tech |
| asrp-llc-florida | Advanced Scientific Research Projects LLC; ASRP LLC; L17000209665; АСРП ООО |
| asrp-too-pnir-kazakhstan | ТОО ПНИР; TOO PNIR; ASRP ТОО; ***REMOVED***; Передовые научно-исследовательские разработки |
| asrp-uk-entity | ADVANCED SCIENTIFIC RESEARCH PROJECTS LTD; 11022831 |
| body-food-system | Body Food System; BFS; TXu002116250; питание по генетическому коду; alimentation based on genetic code; Система Питания Тела |
| daat-crystal | DAAT Crystal; DAAT crystal; DAAT-кристалл; кристалл DAAT; кристаллы DAAT; DAAT |
| hyperbolic-daat-crystal | Hyperbolic_Field_DAAT_Crystal_Study; DAAT Crystal Study |
| gfs | Global Forecasting System; Global Foresight System; Глобальная система прогнозирования; GFS; Глобальной системы прогнозирования; Global_Forecasting_System_Study |
| gms | Global Mental System; Глобальная ментальная система; GMS; Глобальной ментальной систем; Global_Mental_System_Study |
| inspira-x | Inspira-X; Inspira X; Инспира-Х; пневмограф; Inspira-X_Study |
| kapusta-money | Kapusta.money; Kapusta; Капуста |
| stock-asrp | stock.asrp; Mental Objects database; база ментальных объектов |
| uap-reverse-engineering | UAP_Reverse_Engineering_Study; UAP reverse engineering; UAP Reverse Engineering; реверс-инжиниринг UAP |
| hyperbolic-agricultural | Hyperbolic_Field_Agricultural_Study; HFAS; Hyperbolic Field Agricultural |
| hyperbolic-blood-plasma | Hyperbolic_Field_BloodPlasma_Study; blood plasma; плазма крови; плазмы крови |
| hyperbolic-saccharomyces | Hyperbolic_Field_Yeast_Study; Saccharomyces; дрожж; Hyperbolic_Field_SaccharomycesCerevisiae_Study |
| hyperbolic-plants | Hyperbolic Field Plants Study |
| hyperbolic-fish-caviar | Hyperbolic Field Fish Caviar Study; fish caviar |
| fbhfs-patent | FBHFS; Fractal Biomedical Hyperbolic Field System; 2025/1095.1; Фрактальная биомедицинская система гиперболических полей; Kazpatent_Fractal_Biomedical_System_Patent |
| gfs-patent | 2025/1096.1; KZ 412106; Kazpatent_Global_Forecasting_System_Patent |
| biophotonic-patent | Biophotonic Neurodiagnostic; 2025/1097.1; Биофотонная; Kazpatent_Biophotonic_Neurodiagnostic_System_Patent |
| axionetic-patent | Axionetic; 2025/0592.1; 2026/000010; PCT 412362; Аксионетическ; Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent |
| drift-patent | KZ 413554; 2026/0347.1; Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent |
| inspira-x-patent | 2025/0914.1; 399693; Kazpatent_Inspira-X_Respiratory_Analysis_Patent |
| body-food-patent | TXu002116250; Kazpatent_Body_Food_System_Patent |
| gms-patent | GMS patent; патент GMS |
| banchenko-technology-patent | Banchenko-Technology Set |
| pub-banchenko-market | Banchenko-Market; Banchenko Market; 10.55186/2413046X_2023_8_8_414; рынок Банченко; Банченко-Маркет; banchenko-market-nft-funding |
| pub-bci-neural-review | BCI Systems and Neural Interfaces; Technological Review of BCI; BCI Systems & Neural Interfaces; bci-systems-and-neural-interfaces-review |
| pub-dream-synchronisation | Dream Synchronization; dream-synchronisation; синхронизации сновидений; синхронизация сновидений; 10.33140/IIMJ.02.01.06; osf.io/mgpxn; banchenko-dream-synchronization |
| pub-forecasting-banchenko-technology | Banchenko-Technology; Banchenko Technology; 10.33425/2690-8077.1119; Банченко-технолог; forecasting-banchenko-technology |
| pub-gms-gfs-whitepaper | 10.33140/JIBF.03.01.03; Technological Transformations; gms-gfs-architectural-whitepaper |
| pub-grivtsova-stress | 10.58372/2835-6276.1206; stress diagnostics; grivtsova-stress-diagnostics; Диагностика стресса по методу Гривцовой |
| pub-inspira-x-validation | 10.66082/asrp-2026-001; Clinical Validation of Inspira-X |
| pub-lucid-dreaming-induction | 10.15761/JBN.1000134; Lucid dreaming induction; Индукция осознанных сновидений; banchenko-lucid-dreaming-induction |
| denis-banchenko | Banchenko; Банченко |
| mykhailo-kapustin | Kapustin; Капустин |
| valeria-ovseannicova | Ovseannicova; Ovsyannikova; Ovsyannicova; Ovseannikova; Овсянникова; Овсянниковой |
| vlada-bilovodenko | Bilovodenko; Биловоденко |
| ivan-savelev | Ivan V. Savelev; Ivan Savelev; Иван Савельев; Савельев Иван; Ivan Saveliev; Ivan Savelyev; Savelyev Ivan; Ivan Viktorovich Savelyev; Ивана Савельева |
| alireza-sepehri | Sepehri; Сепехри |
| irina-grivtsova | Grivtsova; Гривцова; Гривцовой |
| kyryl-zmiienko | Zmiienko; Змиенко |
| andrii-kryliuk | Kryliuk; Крылюк |
| aleksandr-gromyko | Gromyko; Громыко |
| tatyana-burilova | Burilova; Бурилова; Буриловой |
| lev-shishkin | Shishkin; Шишкин |
| olena-mutsalkhanova-yushchenko | Mutsalkhanova; Муцалханова |
| alexander-ovsyannikov | Alexander Ovsyannikov; Александр Овсянников |
| garry-nolan | Garry Nolan; Nolan Lab; Гарри Нолан; Dr. Nolan |
| bob-lazar | Bob Lazar; Боб Лазар; Боба Лазара; Бобом Лазаром |
| vadim-chernobrov | Chernobrov; Чернобров; Kosmopoisk; Космопоиск |
| robert-cardillo | Cardillo; Кардилло |
| cortical-labs | Cortical Labs; DishBrain |
| darpa | DARPA |
| nci-nih | NCI SBIR; National Cancer Institute; 75N91025R00005 |
| michael-j-fox-foundation | Michael J. Fox Foundation; MJFF |
| nswc-ihd | NSWC IHD; Indian Head; NAVSEA; Naval Surface Warfare Center |
| stanford-university | Stanford; Стэнфорд |
| jinr-dubna | JINR; Дубна; ОИЯИ; Dubna; Joint Institute for Nuclear Research |
| us-doe-lanl | Los Alamos; LANL; Лос-Аламос |
| kazpatent | Kazpatent; Казпатент |
| uspto-copyright-office | U.S. Copyright Office; US Copyright; Бюро по авторским правам США |
| osf | Open Science Framework; osf.io |
| tesla-inc | Tesla Business Program; Tesla for Business |
| boeing | Boeing |
| koniku | Koniku |
| neurable | Neurable |
| paradromics | Paradromics |
| saatchi | Saatchi |
| quantum-resistant-ledger | Quantum Resistant Ledger; quantum-resistant ledger; QRL; квантово-устойчив |
| three-dimensional-time | Three-Dimensional Time; three-dimensional time; трёхмерное время; Kletetschka; 3D-Time |
| temporal-desynchronization | temporal desynchronization; temporal desynchronisation; темпоральная десинхронизация; временная десинхронизация |
| channel-19-21-taxonomy | Channel-19; Channel-21; CH17; CH19; CH21; Channel 19; Channel 21 |
| hyperbolic-dispersion-cancer | Hyperbolic Dispersion |
| theta-hackathon-berlin | Theta EuroCon; Theta Network; Theta hackathon |
| astanahub-digital-bridge-2025 | AstanaHub; Digital Bridge |
| researchgate-lab | researchgate.net/lab |
| uap-course-agent-team | uap-reverse-engineering-course |
| banchenko-algorithm | Banchenko Algorithm; алгоритм Банченко; Алгоритм Банченко; Banchenko Extended Algorithm |
| mnemonic-dream-synchronization | Mnemonic Dream Synchronization Method; Mnemonic Dream Synchronization; Mnemonic Synchronization; мнемонической синхронизации |
| kapustin-markers-algorithm | Kapustin Markers Algorithm; AI Dream Matching Model; Kapustin's AI Dream Matching Model; Dream Match Search; Kapustin Dream Match Search AI Model; Kapustin-Banchenko algorithm |
| blokhin-dreaming-cell | Blokhin's Dreaming Cell Concept; Dreaming Cell; Dream Honeycombs; Blokhin Dream Network; Blokhin Cell; ячейк Блохина; клетки Блохина |
| ilya-blokhin | Ilya Blokhin; Ilya S. Blokhin; Ilya Sergeevich Blokhin; Илья Блохин; Блохин |
| mental-object | Mental Object; Mental Objects; ментальный объект; ментальных объектов |
| spr-sensing-platform | Sensing Platform of Reactions; SPR — Sensing Platform of Reactions; SPR |
| hyperbolic-field-theory | Hyperbolic field (H-field; H-field theory; H-field; H-поле; гиперболического поля; гиперболических полей; hyperbolic fields; Pavlov–Kokarev |
| hyperbolic-field-platform | Hyperbolic_Field_Platform_Study; Hyperbolic Field Platform Study; Hyperbolic Field Platform |
| hyperbolic-emitter-programs | Hyperbolic_Field_Emitter_Programs; Hyperbolic Field Emitter Programs; Emitter Programs |
| qtdsa | QTDSA; Quantum-Grade Time Deviation Sensor Array; Quantum Time Deviation Sensor Array (прежний заголовок README до 2026-07); qtdsa-quantum-time-deviation-sensor-array (прежнее планируемое имя репо) |
| banchenko-dream-research | Banchenko_Dream_Research_Study; Banchenko Dream Research Study; Banchenko Dream Research |
| grivtsova-method | Grivtsova stress diagnosis and correction method; Grivtsova method; alpha neurotraining; Grivtsova stress diagnostics; методик Гривцовой; метод Гривцовой |
| strategy-medical-center | Stress Relief Center "Strategy"; Stress Relief Center «Strategy»; Medical Center "Strategy"; Medical Center «Strategy»; Strategy International Research Center; центр «Стратегия»; Центр «Стратегия» |
| association-of-sleep-research-projects | Association of Sleep Research Projects; Association Sleep Research Projects; Association of Research Projects in Consciousness and Sleep |
| neiry | Neiry; Neiry/Waverox |
| rebis | Rebis; Hermes interface; Hermes (Rebis) |
| ihna-ras | IHNA RAS; Institute of Higher Nervous Activity; ИВНД РАН; Institute of Higher Nervous Activity and Neurophysiology RAS |
| dna-resonance-research-foundation | DNA Resonance Research Foundation |
| woolf-university | Woolf University |
| osnova-gmbh | OSNOVA GmbH; OSNOVA |
| pub-reincarnation | Reincarnation as an Object of Interdisciplinary Research; 10.66082/asrp-2026-002 |
| pub-chrono-regulatory | Chrono-regulatory effects of the hyperbolic field; 10.66082/asrp-2026-003; Chrono-Regulatory |
| pub-banchenko-business-model | Banchenko Business Model; osf.io/3k7tn |
| channel-17 | Channel 17 (The Star); Channel 17; CH17; CHANNEL_17; канал 17 |
| gfs-code-repositories | gfs-model; gfs-api; gfs-website; gfs-mcp; gfs-infrastructure |
| asrpart-exp-001 | ASRPART-EXP-001 |
| kz-media-license | KZ20VPY00087939; Media License No. KZ20VPY00087939; медиа-лицензия |
| traktor-camp-6 | Traktor CAMP 6; Traktor CAMP |
| gitex-ai-central-asia-2026 | GITEX AI Central Asia & Caucasus; GITEX AI Central Asia |
| uap-proof-of-concept-berlin-2026 | Proof of Concept for a New Class of Energy and Propulsion Technologies; UAP Proof of Concept |
| asrp-trademark-kz-94456 | certificate No. 94456; свидетельство № 94456; товарный знак ASRP |
| banchenko-tarot-copyright | TXu 2-122-428; TXu 2–122–428; TXu002122428 |
