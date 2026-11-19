---
title: "Relations Ledger"
title_ru: "Реестр связей из источников"
type: moc
lang: en
source: "materials/harvest/BRIEF.md"
status: draft
updated: 2026-11-19
---

# materials/relations-ledger.md — связи сущностей, найденные в документах

> Сгенерировано `scripts/apply-harvest.py` из `materials/harvest/*.json`. НЕ редактировать руками.

Каждая строка = «документ-источник утверждает связь A → B». Это **заявленное в документе**, не подтверждённый факт: маркетинговые тексты и пресса говорят о планах как о сделанном. Проверяемые факты — `materials/identifiers.md`; статус заявлений — `materials/claims-ledger.md`. `status: draft` — связи не прошли аппрув владельца как канон.

Всего связей: 1047 · корпусов: 21 · кандидатов в новые сущности: 144.

## Связи

| A | отношение | B | источник (path:line / pdf:pN) | корпус |
|---|---|---|---|---|
| [[aleksandr-gromyko]] | role | Lead Backend Developer | `sources/website-content/tech/pages/team/content.en.md:42` | ecosystem-web |
| [[alexander-ovsyannikov]] | hardware engineer (emitter excitation) for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:291` | studies-hyperbolic-core |
| [[alexander-ovsyannikov]] | hardware engineer for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:481` | studies-hyperbolic-core |
| [[alexander-ovsyannikov]] | head hardware engineer for | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:265` | studies-hyperbolic-applied |
| [[alexander-ovsyannikov]] | lead patron in | [[patrons]] | `sources/ecosystem-map/README.md:628` | ecosystem-web |
| [[alexander-ovsyannikov]] | lead patron of | [[patrons]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:22` | ecosystem-web |
| [[alexander-ovsyannikov]] | Principal Philanthropist in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:17` | ecosystem-web |
| [[alireza-sepehri]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[alireza-sepehri]] | role | CPO (Chief Physics Officer) | `sources/ecosystem-map/whitepaper/README.md:77` | ecosystem-web |
| [[andrii-kryliuk]] | role | Lead Front-End Developer | `sources/website-content/tech/pages/team/content.en.md:32` | ecosystem-web |
| [[arcanum12th-bot]] | is described as supplying dream diary and biosensors to | [[gfs]] | `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/MASTER_pipeline.md:14` | studies-gfs-gms-dreams |
| [[arcanum12th-bot]] | is described as feeding dreams and biosensor data to | [[gms]] | `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:75` | studies-gfs-gms-dreams |
| [[arcanum12th-bot]] | has founding method | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:23` | studies-gfs-gms-dreams |
| [[arcanum12th-bot]] | gives access to courses of | [[arcanum12th-education]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:82` | ecosystem-web |
| [[arcanum12th-bot]] | supplies dream and biosensor data to | [[gfs]] | `sources/ecosystem-map/README.md:123` | ecosystem-web |
| [[arcanum12th-bot]] | based on research of | [[denis-banchenko]] | `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69` | media-documents |
| [[arcanum12th-bot]] | functions as | dream journal with dream-similarity statistics | `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69` | media-documents |
| [[arcanum12th-bot]] | compares dreams across users | dream symbol statistics | `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/content.en.md:10` | media-documents |
| [[arcanum12th-bot]] | developed from study of | [[pub-lucid-dreaming-induction]] | `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/content.en.md:1` | media-documents |
| [[arcanum12th-education]] | is described as source of raw bio-data feeding | [[gfs]] | `sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:36` | studies-gfs-gms-dreams |
| [[arcanum12th-education]] | is described as feeding bio-data to | [[gms]] | `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:76` | studies-gfs-gms-dreams |
| [[arcanum12th-education]] | Lucid Dreams course card does not mention protocol of | [[pub-lucid-dreaming-induction]] | `sources/research-hub/studies/banchenko-dream-research/analysis/ecosystem-relations.md:49` | studies-gfs-gms-dreams |
| [[arcanum12th-education]] | hosted yeast lab study cohort for | [[hyperbolic-saccharomyces]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:67` | studies-inspira-drift-journal |
| [[arcanum12th-education]] | Breathing Practices course NOT related to | [[inspira-x]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:190` | studies-inspira-drift-journal |
| [[arcanum12th-education]] | candidate training partner for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/ARCANUM12TH_EXPERT_TRAINING.md:7` | studies-axionetic-art |
| [[arcanum12th-education]] | hosts course | embedded-systems | `sources/courses-hub/courses/embedded-systems/knowledge/research/asrp-ecosystem.md:18` | courses-engineering |
| [[arcanum12th-education]] | was developed by | [[mykhailo-kapustin]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p3` | research-hub |
| [[arcanum12th-education]] | offers course | Course: ai-agents | `sources/website-content/arcanum12th/catalog/ai-agents/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: artifacts | `sources/website-content/arcanum12th/catalog/artifacts/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: body-building | `sources/website-content/arcanum12th/catalog/body-building/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: breathing-practices | `sources/website-content/arcanum12th/catalog/breathing-practices/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: communication-protocols-telemetry | `sources/website-content/arcanum12th/catalog/communication-protocols-telemetry/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: embedded-systems-programming | `sources/website-content/arcanum12th/catalog/embedded-systems-programming/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: extrasensory | `sources/website-content/arcanum12th/catalog/extrasensory/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: finsler-geometry | `sources/website-content/arcanum12th/catalog/finsler-geometry/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: lucid-dreams | `sources/website-content/arcanum12th/catalog/lucid-dreams/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: microelectronics | `sources/website-content/arcanum12th/catalog/microelectronics/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: robotics | `sources/website-content/arcanum12th/catalog/robotics/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: rtos-embedded-os | `sources/website-content/arcanum12th/catalog/rtos-embedded-os/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: security-ssh-debugging | `sources/website-content/arcanum12th/catalog/security-ssh-debugging/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | offers course | Course: tarot | `sources/website-content/arcanum12th/catalog/tarot/card.en.md:1` | ecosystem-web |
| [[arcanum12th-education]] | footer links | [[arcanum12th-bot]] | `sources/website-content/arcanum12th/pages/about/content.en.md:83` | ecosystem-web |
| [[arcanum12th-education]] | uses artwork credited to | [[asrp-art]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:26` | ecosystem-web |
| [[arcanum12th-education]] | cross-promotes ecosystem incl. | [[asrp-dance]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:63` | ecosystem-web |
| [[arcanum12th-education]] | copyright held by | [[asrp-llc-florida]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:116` | ecosystem-web |
| [[arcanum12th-education]] | landing cross-promotes with unverified counters | [[asrp-media]] | `sources/website-content/arcanum12th/migration-skipped.md:63` | ecosystem-web |
| [[arcanum12th-education]] | cross-promotes | [[asrp-media]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:99` | ecosystem-web |
| [[arcanum12th-education]] | cross-promotes ecosystem incl. | [[asrp-science]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:60` | ecosystem-web |
| [[arcanum12th-education]] | personalises programs with data also used by | [[body-food-system]] | `sources/website-content/arcanum12th/pages/about/content.en.md:59` | ecosystem-web |
| [[arcanum12th-education]] | cross-promo banner sells | [[daat-crystal]] | `sources/ecosystem-map/README.md:433` | ecosystem-web |
| [[arcanum12th-education]] | collects raw biological data from students for analytics layer of | [[gfs]] | `sources/ecosystem-map/README.md:102` | ecosystem-web |
| [[arcanum12th-education]] | uses technologies | neurointerfaces, VR, neurotraining, genetic analysis, biometric data | `sources/website-content/arcanum12th/pages/about/content.en.md:25` | ecosystem-web |
| [[arcanum12th-education]] | hosts course on | Google ADK LLM agents | `sources/knowledge/arcanum12th-documents/documents/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/content.en.md:83` | arcanum-docs-2 |
| [[asrp-art]] | certifies ASC art objects for | [[asrp-exchange]] | `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:57` | studies-gfs-gms-dreams |
| [[asrp-art]] | objectifies SPR-certified states as Mental Objects into | [[gms]] | `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:77` | studies-gfs-gms-dreams |
| [[asrp-art]] | uses KAPUSTA as optional anchoring (not live) | [[kapusta-money]] | `sources/research-hub/studies/axionetic-art/README.md:59` | studies-axionetic-art |
| [[asrp-art]] | lists Neiry Headband/Headphones Pro as 'Native' devices | [[neiry]] | `sources/research-hub/studies/axionetic-art/TECHNICAL_SPECIFICATION.md:191` | studies-axionetic-art |
| [[asrp-art]] | must cite as economic foundation | [[pub-banchenko-market]] | `sources/research-hub/studies/axionetic-art/docs/scientific-references/SCIENTIFIC_REFERENCES_DATABASE.md:317` | studies-axionetic-art |
| [[asrp-art]] | must cite as device standards | [[pub-bci-neural-review]] | `sources/research-hub/studies/axionetic-art/docs/scientific-references/SCIENTIFIC_REFERENCES_DATABASE.md:319` | studies-axionetic-art |
| [[asrp-art]] | must cite as technical architecture | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/studies/axionetic-art/docs/scientific-references/SCIENTIFIC_REFERENCES_DATABASE.md:318` | studies-axionetic-art |
| [[asrp-art]] | must cite as induction methodology | [[pub-lucid-dreaming-induction]] | `sources/research-hub/studies/axionetic-art/docs/scientific-references/SCIENTIFIC_REFERENCES_DATABASE.md:320` | studies-axionetic-art |
| [[asrp-art]] | listing-integration target (plan) | [[saatchi]] | `sources/research-hub/studies/axionetic-art/TECHNICAL_SPECIFICATION.md:224` | studies-axionetic-art |
| [[asrp-art]] | strategic purpose: exchange bridge with UAP/extraterrestrial representatives (legacy) | [[uap-reverse-engineering]] | `sources/research-hub/studies/axionetic-art/TECHNICAL_SPECIFICATION.md:50` | studies-axionetic-art |
| [[asrp-art]] | has study repo | Axionetic_Sensing_Reactions_Platform_in_Art | `sources/research-hub/.gitmodules:18` | research-hub |
| [[asrp-art]] | own domain dead; lives as project page on | [[asrp-tech]] | `sources/website-content/tech/README.md:82` | ecosystem-web |
| [[asrp-art]] | cites as proof patent | [[axionetic-patent]] | `sources/ecosystem-map/README.md:380` | ecosystem-web |
| [[asrp-art]] | SPR works tokenised as Mental Objects in | [[gms]] | `sources/ecosystem-map/whitepaper/README.md:174` | ecosystem-web |
| [[asrp-art]] | aims to create market for dream-born artworks | [[banchenko-algorithm]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:17` | media-documents |
| [[asrp-art]] | claimed to become financial foundation via | [[hyperbolic-field-theory]] | `sources/knowledge/media-documents/documents/ot-temnoj-storony-sily-k-svetu-znaniy-novogo-vremeni-intervyu-s-denisom-banchenko/content.en.md:284` | media-documents |
| [[asrp-art]] | claimed to underpin | interstellar economy integration | `sources/knowledge/media-documents/documents/ot-temnoj-storony-sily-k-svetu-znaniy-novogo-vremeni-intervyu-s-denisom-banchenko/content.en.md:280` | media-documents |
| [[asrp-art]] | positions artwork as carrier of | mental states | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:5` | media-documents |
| [[asrp-art]] | measures viewer impact with | [[neiry]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:35` | media-documents |
| [[asrp-art]] | linked to publication | [[pub-gms-gfs-whitepaper]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:19` | media-documents |
| [[asrp-art]] | plans release of quantum-resistant blockchain currency before NFT platform | [[quantum-resistant-ledger]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:121` | media-documents |
| [[asrp-art]] | team recruited painter-dreamer | [[valeria-ovseannicova]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:7` | media-documents |
| [[asrp-dance]] | connected to | [[asrp-drift]] | `sources/ecosystem-map/README.md:450` | ecosystem-web |
| [[asrp-drift]] | is described as core platform unifying | [[inspira-x]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:287` | patents |
| [[asrp-drift]] | claims to feed subsystem | [[asrp-art]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:125` | studies-inspira-drift-journal |
| [[asrp-drift]] | claims to feed subsystem | [[biophotonic-patent]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:123` | studies-inspira-drift-journal |
| [[asrp-drift]] | claims to feed subsystem | [[fbhfs-patent]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:122` | studies-inspira-drift-journal |
| [[asrp-drift]] | claims to feed subsystem | [[gfs]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:124` | studies-inspira-drift-journal |
| [[asrp-drift]] | claims three-way shared layer with (uncorroborated) | [[gfs]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:85` | studies-inspira-drift-journal |
| [[asrp-drift]] | feeds (asserted one-directionally) | [[gfs]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:194` | studies-inspira-drift-journal |
| [[asrp-drift]] | uses as AI Prediction layer | [[kapustin-markers-algorithm]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:51` | studies-inspira-drift-journal |
| [[asrp-drift]] | targets as Phase-4 partner | [[neurable]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:133` | studies-inspira-drift-journal |
| [[asrp-drift]] | targets as Phase-4 partner | [[paradromics]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:135` | studies-inspira-drift-journal |
| [[asrp-drift]] | borrows dream-sync method from | [[pub-dream-synchronisation]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:50` | studies-inspira-drift-journal |
| [[asrp-drift]] | borrows alpha-rhythm stress method from | [[pub-grivtsova-stress]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:49` | studies-inspira-drift-journal |
| [[asrp-drift]] | planned cohort layer for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/ASRP_DRIFT_INTEGRATION.md:9` | studies-axionetic-art |
| [[asrp-drift]] | has study repo | [[asrp-drift]] | `sources/research-hub/.gitmodules:41` | research-hub |
| [[asrp-drift]] | status | Development | `sources/website-content/tech/pages/researches/content.en.md:12` | ecosystem-web |
| [[asrp-drift]] | cites as proof patent | [[drift-patent]] | `sources/ecosystem-map/README.md:409` | ecosystem-web |
| [[asrp-exchange]] | has no published | API or code | `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:70` | studies-gfs-gms-dreams |
| [[asrp-exchange]] | is product layer of | [[gms]] | `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:60` | studies-gfs-gms-dreams |
| [[asrp-exchange]] | settles in | [[kapusta-money]] | `sources/research-hub/studies/gms/analysis/asrp-exchange-product.md:56` | studies-gfs-gms-dreams |
| [[asrp-exchange]] | requests filtering of mental structures from | [[gms]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p15` | research-hub |
| [[asrp-exchange]] | is depicted transferring rights to mental structures with | [[gms]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/images/figure-5-search-purchase-transfer-diagram/meta.yaml:4` | research-hub |
| [[asrp-exchange]] | exists only as project page on | [[asrp-tech]] | `sources/website-content/tech/README.md:84` | ecosystem-web |
| [[asrp-exchange]] | settled in | [[kapusta-money]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:45` | ecosystem-web |
| [[asrp-exchange]] | is the same product as (alias) | [[stock-asrp]] | `sources/ecosystem-map/README.md:484` | ecosystem-web |
| [[asrp-fashion]] | scientific base via | [[fbhfs-patent]] | `sources/ecosystem-map/README.md:460` | ecosystem-web |
| [[asrp-group-ubo]] | applies to | [[asrp-too-pnir-kazakhstan]] | `sources/ecosystem-map/README.md:288` | ecosystem-web |
| [[asrp-llc-florida]] | receives pre-orders for | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:255` | studies-inspira-drift-journal |
| [[asrp-llc-florida]] | verifiable via | Florida Sunbiz record | `sources/knowledge/presentations/sources/source-map.md:40` | ecosystem-web |
| [[asrp-llc-florida]] | reinstated 2025 after | administrative dissolution | `sources/website-content/tech/pages/transparency/content.en.md:23` | ecosystem-web |
| [[asrp-llc-florida]] | holds | [[body-food-patent]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:64` | ecosystem-web |
| [[asrp-llc-florida]] | operational/commercial entity carrying | [[darpa-baa-access]] | `sources/ecosystem-map/README.md:232` | ecosystem-web |
| [[asrp-llc-florida]] | is | operational and commercial entity | `sources/ecosystem-map/graph/MONEY_FLOW.md:13` | ecosystem-web |
| [[asrp-llc-florida]] | is | operational legal entity of the group since 2017 | `sources/website-content/tech/pages/chronology/content.ru.md:13` | ecosystem-web |
| [[asrp-llc-florida]] | operational/commercial entity carrying | [[tesla-business-program]] | `sources/ecosystem-map/README.md:284` | ecosystem-web |
| [[asrp-llc-florida]] | described as | the US holding company | `sources/website-content/tech/pages/transparency/content.en.md:18` | ecosystem-web |
| [[asrp-media]] | has no embedded content for | embedded-systems | `sources/courses-hub/courses/embedded-systems/knowledge/research/asrp-ecosystem.md:94` | courses-engineering |
| [[asrp-media]] | operates under KZ media licence | Media License KZ20VPY00087939 | `sources/website-content/media/README.md:42` | ecosystem-web |
| [[asrp-media]] | realised revenue type | [[affiliate-commission]] | `sources/ecosystem-map/README.md:442` | ecosystem-web |
| [[asrp-media]] | copyright held by | [[asrp-llc-florida]] | `sources/website-content/media/pages/footer-nav/content.en.md:40` | ecosystem-web |
| [[asrp-media]] | rewards supporters with | [[kapusta-money]] | `sources/website-content/media/pages/landing/content.en.md:41` | ecosystem-web |
| [[asrp-media]] | covers topic | lucid dreaming | `sources/website-content/media/pages/landing/content.en.md:24` | ecosystem-web |
| [[asrp-media]] | covers topic | lucid dreaming, parallel worlds, extraterrestrial civilizations, time travel | `sources/website-content/media/pages/about/content.en.md:22` | ecosystem-web |
| [[asrp-media]] | interviews | Dmitry Pavlov | `sources/knowledge/media-documents/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.en.md:3` | media-documents |
| [[asrp-media]] | promotes | [[arcanum12th-education]] | `sources/knowledge/media-documents/documents/want-to-control-your-dreams-here-are-6-life-hacks-for-achieving-lucid-dreaming/content.en.md:25` | media-documents |
| [[asrp-media]] | frames its interest in dream research as | [[association-of-sleep-research-projects]] | `sources/knowledge/media-documents/documents/anthropology-of-dreams-alexis-karkotis-scientific-research-on-the-mystical-world-of-lucid-dreaming-among-the-ngbe-people/content.en.md:31` | media-documents |
| [[asrp-media]] | investigates | [[bob-lazar]] | `sources/knowledge/media-documents/documents/dubna-against-or-together-with-area-s4-eg-g-and-its-successors-as-one-of-the-elements-of-the-global-project-on-reverse-e/content.en.md:5` | media-documents |
| [[asrp-media]] | asks about combining with | lucid dream induction | `sources/knowledge/media-documents/documents/stress-kills-how-to-bring-the-brain-back-to-normal-life/content.en.md:194` | media-documents |
| [[asrp-media]] | covers | [[theta-hackathon-berlin]] | `sources/knowledge/media-documents/documents/innovating-at-blockjam-2025-an-interview-with-chang-cao/content.en.md:3` | media-documents |
| [[asrp-science]] | mirror mounted as submodule in | asrp.research-hub | `sources/research-hub/journal/documents/metadata.yaml:81` | studies-inspira-drift-journal |
| [[asrp-science]] | published as Issue No. 3 | [[pub-chrono-regulatory]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:141` | studies-inspira-drift-journal |
| [[asrp-science]] | self-publishes | [[pub-inspira-x-validation]] | `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:17` | studies-inspira-drift-journal |
| [[asrp-science]] | published (Issue 1, Article 1) | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/inspira-x/metadata.yaml:6` | studies-inspira-drift-journal |
| [[asrp-science]] | has published catalog of 3 DOI articles incl. | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/README.md:30` | studies-inspira-drift-journal |
| [[asrp-science]] | published | [[pub-reincarnation]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/metadata.yaml:2` | studies-inspira-drift-journal |
| [[asrp-science]] | is ASRP's own Crossref publisher with DOI prefix | 10.66082 | `sources/research-hub/README.md:68` | research-hub |
| [[asrp-science]] | publishes Stream 3 articles under DOI prefix | 10.66082 | `sources/research-hub/CLAUDE.md:12` | research-hub |
| [[asrp-science]] | has journal mirror repo | asrp.science-documents | `sources/research-hub/.gitmodules:47` | research-hub |
| [[asrp-science]] | distributes research together with | [[asrp-media]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:149` | ecosystem-web |
| [[asrp-science]] | cross-promo banner sells | [[inspira-x]] | `sources/ecosystem-map/README.md:432` | ecosystem-web |
| [[asrp-science]] | uses Docling to ingest papers | Docling | `sources/knowledge/arcanum12th-documents/documents/docling-in-working-with-texts-languages-and-knowledge/content.en.md:5` | arcanum-docs-1 |
| [[asrp-science]] | develops | biological time modulation via hyperbolic fields | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:12` | arcanum-docs-2 |
| [[asrp-shop]] | own domain not serving (TLS error) | [[asrp-tech]] | `sources/website-content/tech/README.md:83` | ecosystem-web |
| [[asrp-shop]] | planned storefront for | [[daat-crystal]] | `sources/ecosystem-map/README.md:153` | ecosystem-web |
| [[asrp-tech]] | lists project | [[asrp-science]] | `sources/website-content/tech/pages/projects/content.en.md:17` | ecosystem-web |
| [[asrp-tech]] | lists project | [[gfs]] | `sources/website-content/tech/pages/projects/content.en.md:7` | ecosystem-web |
| [[asrp-tech]] | lists project | [[gms]] | `sources/website-content/tech/pages/projects/content.en.md:8` | ecosystem-web |
| [[asrp-tech]] | lists project | [[inspira-x]] | `sources/website-content/tech/pages/projects/content.en.md:19` | ecosystem-web |
| [[asrp-tech]] | lists project | [[kapusta-money]] | `sources/website-content/tech/pages/projects/content.en.md:16` | ecosystem-web |
| [[asrp-tech]] | lists project | [[uap-reverse-engineering]] | `sources/website-content/tech/pages/projects/content.en.md:24` | ecosystem-web |
| [[asrp-too-pnir-kazakhstan]] | is correspondence address for | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:142` | patents |
| [[asrp-too-pnir-kazakhstan]] | paid examination fees for | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:219` | patents |
| [[asrp-too-pnir-kazakhstan]] | is correspondence address (not applicant) for | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:116` | patents |
| [[asrp-too-pnir-kazakhstan]] | is correspondence address (not applicant) for | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:98` | patents |
| [[asrp-too-pnir-kazakhstan]] | is correspondence address (not applicant) for | [[gfs-patent]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:59` | patents |
| [[asrp-too-pnir-kazakhstan]] | is correspondence address for | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:66` | patents |
| [[asrp-too-pnir-kazakhstan]] | holder of | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:41` | studies-hyperbolic-core |
| [[asrp-too-pnir-kazakhstan]] | organization behind | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:350` | studies-hyperbolic-applied |
| [[asrp-too-pnir-kazakhstan]] | copyright holder of | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/LICENSE.md:4` | studies-hyperbolic-applied |
| [[asrp-too-pnir-kazakhstan]] | licenses | [[arcanum12th-bot]] | `sources/research-hub/studies/banchenko-dream-research/analysis/data-pipeline-arcanum12th.md:48` | studies-gfs-gms-dreams |
| [[asrp-too-pnir-kazakhstan]] | appears only as correspondence address on | [[gfs-patent]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32` | studies-gfs-gms-dreams |
| [[asrp-too-pnir-kazakhstan]] | holds | [[drift-patent]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:146` | studies-inspira-drift-journal |
| [[asrp-too-pnir-kazakhstan]] | holds and licenses | [[drift-patent]] | `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:22` | studies-inspira-drift-journal |
| [[asrp-too-pnir-kazakhstan]] | rights holder of | [[fbhfs-patent]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:149` | studies-inspira-drift-journal |
| [[asrp-too-pnir-kazakhstan]] | licenses IP of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:251` | studies-inspira-drift-journal |
| [[asrp-too-pnir-kazakhstan]] | holds | [[inspira-x-patent]] | `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:20` | studies-inspira-drift-journal |
| [[asrp-too-pnir-kazakhstan]] | organization behind the project | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/README.md:223` | studies-axionetic-art |
| [[asrp-too-pnir-kazakhstan]] | payer of substantive fees 44,192.96 KZT | [[axionetic-patent]] | `sources/research-hub/studies/axionetic-art/docs/patents/PATENT_TIMELINE.md:53` | studies-axionetic-art |
| [[asrp-too-pnir-kazakhstan]] | patent holder named in | [[uap-reverse-engineering]] | `sources/courses-hub/courses/uap-reverse-engineering/AGENTS.md:24` | courses-science |
| [[asrp-too-pnir-kazakhstan]] | described as | ASRP's Kazakhstan subsidiary | `sources/website-content/tech/pages/transparency/content.en.md:9` | ecosystem-web |
| [[asrp-too-pnir-kazakhstan]] | identified by | BIN ***REMOVED*** | `sources/knowledge/presentations/sources/source-map.md:41` | ecosystem-web |
| [[asrp-too-pnir-kazakhstan]] | is | holder of the ASRP patent portfolio | `sources/website-content/tech/pages/chronology/content.ru.md:27` | ecosystem-web |
| [[asrp-too-pnir-kazakhstan]] | holds patent portfolio filed at | [[kazpatent]] | `sources/ecosystem-map/README.md:284` | ecosystem-web |
| [[asrp-too-pnir-kazakhstan]] | is patent-holding entity for | [[kazpatent]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:14` | ecosystem-web |
| [[asrp-uk-entity]] | described as part of group, status | [[asrp-group-ubo]] | `sources/ecosystem-map/README.md:250` | ecosystem-web |
| [[asrp-uk-entity]] | status per document | reinstatement | `sources/ecosystem-map/graph/MONEY_FLOW.md:15` | ecosystem-web |
| [[asrp-uk-entity]] | status per site | reinstating | `sources/website-content/tech/pages/chronology/content.ru.md:134` | ecosystem-web |
| [[asrp-uk-entity]] | developed concept in 2018 | [[body-food-system]] | `sources/press/press-mentions/alimentation-based-on-genetic-code/article.en.md:21` | press |
| [[asrpart-exp-001]] | is draft protocol for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/experimental-design/ASRPART-EXP-001.md:7` | studies-axionetic-art |
| [[axionetic-patent]] | has withdrawn predecessor | 2024/0998.1 (internal No. 327274) | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:38` | patents |
| [[axionetic-patent]] | specifies token standards | Ethereum and IPFS | `sources/legal/patents-hub/patents/kazpatent/documents/2026_000010/Формула изобретения _Система анализа и передачи состояний через произведения искусства Овсянниковой-Банченко_.doc:13` | patents |
| [[axionetic-patent]] | claims tokenisation of artworks as | NFT with biometric metadata | `sources/legal/patents-hub/patents/kazpatent/documents/2026_000010/Формула изобретения _Система анализа и передачи состояний через произведения искусства Овсянниковой-Банченко_.doc:4` | patents |
| [[axionetic-patent]] | has international application | PCT/KZ2026/000010 (internal No. 412362) | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:73` | patents |
| [[axionetic-patent]] | covers technology of | [[asrp-art]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:1` | patents |
| [[axionetic-patent]] | national application number is | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:54` | patents |
| [[axionetic-patent]] | claims (single independent claim) | system for objective evaluation of artworks | `sources/legal/patents-hub/patents/kazpatent/documents/2026_000010/Формула изобретения _Система анализа и передачи состояний через произведения искусства Овсянниковой-Банченко_.doc:4` | patents |
| [[axionetic-patent]] | was retitled to | Платформа ноогенетического измерения реакций на искусство | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:151` | patents |
| [[axionetic-patent]] | has unresolved number discrepancy with | [[kazpatent]] | `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:141` | studies-gfs-gms-dreams |
| [[axionetic-patent]] | covers (as application, per repo: KZ 380648 in substantive exam) | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/README.md:83` | studies-axionetic-art |
| [[axionetic-patent]] | is KZ 2025/0592.1 = KZ 380648, substantive exam in progress | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:14` | studies-axionetic-art |
| [[axionetic-patent]] | grounds study | [[asrp-art]] | `sources/research-hub/README.md:391` | research-hub |
| [[axionetic-patent]] | is attached to study | [[asrp-art]] | `sources/research-hub/metadata.yaml:113` | research-hub |
| [[axionetic-patent]] | underpins product | [[asrp-art]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:63` | ecosystem-web |
| [[axionetic-patent]] | covers | [[asrp-art]] | `sources/website-content/tech/pages/patents/content.en.md:32` | ecosystem-web |
| [[banchenko-algorithm]] | is registered as early methodology of | [[arcanum12th-bot]] | `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:90` | studies-gfs-gms-dreams |
| [[banchenko-algorithm]] | is positioned as subject-preparation tool for | equipment-based lucid-dream research | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p8` | research-hub |
| [[banchenko-algorithm]] | includes group synchronization practice later developed as | [[mnemonic-dream-synchronization]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p3` | research-hub |
| [[banchenko-algorithm]] | key step | 10 reality-check actions | `sources/knowledge/media-documents/documents/the-banchenko-algorithm-a-method-for-stimulating-lucid-dreaming-that-has-a-positive-impact-on-health/content.en.md:9` | media-documents |
| [[banchenko-algorithm]] | led by | [[denis-banchenko]] | `sources/knowledge/media-documents/documents/in-the-future-dreams-will-be-prescribed-as-medicine-chinese-scientists-on-the-impact-of-lucid-dreams-on-human-health/content.en.md:23` | media-documents |
| [[banchenko-algorithm]] | includes | dream diary (Arcanum12th) | `sources/knowledge/media-documents/documents/the-banchenko-algorithm-a-method-for-stimulating-lucid-dreaming-that-has-a-positive-impact-on-health/content.en.md:8` | media-documents |
| [[banchenko-algorithm]] | trained participants in | lucid dream stimulation practices | `sources/knowledge/media-documents/documents/in-the-future-dreams-will-be-prescribed-as-medicine-chinese-scientists-on-the-impact-of-lucid-dreams-on-human-health/content.en.md:23` | media-documents |
| [[banchenko-dream-research]] | is the empirical foundation of | [[gfs]] | `sources/research-hub/README.md:225` | research-hub |
| [[banchenko-dream-research]] | is family foundation of | [[gfs]] | `sources/research-hub/metadata.yaml:152` | research-hub |
| [[banchenko-dream-research]] | is the empirical foundation of | [[gms]] | `sources/research-hub/README.md:158` | research-hub |
| [[banchenko-technology-patent]] | has patent connection flag | false (KZ number unconfirmed) | `sources/research-hub/studies/banchenko-dream-research/metadata.yaml:21` | studies-gfs-gms-dreams |
| [[banchenko-technology-patent]] | includes EEG-based audio for | Transfer of transcendental states | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p12` | research-hub |
| [[banchenko-technology-patent]] | underpins product | [[arcanum12th-bot]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:61` | ecosystem-web |
| [[banchenko-technology-patent]] | combines methods of | [[pub-dream-synchronisation]] | `sources/ecosystem-map/whitepaper/README.md:127` | ecosystem-web |
| [[biophotonic-patent]] | asserts correlation with | EEG alpha rhythm | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1097.1/FormulaEEGoptichV1.docx:9` | patents |
| [[biophotonic-patent]] | has embodiment | VR headset module | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1097.1/FormulaEEGoptichV1.docx:12` | patents |
| [[biophotonic-patent]] | is presented as neurodiagnostics module of | [[asrp-drift]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:157` | patents |
| [[biophotonic-patent]] | claims (single independent claim) | passive reading of eye biophoton emission | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1097.1/FormulaEEGoptichV1.docx:3` | patents |
| [[biophotonic-patent]] | is complementary patent to | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:281` | studies-inspira-drift-journal |
| [[biophotonic-patent]] | neurodiagnostic complement to | [[inspira-x]] | `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:40` | studies-inspira-drift-journal |
| [[biophotonic-patent]] | cabinet-corroborated at | [[kazpatent]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:124` | studies-inspira-drift-journal |
| [[biophotonic-patent]] | target (unvalidated) modality of | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/BIOPHOTONIC_NEUROINTERFACE.md:11` | studies-axionetic-art |
| [[biophotonic-patent]] | is connected to | BCI / EEG diagnostics line | `sources/research-hub/README.md:393` | research-hub |
| [[biophotonic-patent]] | grounds | BCI / neural-interface and EEG diagnostics line | `sources/research-hub/metadata.yaml:246` | research-hub |
| [[biophotonic-patent]] | describes | contactless neurodiagnostics | `sources/website-content/tech/pages/patents/content.en.md:40` | ecosystem-web |
| [[biophotonic-patent]] | complements | [[inspira-x]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:62` | ecosystem-web |
| [[bioreactor-algae-cluster]] | applies under protocols of | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:50` | studies-hyperbolic-core |
| [[bob-lazar]] | employer-of-record claim links to | EG&G-Amentum genealogy | `sources/research-hub/studies/uap-reverse-engineering/corporate-economic-analysis/README.md:11` | studies-uap |
| [[bob-lazar]] | narratives tested by | OSINT validation pipeline | `sources/research-hub/studies/uap-reverse-engineering/osint-intelligence-analysis/analysis/uap-application.md:11` | studies-uap |
| [[bob-lazar]] | claims stable | element 115 | `sources/research-hub/studies/uap-reverse-engineering/analysis/cross-archive-synthesis.md:15` | studies-uap |
| [[bob-lazar]] | directionally correct only on existence of | element 115 | `sources/research-hub/studies/uap-reverse-engineering/dubna-element-115-analysis/analysis/lazar-dubna-connection.md:55` | studies-uap |
| [[bob-lazar]] | is canonical narrative of | interstellar category | `sources/research-hub/studies/uap-reverse-engineering/analysis/uap-taxonomy.md:45` | studies-uap |
| [[bob-lazar]] | overlaps conceptually with | [[vadim-chernobrov]] | `sources/research-hub/studies/uap-reverse-engineering/analysis/cross-archive-synthesis.md:29` | studies-uap |
| [[body-food-patent]] | has inventors listed as | [TBD] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:34` | patents |
| [[body-food-patent]] | is presented as nutrition module of | [[asrp-drift]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:160` | patents |
| [[body-food-patent]] | is identified only by copyright number | [[body-food-system]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:29` | patents |
| [[body-food-patent]] | labels copyright registration as patent number | [[body-food-system]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/ISSUE_1_DOCUMENTATION.md:15` | patents |
| [[body-food-patent]] | lists as related repository | [[hyperbolic-agricultural]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:150` | patents |
| [[body-food-patent]] | lists as related repository | [[hyperbolic-blood-plasma]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:149` | patents |
| [[body-food-patent]] | lists as related repository | [[hyperbolic-daat-crystal]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:151` | patents |
| [[body-food-patent]] | covers | [[body-food-system]] | `sources/website-content/tech/pages/patents/content.en.md:16` | ecosystem-web |
| [[body-food-system]] | is described as | personalized nutrition based on genetic code analysis | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:51` | patents |
| [[body-food-system]] | is not supported as concept of | [[gfs]] | `sources/research-hub/studies/banchenko-dream-research/analysis/ecosystem-relations.md:54` | studies-gfs-gms-dreams |
| [[body-food-system]] | project documents stored in | asrp.commerce-hub | `sources/commerce-hub/README.md:14` | ecosystem-web |
| [[body-food-system]] | registered as | [[body-food-patent]] | `sources/ecosystem-map/README.md:140` | ecosystem-web |
| [[body-food-system]] | linked external ID | [[body-food-patent]] | `sources/commerce-hub/documents/body-food-system/README.md:4` | ecosystem-web |
| [[body-food-system]] | target users | individuals, catering venues, producers-suppliers, research institutes/genetic labs | `sources/commerce-hub/documents/body-food-system/README.md:11` | ecosystem-web |
| [[body-food-system]] | monetised by | subscription | `sources/commerce-hub/documents/body-food-system/README.md:11` | ecosystem-web |
| [[body-food-system]] | registered in | [[body-food-patent]] | `sources/press/press-mentions/alimentation-based-on-genetic-code/article.en.md:21` | press |
| [[channel-19-21-taxonomy]] | defines sample groups of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:393` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | assigns time acceleration to channel 19 in | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:15` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | assigns time deceleration to channel 21 in | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/experiment_protocol_en.md:16` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | not tested in | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:27` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | applied in | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:88` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | extended with CH17 in | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:681` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | pre-registered prediction is kinetic/morphological in | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:127` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | interpreted by researcher as accelerating division in | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/data/photos/journal-note.txt:9` | studies-hyperbolic-core |
| [[channel-19-21-taxonomy]] | active program slot in | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/CHANNELS/README.md:38` | studies-hyperbolic-applied |
| [[channel-19-21-taxonomy]] | reserved slot without audio in | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/CHANNELS/README.md:40` | studies-hyperbolic-applied |
| [[channel-19-21-taxonomy]] | internal equivalent of public T-notation used with | [[stanford-nolan]] | `sources/ecosystem-map/README.md:346` | ecosystem-web |
| [[cortical-labs]] | graph walk-through path to | [[hyperbolic-blood-plasma]] | `sources/ecosystem-map/graph/README.md:91` | ecosystem-web |
| [[cortical-labs-outreach]] | area of interest | [[cortical-labs]] | `sources/website-content/tech/pages/chronology/content.ru.md:99` | ecosystem-web |
| [[crowdfunding-inspira-x]] | planned funding for | [[inspira-x]] | `sources/ecosystem-map/README.md:610` | ecosystem-web |
| [[czech-cellular-meat-partner]] | status | placeholder pending public-naming confirmation | `sources/ecosystem-map/graph/README.md:101` | ecosystem-web |
| [[daat-crystal]] | is said to have Kazakhstan patent | KZ patent 37070 (DAAT Crystal Production) | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:160` | patents |
| [[daat-crystal]] | AI interpretation layer | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:131` | studies-inspira-drift-journal |
| [[daat-crystal]] | AI interpretation layer (no mechanism described) | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:129` | studies-inspira-drift-journal |
| [[daat-crystal]] | is grown under emitter programme | SEPHIROT/DAAT | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/CRYSTAL_GROWTH_PROTOCOL.md:125` | studies-daat-crystal |
| [[daat-crystal]] | is focusing element of stack with | [[asrp-drift]] | `sources/ecosystem-map/README.md:465` | ecosystem-web |
| [[daat-crystal]] | sold through (revenue line) | [[direct-sales-daat]] | `sources/ecosystem-map/README.md:473` | ecosystem-web |
| [[daat-crystal]] | cites as proof patent | [[drift-patent]] | `sources/ecosystem-map/README.md:472` | ecosystem-web |
| [[daat-crystal]] | cites as proof patent | [[fbhfs-patent]] | `sources/ecosystem-map/README.md:472` | ecosystem-web |
| [[daat-crystal]] | pilot wearers announced in | [[telegram-broadcast-2026-04-20]] | `sources/ecosystem-map/README.md:526` | ecosystem-web |
| [[daat-crystal]] | conceptually precedes | Ovsyannikova-Banchenko hypothesis Part II | `sources/knowledge/arcanum12th-documents/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.en.md:3` | arcanum-docs-2 |
| [[darpa-baa-access]] | registration presented as collaboration on | [[asrp-tech]] | `sources/website-content/tech/pages/collaborations/content.en.md:40` | ecosystem-web |
| [[denis-banchenko]] | is head of | [[asrp-too-pnir-kazakhstan]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:85` | patents |
| [[denis-banchenko]] | asks Kazpatent whether applicant rights may be transferred to | [[asrp-too-pnir-kazakhstan]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:88` | patents |
| [[denis-banchenko]] | corresponds with Kazpatent on | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:61` | patents |
| [[denis-banchenko]] | is co-inventor of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:130` | patents |
| [[denis-banchenko]] | is named applicant of first application of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/docs/APPLICATIONS_SUMMARY_EN_RU.md:20` | patents |
| [[denis-banchenko]] | is applicant and inventor of | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:109` | patents |
| [[denis-banchenko]] | is applicant and inventor of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:139` | patents |
| [[denis-banchenko]] | is applicant and co-inventor of | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:77` | patents |
| [[denis-banchenko]] | is applicant of | [[gfs-patent]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:37` | patents |
| [[denis-banchenko]] | corresponds with Kazpatent on | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-06-06_Outgoing_Multi_ForeignApplicantResponse_EN_RU.md:61` | patents |
| [[denis-banchenko]] | is listed as applicant (jointly with TOO name) of | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:62` | patents |
| [[denis-banchenko]] | program director of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:288` | studies-hyperbolic-core |
| [[denis-banchenko]] | contributor to OSF registration of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:16` | studies-hyperbolic-core |
| [[denis-banchenko]] | program director and OSF registrant of | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:480` | studies-hyperbolic-core |
| [[denis-banchenko]] | program director and methodology author of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:266` | studies-hyperbolic-applied |
| [[denis-banchenko]] | developed | [[banchenko-algorithm]] | `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:17` | studies-gfs-gms-dreams |
| [[denis-banchenko]] | is personal claimant of US Copyright TXu002114560 for | [[gfs]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:50` | studies-gfs-gms-dreams |
| [[denis-banchenko]] | CEO, program director of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:167` | studies-inspira-drift-journal |
| [[denis-banchenko]] | co-author of | [[pub-bci-neural-review]] | `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:27` | studies-inspira-drift-journal |
| [[denis-banchenko]] | co-author of | [[pub-inspira-x-validation]] | `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:21` | studies-inspira-drift-journal |
| [[denis-banchenko]] | first author of | [[pub-reincarnation]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3` | studies-inspira-drift-journal |
| [[denis-banchenko]] | programme director, author of methodology and technology | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:773` | studies-daat-crystal |
| [[denis-banchenko]] | hypothesizes pictograms use | UAP propulsion technology (hyperbolic/temporal field) | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/analysis/topical/16_krugi_topical.md:335` | studies-uap |
| [[denis-banchenko]] | may have coined term | hyperbolic lens (Lobachevsky lens) | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/catalog/deep_research.md:100` | studies-uap |
| [[denis-banchenko]] | is program director of | [[uap-reverse-engineering]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:423` | studies-uap |
| [[denis-banchenko]] | proposed taxonomy for | [[uap-reverse-engineering]] | `sources/research-hub/studies/uap-reverse-engineering/analysis/uap-taxonomy.md:3` | studies-uap |
| [[denis-banchenko]] | created personally | [[uap-course-agent-team]] | `sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:3` | courses-science |
| [[denis-banchenko]] | architect of | [[uap-reverse-engineering]] | `sources/courses-hub/courses/uap-reverse-engineering/AGENTS.md:3` | courses-science |
| [[denis-banchenko]] | author of taxonomy vocabulary | [[uap-reverse-engineering]] | `sources/courses-hub/courses/uap-reverse-engineering/knowledge/research/archive-taxonomy-synthesis.md:26` | courses-science |
| [[denis-banchenko]] | lecturer of | extrasensory-course | `sources/courses-hub/courses/extrasensory/knowledge/COURSE_STRUCTURE.md:28` | courses-school |
| [[denis-banchenko]] | lectures source of | lucid-dreams-course | `sources/courses-hub/courses/lucid-dreams/knowledge/transcripts/README.md:8` | courses-school |
| [[denis-banchenko]] | author mechanics in lessons | lucid-dreams-course | `sources/courses-hub/courses/lucid-dreams/docs/reviews/2026-09-07-external-review.md:51` | courses-school |
| [[denis-banchenko]] | architected course for | communication-protocols | `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | architected course for | embedded-systems | `sources/courses-hub/courses/embedded-systems/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | architected course for | microelectronics | `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | architected course for | robotics | `sources/courses-hub/courses/robotics/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | architected course for | rtos-embedded-os | `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | architected course for | security-ssh-debugging | `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:2` | courses-engineering |
| [[denis-banchenko]] | is Program Director and methodology author of | ASRP Research Hub | `sources/research-hub/README.md:287` | research-hub |
| [[denis-banchenko]] | developed over twenty years | [[banchenko-algorithm]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[denis-banchenko]] | authored | [[pub-banchenko-market]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:7` | research-hub |
| [[denis-banchenko]] | is project leader (CEO) of | [[pub-bci-neural-review]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p1` | research-hub |
| [[denis-banchenko]] | is corresponding author of | [[pub-dream-synchronisation]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[denis-banchenko]] | is corresponding author of | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[denis-banchenko]] | is corresponding author of | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[denis-banchenko]] | is corresponding author of | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p1` | research-hub |
| [[denis-banchenko]] | is corresponding author of | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[denis-banchenko]] | has ResearchGate profile tracked as Stream 2 in | [[researchgate-lab]] | `sources/research-hub/CLAUDE.md:11` | research-hub |
| [[denis-banchenko]] | role | CEO, Founder ASRP | `sources/website-content/tech/pages/team/content.en.md:47` | ecosystem-web |
| [[denis-banchenko]] | featured author on | [[arcanum12th-education]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:50` | ecosystem-web |
| [[denis-banchenko]] | nominal founder/director of | [[asrp-too-pnir-kazakhstan]] | `sources/ecosystem-map/README.md:292` | ecosystem-web |
| [[denis-banchenko]] | claimant of | [[body-food-patent]] | `sources/commerce-hub/documents/body-food-system/README.md:4` | ecosystem-web |
| [[denis-banchenko]] | contacted via LinkedIn | [[garry-nolan]] | `sources/ecosystem-map/README.md:585` | ecosystem-web |
| [[denis-banchenko]] | messaged | [[garry-nolan]] | `sources/website-content/tech/pages/chronology/content.ru.md:108` | ecosystem-web |
| [[denis-banchenko]] | participated in | [[gitex-ai-central-asia-2026]] | `sources/website-content/tech/pages/events/content.en.md:29` | ecosystem-web |
| [[denis-banchenko]] | participated in | [[traktor-camp-6]] | `sources/website-content/tech/pages/events/content.en.md:11` | ecosystem-web |
| [[denis-banchenko]] | ran seminar attended by participant | Anna Budanova | `sources/knowledge/media-documents/documents/its-as-if-you-become-a-superhuman-with-super-vision-and-a-sense-of-the-world-an-unusual-dream-during-scientific-research/content.en.md:7` | media-documents |
| [[denis-banchenko]] | founder and interviewee of | [[asrp-art]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:7` | media-documents |
| [[denis-banchenko]] | co-authored interview with Blokhin | [[asrp-media]] | `sources/knowledge/media-documents/documents/this-is-augmented-reality-ilya-sergeyevich-blokhin-talks-about-the-incredible-possibilities-that-studying-dreams-and-luc/content.en.md:89` | media-documents |
| [[denis-banchenko]] | founder of | [[asrp-science]] | `sources/knowledge/media-documents/documents/ot-temnoj-storony-sily-k-svetu-znaniy-novogo-vremeni-intervyu-s-denisom-banchenko/content.en.md:3` | media-documents |
| [[denis-banchenko]] | links dream data to | [[gfs]] | `sources/knowledge/media-documents/documents/you-have-match/content.en.md:7` | media-documents |
| [[denis-banchenko]] | cites theory of | [[hyperbolic-field-theory]] | `sources/knowledge/media-documents/documents/ot-temnoj-storony-sily-k-svetu-znaniy-novogo-vremeni-intervyu-s-denisom-banchenko/content.en.md:111` | media-documents |
| [[denis-banchenko]] | plans next article on | market for states of consciousness | `sources/knowledge/media-documents/documents/you-have-match/content.en.md:99` | media-documents |
| [[denis-banchenko]] | research on | [[pub-dream-synchronisation]] | `sources/knowledge/media-documents/documents/you-have-match/content.en.md:97` | media-documents |
| [[denis-banchenko]] | predicts capitalisation of | states of consciousness | `sources/knowledge/media-documents/documents/you-have-match/content.en.md:5` | media-documents |
| [[denis-banchenko]] | authored as founder of | ASRP | `sources/press/press-mentions/halatan-haqiqatan-min-bahth-ghyr-najih-an-estithmarat/article.en.md:3` | press |
| [[denis-banchenko]] | quoted as head of | ASRP (international research group) | `sources/press/press-mentions/al-borsa-what-is-types-of-trading-platforms-and-how-to-make-money-from-them/article.en.md:67` | press |
| [[denis-banchenko]] | quoted as investor and head of | Advanced Scientific Research Projects | `sources/press/press-mentions/al-mustathmir-ma-hi-tabi-at-al-nashat-wa-kayfiat-istithmar-ra-s-al-mal-li-tahqiq-al-rubh/article.en.md:97` | press |
| [[denis-banchenko]] | describes team within | Advanced Scientific Research Projects | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:3` | press |
| [[denis-banchenko]] | quoted as head of | Advanced Scientific Research Projects (international research group) | `sources/press/press-mentions/khbyr-ykshf-ma-ysad-ala-alnum-fi-ywm-qTby/article.en.md:3` | press |
| [[denis-banchenko]] | quoted as aerospace commentator (ex-Lavochkin engineer) | AiF Samara | `sources/press/press-mentions/is-the-moon-not-ours-yenisei-rocket-development-paused/README.md:12` | press |
| [[denis-banchenko]] | interviewed as lucid dreaming researcher | AiF Samara | `sources/press/press-mentions/keys-to-the-subconscious-mind-what-are-lucid-dreams-and-their-benefits/article.en.md:5` | press |
| [[denis-banchenko]] | quoted as AI researcher | AiF Samara | `sources/press/press-mentions/the-word-of-god-on-a-smartphone-will-it-help-believers-get-closer-to-church/README.md:8` | press |
| [[denis-banchenko]] | co-authored | AiF Samara dreams article | `sources/press/press-mentions/the-future-belongs-to-dreams-why-intelligence-services-study-lucid-dreaming/README.md:8` | press |
| [[denis-banchenko]] | quoted as researcher/psychokinetician/course author | Argumenty Nedeli | `sources/press/press-mentions/postpartum-depression-is-not-fiction-how-mothers-kill-their-newborns-and-why-they-need-help/article.en.md:19` | press |
| [[denis-banchenko]] | authored | Havana Syndrome article (Digital Report) | `sources/press/press-mentions/havana-syndrome-or-the-dark-side-of-technology/README.md:12` | press |
| [[denis-banchenko]] | led market overview in | Lucid Dream Market | `sources/press/press-mentions/al-sala-wal-khadamat-fi-souq-al-ahlam-al-wadhiha/article.en.md:3` | press |
| [[denis-banchenko]] | interviewed as author of sleep harmonization system | Moskovskaya Pravda | `sources/press/press-mentions/alnwm-fy-lylt-shtwyh-aw-kyf-ttghlb-alaarq/article.en.md:5` | press |
| [[denis-banchenko]] | quoted as writer, inventor, entrepreneur | Moskovskaya Pravda | `sources/press/press-mentions/why-does-the-intelligence-iq-level-decrease/article.en.md:21` | press |
| [[denis-banchenko]] | quoted as inventor and software engineer on | NFT/crypto | `sources/press/press-mentions/return-btc-will-nft-and-cryptocurrencies-get-a-second-chance-in-russia/article.en.md:3` | press |
| [[denis-banchenko]] | previously headed | Perspective Research and Development (St. Petersburg) | `sources/press/press-mentions/who-will-lead-the-neural-revolution-dmitry-panshinco-talks-about-space-and-mental-movement/article.en.md:94` | press |
| [[denis-banchenko]] | quoted as high-tech expert | RZD-Partner | `sources/press/press-mentions/chipping-postponed-moscow-metro-switches-to-facepay/README.md:8` | press |
| [[denis-banchenko]] | introduced as head of European office of | SMP Robotics Systems Corp | `sources/press/press-mentions/who-will-lead-the-neural-revolution-dmitry-panshinco-talks-about-space-and-mental-movement/article.en.md:7` | press |
| [[denis-banchenko]] | works jointly with | Tatyana Blokhina (IHNA RAS) | `sources/press/press-mentions/how-to-learn-lucid-dreaming/article.en.md:15` | press |
| [[denis-banchenko]] | authored | alimentation-based-on-genetic-code | `sources/press/press-mentions/alimentation-based-on-genetic-code/article.en.md:39` | press |
| [[denis-banchenko]] | agreed joint experiment with | [[ihna-ras]] | `sources/press/press-mentions/study-of-clear-dreams-in-russia/article.en.md:5` | press |
| [[denis-banchenko]] | joint project with | [[ihna-ras]] | `sources/press/press-mentions/what-motivates-the-rich-and-influential-to-fund-research-on-clear-dreams/article.en.md:3` | press |
| [[denis-banchenko]] | authored | insomnia article | `sources/press/press-mentions/al-arq-leys-hkma-madha-tf-al-lm-tstae-al-nwm/article.en.md:74` | press |
| [[denis-banchenko]] | quoted as mystic/psychokinetic in sidebar | kp.ru article | `sources/press/press-mentions/a-living-person-is-needed-for-the-ritual-teenager-murder-in-ryazan-region/README.md:8` | press |
| [[denis-banchenko]] | self-funds research | lucid dreaming study | `sources/press/press-mentions/study-of-clear-dreams-in-russia/article.en.md:7` | press |
| [[denis-banchenko]] | quoted as head of | scientific group 'Advanced Research and Development' / association 'Sleep Research Projects' | `sources/press/press-mentions/how-does-sleep-quality-affect-health/article.en.md:7` | press |
| [[denis-banchenko]] | sells amulets via | Facebook shop 'Artifact / Amulet with individual program' | `sources/knowledge/arcanum12th-documents/documents/market-of-magical-forms-objects-and-technologies/content.en.md:88` | arcanum-docs-2 |
| [[denis-banchenko]] | deposited copyright in Russia via | KOPIRUS | `sources/knowledge/arcanum12th-documents/documents/you-have-the-right/content.ru.md:11` | arcanum-docs-2 |
| [[denis-banchenko]] | holds US copyright for | Short Course on Tarot Card Reading / Tarot as Science course | `sources/knowledge/arcanum12th-documents/documents/you-have-the-right/content.ru.md:37` | arcanum-docs-2 |
| [[denis-banchenko]] | authored book | Short Course on Tarot Card Reading for Beginners | `sources/knowledge/arcanum12th-documents/documents/the-power-of-attraction-or-the-6th-systemic-channel-of-the-genius-of-planet-earth-and-the-layout-in-the-tarot-/content.en.md:100` | arcanum-docs-2 |
| [[denis-banchenko]] | teaches course on Udemy | Tarot as Science | `sources/knowledge/arcanum12th-documents/documents/motivation-and-value-scale-or-the-continuation-of-the-story-with-castes/content.ru.md:65` | arcanum-docs-2 |
| [[direct-sales-daat]] | revenue from | [[daat-crystal]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:24` | ecosystem-web |
| [[dohoo]] | fans one asset out to channels | [[tiktok-asrp-tech]] | `sources/ecosystem-map/README.md:716` | ecosystem-web |
| [[drift-patent]] | cites as prior art | [[asrp-media]] | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/OpisanieSynchroV1.docx:16` | patents |
| [[drift-patent]] | pre-registration number is | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:18` | patents |
| [[drift-patent]] | includes forecasting subsystem | [[gfs]] | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:5` | patents |
| [[drift-patent]] | names server subsystem | [[gfs]] | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/OpisanieSynchroV1.docx:26` | patents |
| [[drift-patent]] | is core system containing | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:331` | patents |
| [[drift-patent]] | names field of use | military-operational and rescue structures | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/OpisanieSynchroV1.docx:9` | patents |
| [[drift-patent]] | claims (single independent claim) | multi-level collective neurosynchronisation system | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:5` | patents |
| [[drift-patent]] | has short title | ПНИРдрифт | `sources/legal/patents-hub/patents/kazpatent/documents/2026_0347.1/FormulaSynchroV1.docx:4` | patents |
| [[drift-patent]] | is IP anchor of | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:66` | studies-inspira-drift-journal |
| [[drift-patent]] | appears only as patent-table row (KZ 413554) | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:810` | studies-daat-crystal |
| [[drift-patent]] | ASRP.drift application listed in same registry | [[drift-patent]] | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:17` | studies-axionetic-art |
| [[drift-patent]] | grounds study | [[asrp-drift]] | `sources/research-hub/README.md:389` | research-hub |
| [[drift-patent]] | grounds | [[asrp-drift]] | `sources/research-hub/metadata.yaml:227` | research-hub |
| [[drift-patent]] | underpins product | [[asrp-drift]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:58` | ecosystem-web |
| [[drift-patent]] | covers | [[asrp-drift]] | `sources/website-content/tech/pages/patents/content.en.md:24` | ecosystem-web |
| [[ecp-2026-04-04-session]] | named as dataset of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42` | studies-hyperbolic-core |
| [[ecp-2026-04-04-session]] | is identifier of plasma dataset in | [[pub-chrono-regulatory]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:41` | studies-inspira-drift-journal |
| [[ecp-2026-04-04-session]] | reference places artifact in | Tian Shan, Taraz (Kazakhstan) | `sources/research-hub/studies/uap-reverse-engineering/analysis/ecp_validation_report.md:56` | studies-uap |
| [[ecp-2026-04-04-session]] | validated against reference from | [[denis-banchenko]] | `sources/research-hub/studies/uap-reverse-engineering/analysis/ecp_validation_report.md:27` | studies-uap |
| [[fbhfs-patent]] | claims (as filed, single independent claim) | Hyperbolic field generation and modulation system | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1095.1/HFS_CLAIMS_V1.docx:3` | patents |
| [[fbhfs-patent]] | claims effect on | cell proliferation, differentiation and regeneration | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1095.1/HFS_CLAIMS_V1.docx:12` | patents |
| [[fbhfs-patent]] | emitter technology used in | [[hyperbolic-agricultural]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:52` | patents |
| [[fbhfs-patent]] | emitter technology used in | [[hyperbolic-blood-plasma]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:51` | patents |
| [[fbhfs-patent]] | emitter technology used in | [[hyperbolic-daat-crystal]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:53` | patents |
| [[fbhfs-patent]] | emitter technology used in | [[hyperbolic-saccharomyces]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:54` | patents |
| [[fbhfs-patent]] | covers | [[asrp-fashion]] | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:42` | studies-hyperbolic-core |
| [[fbhfs-patent]] | covers | [[daat-crystal]] | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:42` | studies-hyperbolic-core |
| [[fbhfs-patent]] | covers | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:42` | studies-hyperbolic-core |
| [[fbhfs-patent]] | covers | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:42` | studies-hyperbolic-core |
| [[fbhfs-patent]] | scientific spine of | [[hyperbolic-field-platform]] | `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:3` | studies-hyperbolic-core |
| [[fbhfs-patent]] | covers emitter used to grow crystals | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:218` | studies-daat-crystal |
| [[fbhfs-patent]] | listed with status substantive examination | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:807` | studies-daat-crystal |
| [[fbhfs-patent]] | underpins product | [[asrp-fashion]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:56` | ecosystem-web |
| [[fbhfs-patent]] | underpins product | [[daat-crystal]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:56` | ecosystem-web |
| [[fbhfs-patent]] | device used in | [[hyperbolic-blood-plasma]] | `sources/website-content/tech/pages/patents/content.en.md:28` | ecosystem-web |
| [[garry-nolan]] | authored | PiAS 2022 isotopic aerospace forensics | `sources/research-hub/studies/uap-reverse-engineering/uap-scientific-publications/README.md:97` | studies-uap |
| [[gfs]] | contains real trading subsystem settling against | Polymarket | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:107` | studies-gfs-gms-dreams |
| [[gfs]] | is described as publishing forecasts on | [[asrp-exchange]] | `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/MASTER_pipeline.md:18` | studies-gfs-gms-dreams |
| [[gfs]] | was submitted to and not selected at | [[astanahub-digital-bridge-2025]] | `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:32` | studies-gfs-gms-dreams |
| [[gfs]] | is described as forecasting from | dreams and biosensor data | `sources/research-hub/studies/global-forecasting-system/README.md:62` | studies-gfs-gms-dreams |
| [[gfs]] | takes as only input | free-text dream narrative | `sources/research-hub/studies/global-forecasting-system/analysis/gfs-gms-ecosystem-map.md:78` | studies-gfs-gms-dreams |
| [[gfs]] | is forecasting superstructure on top of | [[gms]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jibf-whitepaper.md:16` | studies-gfs-gms-dreams |
| [[gfs]] | consumes as substrate | [[gms]] | `sources/research-hub/studies/gms/analysis/MASTER_gms-ecosystem.md:78` | studies-gfs-gms-dreams |
| [[gfs]] | is built on | [[kapustin-markers-algorithm]] | `sources/research-hub/studies/banchenko-dream-research/analysis/cross-track-synthesis.md:67` | studies-gfs-gms-dreams |
| [[gfs]] | is positioned as competitor to | BlackRock Aladdin | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p13` | research-hub |
| [[gfs]] | is based on | biological data including dream analysis and EEG biofeedback | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p13` | research-hub |
| [[gfs]] | has study repo | [[gfs]] | `sources/research-hub/.gitmodules:29` | research-hub |
| [[gfs]] | is a subproject of | [[gms]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[gfs]] | cannot function without data stream of | [[arcanum12th-bot]] | `sources/ecosystem-map/README.md:369` | ecosystem-web |
| [[gfs]] | publishes validated forecasts to | [[asrp-exchange]] | `sources/ecosystem-map/README.md:370` | ecosystem-web |
| [[gfs]] | project page slug on asrp.tech | [[asrp-tech]] | `sources/website-content/tech/migration-skipped.md:21` | ecosystem-web |
| [[gfs]] | submitted to, not selected | [[astanahub-digital-bridge-2025]] | `sources/ecosystem-map/README.md:522` | ecosystem-web |
| [[gfs]] | applied to, not selected | [[astanahub-digital-bridge-2025]] | `sources/website-content/tech/pages/events/content.en.md:22` | ecosystem-web |
| [[gfs]] | presented at | [[theta-hackathon-berlin]] | `sources/ecosystem-map/README.md:521` | ecosystem-web |
| [[gfs]] | demonstrated at | [[theta-hackathon-berlin]] | `sources/website-content/tech/pages/events/content.en.md:16` | ecosystem-web |
| [[gfs-code-repositories]] | lacks code for | forecast-requests / published-forecasts modules | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:23` | studies-gfs-gms-dreams |
| [[gfs-patent]] | English title unified as | Global Foresight (Forecasting) System | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/correspondence/outgoing/2026-04-04_Outgoing_KZ412106_ResponseToFormalExamQuery_Iskh33.docx:30` | patents |
| [[gfs-patent]] | re-files withdrawn application | KZ 329742 (2024/1018.1) | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:75` | patents |
| [[gfs-patent]] | relies on dream-synchronization method of | [[denis-banchenko]] | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:10` | patents |
| [[gfs-patent]] | describes | [[gfs]] | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:3` | patents |
| [[gfs-patent]] | has registration number and filing date | [[gfs-patent]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/correspondence/outgoing/2026-04-04_Outgoing_KZ412106_ResponseToFormalExamQuery_Iskh33.docx:17` | patents |
| [[gfs-patent]] | claims user rewards in | [[kapusta-money]] | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:5` | patents |
| [[gfs-patent]] | claims use of | [[kapustin-markers-algorithm]] | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:5` | patents |
| [[gfs-patent]] | cites as scientific basis | [[pub-forecasting-banchenko-technology]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:418` | patents |
| [[gfs-patent]] | is said to protect | accuracy ↔ credit feedback loop | `sources/research-hub/studies/global-forecasting-system/dream-biosensor-pipeline/analysis/kapusta-rating-mechanism.md:19` | studies-gfs-gms-dreams |
| [[gfs-patent]] | is not established to cover | [[gms]] | `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:41` | studies-gfs-gms-dreams |
| [[gfs-patent]] | names as applicants | three individuals (Ovseannicova, Banchenko, Kapustin) | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:32` | studies-gfs-gms-dreams |
| [[gfs-patent]] | grounds study | [[gfs]] | `sources/research-hub/README.md:390` | research-hub |
| [[gfs-patent]] | grounds | [[gfs]] | `sources/research-hub/metadata.yaml:231` | research-hub |
| [[gfs-patent]] | underpins product | [[gfs]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:59` | ecosystem-web |
| [[gfs-patent]] | covers | [[gfs]] | `sources/website-content/tech/pages/patents/content.en.md:36` | ecosystem-web |
| [[gms]] | is declared | conceptual / proposed, not deployed | `sources/research-hub/studies/gms/README.md:78` | studies-gfs-gms-dreams |
| [[gms]] | has patent connection flag | false | `sources/research-hub/studies/gms/metadata.yaml:24` | studies-gfs-gms-dreams |
| [[gms]] | is substrate / marketplace layer beneath | [[gfs]] | `sources/research-hub/studies/gms/README.md:64` | studies-gfs-gms-dreams |
| [[gms]] | shares whitepaper, team and stated patent-holder with | [[gfs]] | `sources/research-hub/studies/gms/README.md:61` | studies-gfs-gms-dreams |
| [[gms]] | has no confirmed | [[gms-patent]] | `sources/research-hub/studies/gms/README.md:206` | studies-gfs-gms-dreams |
| [[gms]] | database stores | mental structure with generated unique identifier | `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:52` | studies-gfs-gms-dreams |
| [[gms]] | is downstream of | [[pub-banchenko-market]] | `sources/research-hub/studies/banchenko-dream-research/analysis/cross-track-synthesis.md:70` | studies-gfs-gms-dreams |
| [[gms]] | is backed by publication | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/studies/gms/metadata.yaml:28` | studies-gfs-gms-dreams |
| [[gms]] | has study repo | [[gms]] | `sources/research-hub/.gitmodules:32` | research-hub |
| [[gms]] | status | Development | `sources/website-content/tech/pages/researches/content.en.md:14` | ecosystem-web |
| [[gms]] | umbrella binding (certification of consciousness specialists) | [[arcanum12th-education]] | `sources/ecosystem-map/README.md:165` | ecosystem-web |
| [[gms]] | umbrella binding (art certification) | [[asrp-art]] | `sources/ecosystem-map/README.md:167` | ecosystem-web |
| [[gms]] | umbrella binding (mental-state exchange) | [[asrp-exchange]] | `sources/ecosystem-map/README.md:166` | ecosystem-web |
| [[gms]] | umbrella binding (forecasts as tradable asset) | [[gfs]] | `sources/ecosystem-map/README.md:164` | ecosystem-web |
| [[gms-patent]] | application number is | absent from ASRP identifier registry | `sources/research-hub/studies/gms/analysis/QA_REVIEW.md:39` | studies-gfs-gms-dreams |
| [[gms-patent]] | underpins product | [[asrp-exchange]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:60` | ecosystem-web |
| [[government-contracts]] | target counterparty | [[va]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:27` | ecosystem-web |
| [[grivtsova-method]] | is a subsystem of | [[banchenko-algorithm]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p12` | research-hub |
| [[grivtsova-method]] | prepares participants as biological sensors for | [[gfs]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p12` | research-hub |
| [[hyperbolic-agricultural]] | contradicts platform on exam status of | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-platform/analysis/ecosystem-relations.md:38` | studies-hyperbolic-core |
| [[hyperbolic-agricultural]] | holds only observational photo set, no attributed RCT data | Agricultural Data Hub | `sources/research-hub/studies/hyperbolic-agricultural/data/README.md:25` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | bins treatment groups by | [[channel-19-21-taxonomy]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:80` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | uses emitter/channel technology that is IP basis of | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:241` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | asserts no separate IP claim; exploratory | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:241` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | sibling study of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:324` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | methodologically modelled on plasma study (blind channel prediction) | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-agricultural/data/incoming/2026-07-08_earlier-samples/MANIFEST.md:47` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | sibling study of | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:325` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | sibling study of | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:326` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | solicits support via | [[patrons]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:25` | studies-hyperbolic-applied |
| [[hyperbolic-agricultural]] | sister study motivating hypothesis | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:646` | studies-daat-crystal |
| [[hyperbolic-agricultural]] | has study repo | [[hyperbolic-agricultural]] | `sources/research-hub/.gitmodules:3` | research-hub |
| [[hyperbolic-blood-plasma]] | uses emitters said to be protected by | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/ISSUE_6_RESEARCH_CONNECTION.md:42` | patents |
| [[hyperbolic-blood-plasma]] | reportedly drove engagement talks with | [[cortical-labs]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | uses technology protected by | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:90` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | T₊/T₀/T₋ photo sent to | [[garry-nolan]] | `sources/research-hub/studies/hyperbolic-platform/SPEC.md:362` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | sibling repository of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:343` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | sibling repository of | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:342` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | links related OSF study | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:45` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | preregistered on | [[osf]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:104` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | registered under framework title | [[pub-chrono-regulatory]] | `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:15` | studies-hyperbolic-core |
| [[hyperbolic-blood-plasma]] | sister study motivating Stage A/B (CH19 78% vs CH21 41%) | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:644` | studies-daat-crystal |
| [[hyperbolic-blood-plasma]] | preliminary ecosystem evidence (7 donors) for | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/STUDY_DESIGN.md:74` | studies-daat-crystal |
| [[hyperbolic-blood-plasma]] | has DOI | DOI 10.17605/OSF.IO/GWA9E | `sources/knowledge/presentations/sources/source-map.md:32` | ecosystem-web |
| [[hyperbolic-blood-plasma]] | led to negotiations with | [[cortical-labs]] | `sources/ecosystem-map/README.md:506` | ecosystem-web |
| [[hyperbolic-blood-plasma]] | OSF reference | [[osf]] | `sources/knowledge/presentations/notes/session-summary-2026-06-29.md:42` | ecosystem-web |
| [[hyperbolic-blood-plasma]] | DOI reference | [[osf]] | `sources/knowledge/presentations/notes/session-summary-2026-06-29.md:43` | ecosystem-web |
| [[hyperbolic-blood-plasma]] | preregistered at | [[osf]] | `sources/knowledge/presentations/sources/source-map.md:31` | ecosystem-web |
| [[hyperbolic-blood-plasma]] | applies fields to | autologous blood concentrates | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:23` | arcanum-docs-2 |
| [[hyperbolic-daat-crystal]] | crystals produced with emitters said to be protected by | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/ISSUE_6_RESEARCH_CONNECTION.md:58` | patents |
| [[hyperbolic-daat-crystal]] | validates | [[daat-crystal]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:44` | studies-hyperbolic-core |
| [[hyperbolic-daat-crystal]] | has status without human data | OSF m9h6g (v1.3 registered) | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:39` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | EEG/GSR gloves in development, cannot record cortical EEG | [[alexander-ovsyannikov]] | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/MEASUREMENT_PROTOCOL.md:287` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | requires validated scalp EEG (>=19 ch) as reference | dry-electrode headset secondary | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/MEASUREMENT_PROTOCOL.md:288` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | E4 blocked by missing CH21 audio | emitter programmes repo | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/CRYSTAL_GROWTH_PROTOCOL.md:88` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | pre-data checklist all open | ethics approval and OSF amendment | `sources/research-hub/studies/hyperbolic-daat-crystal/protocols/README.md:62` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | cannot enrol before | ethics committee approval and OSF amendment | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/SAFETY_AND_ETHICS.md:25` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | continues process-pace hypothesis of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:656` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | v1.3 device is | [[inspira-x-patent]] | `sources/research-hub/studies/hyperbolic-daat-crystal/protocols/README.md:40` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | preregistered on | [[osf]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:813` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | registered baseline v1.3 on | [[osf]] | `sources/research-hub/studies/hyperbolic-daat-crystal/protocols/README.md:23` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | states conflict of interest risk HIGH | patent holders on team | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/STUDY_DESIGN.md:515` | studies-daat-crystal |
| [[hyperbolic-daat-crystal]] | has study repo | [[hyperbolic-daat-crystal]] | `sources/research-hub/.gitmodules:6` | research-hub |
| [[hyperbolic-daat-crystal]] | is the research study behind | [[daat-crystal]] | `sources/ecosystem-map/README.md:178` | ecosystem-web |
| [[hyperbolic-daat-crystal]] | tests interaction with | [[daat-crystal]] | `sources/website-content/tech/pages/projects/content.en.md:20` | ecosystem-web |
| [[hyperbolic-daat-crystal]] | status Active; tests | [[daat-crystal]] | `sources/website-content/tech/pages/researches/content.en.md:7` | ecosystem-web |
| [[hyperbolic-daat-crystal]] | part of research portfolio with | [[gfs]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:37` | ecosystem-web |
| [[hyperbolic-dispersion-cancer]] | external supporting reference for | [[hyperbolic-field-platform]] | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:76` | studies-hyperbolic-core |
| [[hyperbolic-dispersion-cancer]] | external literature cited for | [[fbhfs-patent]] | `sources/ecosystem-map/whitepaper/README.md:189` | ecosystem-web |
| [[hyperbolic-emitter-programs]] | organises channels as 22 Tree paths (channel = tarot arcanum number) | [[channel-19-21-taxonomy]] | `sources/research-hub/studies/hyperbolic-emitter-programs/README.md:38` | studies-hyperbolic-applied |
| [[hyperbolic-emitter-programs]] | programs are played on emitter device covered by | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-emitter-programs/README.md:108` | studies-hyperbolic-applied |
| [[hyperbolic-emitter-programs]] | audio intended for emitters protected by | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-emitter-programs/LICENSE.md:32` | studies-hyperbolic-applied |
| [[hyperbolic-field-platform]] | theoretical umbrella for | Hyperbolic Field (FBHFS) family | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:30` | studies-hyperbolic-core |
| [[hyperbolic-field-platform]] | rests on H-field theory developed in | [[gfs]] | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:15` | studies-hyperbolic-core |
| [[hyperbolic-field-platform]] | adopts as formal language | [[three-dimensional-time]] | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:39` | studies-hyperbolic-core |
| [[hyperbolic-field-platform]] | shared platform behind | [[hyperbolic-agricultural]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:59` | ecosystem-web |
| [[hyperbolic-field-platform]] | shared platform behind | [[hyperbolic-blood-plasma]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:59` | ecosystem-web |
| [[hyperbolic-field-platform]] | shared narrative for | [[hyperbolic-blood-plasma]] | `sources/knowledge/presentations/notes/subagent-workstreams-2026-06-29.md:27` | ecosystem-web |
| [[hyperbolic-field-platform]] | shared platform behind | [[hyperbolic-saccharomyces]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:59` | ecosystem-web |
| [[hyperbolic-fish-caviar]] | is planned with OSF pre-registration at | [[osf]] | `sources/research-hub/README.md:256` | research-hub |
| [[hyperbolic-plants]] | planned sub-study of | [[hyperbolic-field-platform]] | `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:28` | studies-hyperbolic-core |
| [[hyperbolic-plants]] | is planned with OSF pre-registration at | [[osf]] | `sources/research-hub/README.md:255` | research-hub |
| [[hyperbolic-saccharomyces]] | described as lab study by | [[arcanum12th-education]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:43` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | grounded in patent filing | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:465` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | cites patent | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:283` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | sibling repository of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:568` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | companion study of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:345` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | derives directional channel hypotheses from | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:127` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | related OSF study | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:142` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | takes channel semantics precedent from | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:28` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | channel predictions originate in | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:19` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | sibling repository of | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:569` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | preregistered on | [[osf]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:109` | studies-hyperbolic-core |
| [[hyperbolic-saccharomyces]] | sister study motivating hypothesis | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:645` | studies-daat-crystal |
| [[hyperbolic-saccharomyces]] | framed with | [[channel-19-21-taxonomy]] | `sources/knowledge/presentations/plans/presentation-roadmap.md:104` | ecosystem-web |
| [[hyperbolic-saccharomyces]] | investigates | fermentation kinetics | `sources/website-content/tech/pages/researches/content.en.md:9` | ecosystem-web |
| [[hyperbolic-saccharomyces]] | preregistered at | [[osf]] | `sources/website-content/tech/pages/chronology/content.ru.md:103` | ecosystem-web |
| [[hyperbolic-saccharomyces]] | OSF reference | [[osf]] | `sources/knowledge/presentations/notes/session-summary-2026-06-29.md:44` | ecosystem-web |
| [[ilya-blokhin]] | authored | [[blokhin-dreaming-cell]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/methods-glossary.md:26` | studies-gfs-gms-dreams |
| [[ilya-blokhin]] | is Founder & CEO of | Center for Neurotechnology of Sleep and Wakefulness | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[inspira-x]] | is described as integral part of | [[asrp-drift]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:307` | patents |
| [[inspira-x]] | is neuro-integration module of | [[asrp-drift]] | `sources/research-hub/studies/inspira-x/README.md:247` | studies-inspira-drift-journal |
| [[inspira-x]] | module of (architectural only, no data-flow) | [[asrp-drift]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:37` | studies-inspira-drift-journal |
| [[inspira-x]] | module of (respiratory module) | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:117` | studies-inspira-drift-journal |
| [[inspira-x]] | module of (cross-consistent, not independently confirmed) | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:46` | studies-inspira-drift-journal |
| [[inspira-x]] | is respiratory biosensor component of | [[daat-crystal]] | `sources/research-hub/studies/inspira-x/README.md:244` | studies-inspira-drift-journal |
| [[inspira-x]] | is module within | [[daat-crystal]] | `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:18` | studies-inspira-drift-journal |
| [[inspira-x]] | declares membership in stack of | [[daat-crystal]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:72` | studies-inspira-drift-journal |
| [[inspira-x]] | positioned as adjunct product for | [[sports-nutrition-cluster]] | `sources/research-hub/studies/inspira-x/README.md:249` | studies-inspira-drift-journal |
| [[inspira-x]] | intervention device of team, not operated in v2.0 sessions | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/MEASUREMENT_PROTOCOL.md:289` | studies-daat-crystal |
| [[inspira-x]] | synergy with crystal deferred to separate 2x2 amendment | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/STUDY_DESIGN.md:125` | studies-daat-crystal |
| [[inspira-x]] | may serve as respiration sensor only after validation vs belts | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/docs/MEASUREMENT_PROTOCOL.md:289` | studies-daat-crystal |
| [[inspira-x]] | planned respiration covariate for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/INSPIRA_X_INTEGRATION.md:9` | studies-axionetic-art |
| [[inspira-x]] | has study repo | [[inspira-x]] | `sources/research-hub/.gitmodules:35` | research-hub |
| [[inspira-x]] | module of | [[asrp-drift]] | `sources/ecosystem-map/README.md:141` | ecosystem-web |
| [[inspira-x]] | respiratory biosensor component of | [[daat-crystal]] | `sources/ecosystem-map/README.md:141` | ecosystem-web |
| [[inspira-x-crowdfunding]] | planned to fund | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:253` | studies-inspira-drift-journal |
| [[inspira-x-patent]] | asserts software library of | 22 breathing techniques | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/docs/claims/2025-09-20_Claims_KZ2025-0914.1_v1_Original_RU.docx:13` | patents |
| [[inspira-x-patent]] | is part of system of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:312` | patents |
| [[inspira-x-patent]] | describes | [[inspira-x]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/docs/claims/2025-09-20_Claims_KZ2025-0914.1_v1_Original_RU.docx:7` | patents |
| [[inspira-x-patent]] | has internal number | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:45` | patents |
| [[inspira-x-patent]] | claims (single independent claim) | two-channel pneumograph for thoracic and abdominal breathing | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/docs/claims/2025-09-20_Claims_KZ2025-0914.1_v1_Original_RU.docx:3` | patents |
| [[inspira-x-patent]] | family context only for | [[hyperbolic-field-platform]] | `sources/research-hub/studies/hyperbolic-platform/analysis/fbhfs-patent.md:48` | studies-hyperbolic-core |
| [[inspira-x-patent]] | is primary patent application of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:280` | studies-inspira-drift-journal |
| [[inspira-x-patent]] | covers (provisional status) | [[inspira-x]] | `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/patents.md:23` | studies-inspira-drift-journal |
| [[inspira-x-patent]] | absent from authenticated cabinet of | [[kazpatent]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:122` | studies-inspira-drift-journal |
| [[inspira-x-patent]] | cited as KZ 2025/0914.1 in patent table | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:808` | studies-daat-crystal |
| [[inspira-x-patent]] | grounds study | [[inspira-x]] | `sources/research-hub/README.md:392` | research-hub |
| [[inspira-x-patent]] | describes Inspira-X as module of | [[asrp-drift]] | `sources/website-content/tech/pages/patents/content.en.md:20` | ecosystem-web |
| [[inspira-x-patent]] | underpins product | [[inspira-x]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:57` | ecosystem-web |
| [[investor-outreach-log]] | status | placeholder node | `sources/ecosystem-map/graph/README.md:100` | ecosystem-web |
| [[investors-non-equity]] | scheme | Pre-Sales with Exclusive Perks | `sources/website-content/tech/pages/investors/content.en.md:42` | ecosystem-web |
| [[investors-non-equity]] | scheme | Revenue-Based Financing | `sources/website-content/tech/pages/investors/content.en.md:12` | ecosystem-web |
| [[investors-non-equity]] | scheme | Royalty Financing | `sources/website-content/tech/pages/investors/content.en.md:18` | ecosystem-web |
| [[investors-non-equity]] | offered via page on | [[asrp-tech]] | `sources/website-content/tech/pages/investors/content.en.md:7` | ecosystem-web |
| [[irina-grivtsova]] | developed | [[grivtsova-method]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p3` | research-hub |
| [[irina-grivtsova]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[irina-grivtsova]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[irina-grivtsova]] | co-authored | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p1` | research-hub |
| [[irina-grivtsova]] | is named co-author of | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/README.md:52` | research-hub |
| [[irina-grivtsova]] | is Founder & CEO of | [[strategy-medical-center]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[irina-grivtsova]] | role | Founder & CEO of Stress Relief Center "Strategy" | `sources/ecosystem-map/whitepaper/README.md:78` | ecosystem-web |
| [[irina-grivtsova]] | Individual Contributor in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:46` | ecosystem-web |
| [[irina-grivtsova]] | claims method addresses | addiction, depression, anxiety, burnout | `sources/knowledge/media-documents/documents/stress-kills-how-to-bring-the-brain-back-to-normal-life/content.en.md:19` | media-documents |
| [[irina-grivtsova]] | proposes method for stress recovery | binaural rhythms | `sources/knowledge/media-documents/documents/stress-kills-how-to-bring-the-brain-back-to-normal-life/content.en.md:17` | media-documents |
| [[irina-grivtsova]] | collaborates with | [[denis-banchenko]] | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:43` | press |
| [[ivan-savelev]] | collaborator; assigned peer-review publication prep for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:307` | studies-hyperbolic-core |
| [[ivan-savelev]] | methodology review for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:484` | studies-hyperbolic-core |
| [[ivan-savelev]] | science director for | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:262` | studies-hyperbolic-applied |
| [[ivan-savelev]] | co-author of | [[pub-bci-neural-review]] | `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:27` | studies-inspira-drift-journal |
| [[ivan-savelev]] | co-author of | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | studies-inspira-drift-journal |
| [[ivan-savelev]] | co-author of | [[pub-reincarnation]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3` | studies-inspira-drift-journal |
| [[ivan-savelev]] | is Science Director and Editor-in-Chief of | [[asrp-science]] | `sources/research-hub/README.md:288` | research-hub |
| [[ivan-savelev]] | is project leader (CSO) of | [[pub-bci-neural-review]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p1` | research-hub |
| [[ivan-savelev]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[ivan-savelev]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[ivan-savelev]] | co-authored | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p1` | research-hub |
| [[ivan-savelev]] | role | CSO | `sources/website-content/tech/pages/team/content.en.md:26` | ecosystem-web |
| [[ivan-savelev]] | role | CSO; Senior Researcher DNA Resonance Research Foundation | `sources/ecosystem-map/whitepaper/README.md:76` | ecosystem-web |
| [[ivan-savelev]] | researched DNA resonance with | Maxim Myakyshev-Rempel | `sources/knowledge/media-documents/documents/path-of-knowledge-from-the-biophysics-of-neurons-to-the-mysteries-of-dna-and-dreams/content.en.md:19` | media-documents |
| [[ivan-savelev]] | collaborates with | [[denis-banchenko]] | `sources/knowledge/media-documents/documents/path-of-knowledge-from-the-biophysics-of-neurons-to-the-mysteries-of-dna-and-dreams/content.en.md:21` | media-documents |
| [[ivan-savelev]] | plans to test dream quality vs | dream awareness | `sources/knowledge/media-documents/documents/path-of-knowledge-from-the-biophysics-of-neurons-to-the-mysteries-of-dna-and-dreams/content.en.md:167` | media-documents |
| [[jinr-dubna]] | synthesized element 115 with | LLNL | `sources/research-hub/studies/uap-reverse-engineering/analysis/cross-archive-synthesis.md:15` | studies-uap |
| [[jinr-dubna]] | contradicts Lazar stability claim | [[bob-lazar]] | `sources/research-hub/studies/uap-reverse-engineering/dubna-element-115-analysis/analysis/lazar-dubna-connection.md:126` | studies-uap |
| [[jinr-dubna]] | serves as positive control for | element 115 | `sources/research-hub/studies/uap-reverse-engineering/osint-intelligence-analysis/analysis/uap-application.md:21` | studies-uap |
| [[jinr-dubna]] | institutional context for | [[uap-reverse-engineering]] | `sources/ecosystem-map/graph/README.md:98` | ecosystem-web |
| [[jinr-dubna]] | source of interview for | [[asrp-media]] | `sources/knowledge/media-documents/documents/dubna-against-or-together-with-area-s4-eg-g-and-its-successors-as-one-of-the-elements-of-the-global-project-on-reverse-e/content.en.md:13` | media-documents |
| [[jinr-dubna]] | synthesised element 115 (Moscovium) per article | [[bob-lazar]] | `sources/knowledge/media-documents/documents/dubna-against-or-together-with-area-s4-eg-g-and-its-successors-as-one-of-the-elements-of-the-global-project-on-reverse-e/content.en.md:9` | media-documents |
| [[kapusta-money]] | is described as rating substrate under | [[gfs-patent]] | `sources/research-hub/studies/global-forecasting-system/README.md:142` | studies-gfs-gms-dreams |
| [[kapusta-money]] | is implemented only as | integer users.balance gamification points | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:53` | studies-gfs-gms-dreams |
| [[kapusta-money]] | is not stated to run on | [[quantum-resistant-ledger]] | `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:198` | studies-gfs-gms-dreams |
| [[kapusta-money]] | intended native settlement/attestation substrate for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/KAPUSTA_INTEGRATION.md:31` | studies-axionetic-art |
| [[kapusta-money]] | has no live integration with | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/integrations/KAPUSTA_INTEGRATION.md:7` | studies-axionetic-art |
| [[kapusta-money]] | payment token in legacy flow | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/TECHNICAL_SPECIFICATION.md:94` | studies-axionetic-art |
| [[kapusta-money]] | is the reward cryptocurrency of | Dream Diary / dream-forecasting system | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p5` | research-hub |
| [[kapusta-money]] | will be emitted against consciousness states of participants of | [[gms]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[kapusta-money]] | is named in honour of | [[mykhailo-kapustin]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[kapusta-money]] | is based on | [[quantum-resistant-ledger]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[kapusta-money]] | settlement layer pegging SPR works for | [[asrp-art]] | `sources/ecosystem-map/whitepaper/README.md:176` | ecosystem-web |
| [[kapusta-money]] | mechanism documented in | [[gfs-patent]] | `sources/ecosystem-map/README.md:106` | ecosystem-web |
| [[kapusta-money]] | rating-system substrate of | [[gms]] | `sources/ecosystem-map/README.md:168` | ecosystem-web |
| [[kapustin-markers-algorithm]] | is claimed to be core of | [[gfs]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:25` | studies-gfs-gms-dreams |
| [[kapustin-markers-algorithm]] | is reused upstream in | [[gfs]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:113` | studies-gfs-gms-dreams |
| [[kapustin-markers-algorithm]] | is reused in | [[gfs]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/methods-glossary.md:34` | studies-gfs-gms-dreams |
| [[kazpatent]] | declared deemed withdrawn | PCT/KZ2026/000010 (internal No. 412362) | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-05-12_PCT_WithdrawalNotice_EN_RU.md:60` | patents |
| [[kazpatent]] | rejected adding trade name to title of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:99` | patents |
| [[kazpatent]] | rejected accelerated examination of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:254` | patents |
| [[kazpatent]] | examines on the merits | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:55` | patents |
| [[kazpatent]] | issued foreign-applicant notice for | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/translations/2026-05-18_ForeignApplicantNotice_EN_RU.md:14` | patents |
| [[kazpatent]] | identifies application as | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:42` | patents |
| [[kazpatent]] | requires appointment of a Kazakhstan patent attorney for | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:58` | patents |
| [[kazpatent]] | examines on the merits | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:114` | patents |
| [[kazpatent]] | requires appointment of a Kazakhstan patent attorney for | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/translations/2026-05-18_ForeignApplicantNotice_EN_RU.md:87` | patents |
| [[kazpatent]] | issued positive formal examination result for | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/translations/2025-12-11_PositiveFormalResult_EN_RU.md:14` | patents |
| [[kazpatent]] | assigned new working number to | [[drift-patent]] | `sources/research-hub/studies/asrp-drift/analysis/patent-kz-413554.md:28` | studies-inspira-drift-journal |
| [[kyryl-zmiienko]] | runs neural-network and multi-LLM analysis for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:290` | studies-hyperbolic-core |
| [[kyryl-zmiienko]] | analysed | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-platform/SPEC.md:362` | studies-hyperbolic-core |
| [[kyryl-zmiienko]] | hypothesis formulation and scientific analysis for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:483` | studies-hyperbolic-core |
| [[kyryl-zmiienko]] | AI/ML analysis for | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:264` | studies-hyperbolic-applied |
| [[kyryl-zmiienko]] | co-author of | [[pub-chrono-regulatory]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:7` | studies-inspira-drift-journal |
| [[kyryl-zmiienko]] | co-author of | [[pub-reincarnation]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3` | studies-inspira-drift-journal |
| [[kyryl-zmiienko]] | moderated | [[ecp-2026-04-04-session]] | `sources/research-hub/studies/uap-reverse-engineering/analysis/ecp_validation_report.md:40` | studies-uap |
| [[kyryl-zmiienko]] | designs ECP protocol for | [[uap-reverse-engineering]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:421` | studies-uap |
| [[kyryl-zmiienko]] | role | Senior AI Engineer | `sources/website-content/tech/pages/team/content.en.md:37` | ecosystem-web |
| [[kyryl-zmiienko]] | analysed raw data of | [[hyperbolic-blood-plasma]] | `sources/ecosystem-map/README.md:330` | ecosystem-web |
| [[kyryl-zmiienko]] | participated in | [[theta-hackathon-berlin]] | `sources/website-content/tech/pages/events/content.en.md:17` | ecosystem-web |
| [[kyryl-zmiienko]] | is AI/ML engineer at | ASRP | `sources/knowledge/arcanum12th-documents/documents/postroenie-infrastruktury-ai-agentov-tri-puti-ot-haosa-k-masshtabiruemym-sistemam/content.ru.md:1` | arcanum-docs-2 |
| [[lev-shishkin]] | contributed duration/depth methods to | [[banchenko-algorithm]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[lev-shishkin]] | techniques applied in | [[banchenko-algorithm]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/README.md:27` | research-hub |
| [[lev-shishkin]] | co-authored | [[pub-banchenko-market]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:8` | research-hub |
| [[lev-shishkin]] | co-authored | [[pub-dream-synchronisation]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[lev-shishkin]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[lev-shishkin]] | co-authored | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[lev-shishkin]] | Contributing Member in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:40` | ecosystem-web |
| [[linkedin-asrp-llc]] | highest-yield channel that opened | [[cortical-labs-outreach]] | `sources/ecosystem-map/README.md:737` | ecosystem-web |
| [[linkedin-asrp-second-company]] | status | skeleton (URLs unconfirmed) | `sources/ecosystem-map/graph/README.md:99` | ecosystem-web |
| [[mnemonic-dream-synchronization]] | is operationalised as | synchronous series viewing plus Telegram discussion | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p7` | research-hub |
| [[mykhailo-kapustin]] | is co-inventor of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:130` | patents |
| [[mykhailo-kapustin]] | is applicant and inventor of | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:110` | patents |
| [[mykhailo-kapustin]] | is applicant and inventor of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:140` | patents |
| [[mykhailo-kapustin]] | is the foreign co-applicant named in query on | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:50` | patents |
| [[mykhailo-kapustin]] | is applicant and co-inventor of | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:78` | patents |
| [[mykhailo-kapustin]] | is applicant of | [[gfs-patent]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:37` | patents |
| [[mykhailo-kapustin]] | provides IT/AI infrastructure for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:289` | studies-hyperbolic-core |
| [[mykhailo-kapustin]] | data infrastructure for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:482` | studies-hyperbolic-core |
| [[mykhailo-kapustin]] | authored 2023 tproger article describing precursor stack of | [[gfs]] | `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/MASTER_product.md:97` | studies-gfs-gms-dreams |
| [[mykhailo-kapustin]] | CTO of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:168` | studies-inspira-drift-journal |
| [[mykhailo-kapustin]] | author of | [[kapustin-markers-algorithm]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:62` | studies-inspira-drift-journal |
| [[mykhailo-kapustin]] | co-author of | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | studies-inspira-drift-journal |
| [[mykhailo-kapustin]] | is CTO and Director of AI and IT of | ASRP Research Hub | `sources/research-hub/README.md:289` | research-hub |
| [[mykhailo-kapustin]] | built and trained | [[kapustin-markers-algorithm]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[mykhailo-kapustin]] | co-authored | [[pub-dream-synchronisation]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[mykhailo-kapustin]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[mykhailo-kapustin]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[mykhailo-kapustin]] | co-authored | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p1` | research-hub |
| [[mykhailo-kapustin]] | role | CTO, Founder ASRP | `sources/website-content/tech/pages/team/content.en.md:15` | ecosystem-web |
| [[mykhailo-kapustin]] | featured author on | [[arcanum12th-education]] | `sources/website-content/arcanum12th/pages/landing/content.en.md:49` | ecosystem-web |
| [[mykhailo-kapustin]] | participated in | [[uap-proof-of-concept-berlin-2026]] | `sources/website-content/tech/pages/events/content.en.md:35` | ecosystem-web |
| [[mykhailo-kapustin]] | developed | [[arcanum12th-bot]] | `sources/knowledge/media-documents/documents/gadgets-for-lucid-dreaming-new-horizons-of-consciousness/content.en.md:69` | media-documents |
| [[mykhailo-kapustin]] | translates and edits articles for | [[asrp-media]] | `sources/knowledge/media-documents/documents/a-chance-shared-dream-led-to-a-unique-study-of-lucid-dreaming-the-personal-story-of-professor-v-b-dorokhov-a-member-of-t/content.en.md:39` | media-documents |
| [[mykhailo-kapustin]] | interviews organizers at | [[theta-hackathon-berlin]] | `sources/knowledge/media-documents/documents/innovating-at-blockjam-2025-an-interview-with-chang-cao/content.en.md:3` | media-documents |
| [[mykhailo-kapustin]] | represents ASRP as CTO | ASRP | `sources/press/press-mentions/how-does-artificial-intelligence-help-in-studying-lucid-dreams/article.en.md:93` | press |
| [[mykhailo-kapustin]] | CTO representing | ASRP | `sources/press/press-mentions/al-hulm-wal-ramz-kayf-talhim-al-ahlam-al-hayat-al-mubarmijin/article.en.md:5` | press |
| [[mykhailo-kapustin]] | author, CTO representing | ASRP | `sources/press/press-mentions/4-future-technologies-that-will-change-the-world/article.en.md:5` | press |
| [[mykhailo-kapustin]] | CTO ASRP | ASRP | `sources/press/press-mentions/from-side-project-to-scientific-research-the-road-to-real-innovation/article.en.md:9` | press |
| [[mykhailo-kapustin]] | translated/edited | [[denis-banchenko]] | `sources/press/press-mentions/alnwm-fy-lylt-shtwyh-aw-kyf-ttghlb-alaarq/article.en.md:128` | press |
| [[mykhailo-kapustin]] | translated/edited | insomnia article | `sources/press/press-mentions/al-arq-leys-hkma-madha-tf-al-lm-tstae-al-nwm/article.en.md:76` | press |
| [[mykhailo-kapustin]] | technical director; built AI model with Banchenko | [[pub-dream-synchronisation]] | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:109` | press |
| [[mykhailo-kapustin]] | is CTO of | Advanced Scientific Research Projects | `sources/knowledge/arcanum12th-documents/documents/how-to-integrate-google-adk-with-a-custom-interface-a-step-by-step-guide-with-examples/content.en.md:2` | arcanum-docs-1 |
| [[mykhailo-kapustin]] | publishes via | [[asrp-science]] | `sources/knowledge/arcanum12th-documents/documents/how-to-run-llms-locally-with-lm-studio-complete-guide-2026/content.en.md:460` | arcanum-docs-1 |
| [[mykhailo-kapustin]] | is CTO of | ASRP | `sources/knowledge/arcanum12th-documents/documents/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/content.en.md:1` | arcanum-docs-2 |
| [[mykhailo-kapustin]] | is Co-Founder and CTO of | ASRP | `sources/knowledge/arcanum12th-documents/documents/postroenie-infrastruktury-ai-agentov-tri-puti-ot-haosa-k-masshtabiruemym-sistemam/content.ru.md:1` | arcanum-docs-2 |
| [[mykhailo-kapustin]] | is CTO and co-founder of | ASRP holding | `sources/knowledge/arcanum12th-documents/documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/content.en.md:9` | arcanum-docs-2 |
| [[mykhailo-kapustin]] | publishes course on | [[arcanum12th-education]] | `sources/knowledge/arcanum12th-documents/documents/my-personal-exam-how-i-built-an-mvp-llm-agent-on-google-adk/content.en.md:83` | arcanum-docs-2 |
| [[nci-sbir-fy26]] | cancelled system-wide by | [[nci-nih]] | `sources/ecosystem-map/README.md:535` | ecosystem-web |
| [[neiry]] | EEG/neurointerface supplier integrated into | [[arcanum12th-education]] | `sources/website-content/tech/pages/collaborations/content.en.md:16` | ecosystem-web |
| [[nswc-ihd-outreach]] | triggered by analysis of | [[robert-cardillo]] | `sources/website-content/tech/pages/chronology/content.ru.md:121` | ecosystem-web |
| [[nswc-ihd-outreach]] | ASRP supplied repo references | [[uap-reverse-engineering]] | `sources/ecosystem-map/README.md:563` | ecosystem-web |
| [[olena-mutsalkhanova-yushchenko]] | co-authored | [[pub-banchenko-market]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:7` | research-hub |
| [[olena-mutsalkhanova-yushchenko]] | co-authored | [[pub-dream-synchronisation]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[olena-mutsalkhanova-yushchenko]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[olena-mutsalkhanova-yushchenko]] | Contributing Member in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:36` | ecosystem-web |
| [[osf]] | hosts framework preregistration for | [[hyperbolic-blood-plasma]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:153` | studies-inspira-drift-journal |
| [[osf]] | hosts non-public preregistration for | [[hyperbolic-saccharomyces]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:155` | studies-inspira-drift-journal |
| [[osnova-gmbh]] | listed partner of | [[asrp-tech]] | `sources/website-content/tech/pages/collaborations/content.en.md:34` | ecosystem-web |
| [[patrons]] | support link on study README (7 tiers) | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:114` | studies-daat-crystal |
| [[patrons]] | fund | [[researchgate-lab]] | `sources/ecosystem-map/whitepaper/README.md:7` | ecosystem-web |
| [[pub-banchenko-market]] | also names unrelated mechanism in | [[gms]] | `sources/research-hub/studies/banchenko-dream-research/banchenko-market-economics/analysis/MASTER_banchenko-market.md:18` | studies-gfs-gms-dreams |
| [[pub-banchenko-market]] | is | marketplace of tokenized consciousness states | `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:51` | studies-gfs-gms-dreams |
| [[pub-banchenko-market]] | uses NFT model | marketplace with author tokens | `sources/research-hub/studies/banchenko-dream-research/banchenko-market-economics/analysis/MASTER_banchenko-market.md:67` | studies-gfs-gms-dreams |
| [[pub-banchenko-market]] | has DOI | [[pub-banchenko-market]] | `sources/research-hub/studies/banchenko-dream-research/metadata.yaml:43` | studies-gfs-gms-dreams |
| [[pub-banchenko-market]] | is funding layer for | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/banchenko-market-economics/analysis/MASTER_banchenko-market.md:123` | studies-gfs-gms-dreams |
| [[pub-banchenko-market]] | earlier publication (2023) in project history | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/PATENT_TIMELINE.md:42` | studies-axionetic-art |
| [[pub-banchenko-market]] | was published in | Moscow Economic Journal | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:4` | research-hub |
| [[pub-banchenko-market]] | uses funding model | NFT marketplace with author tokens | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:32` | research-hub |
| [[pub-banchenko-market]] | belongs to study | [[banchenko-dream-research]] | `sources/research-hub/README.md:186` | research-hub |
| [[pub-banchenko-market]] | proposes | [[pub-banchenko-market]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:24` | research-hub |
| [[pub-banchenko-market]] | is the economic layer extended by | [[pub-gms-gfs-whitepaper]] | `sources/ecosystem-map/whitepaper/README.md:28` | ecosystem-web |
| [[pub-banchenko-market]] | published in | Moscow Economic Journal | `sources/knowledge/media-documents/documents/blockchain-nfts-and-science-the-growing-interest-in-the-topic-of-lucid-dreaming-and-the-formation-of-the-banchenko-marke/content.en.md:53` | media-documents |
| [[pub-banchenko-market]] | proposes four NFT business models | NFT marketplace | `sources/knowledge/media-documents/documents/blockchain-nfts-and-science-the-growing-interest-in-the-topic-of-lucid-dreaming-and-the-formation-of-the-banchenko-marke/content.en.md:47` | media-documents |
| [[pub-banchenko-market]] | discusses | [[banchenko-algorithm]] | `sources/knowledge/media-documents/documents/blockchain-nfts-and-science-the-growing-interest-in-the-topic-of-lucid-dreaming-and-the-formation-of-the-banchenko-marke/content.en.md:23` | media-documents |
| [[pub-banchenko-market]] | analyses market for | lucid-dream goods (herbal teas, cocoa, pillows, devices) | `sources/knowledge/media-documents/documents/blockchain-nfts-and-science-the-growing-interest-in-the-topic-of-lucid-dreaming-and-the-formation-of-the-banchenko-marke/content.en.md:27` | media-documents |
| [[pub-banchenko-market]] | presents | Lucid Dreams Market | `sources/press/press-mentions/how-does-artificial-intelligence-help-in-studying-lucid-dreams/article.en.md:65` | press |
| [[pub-banchenko-market]] | describes | Lucid Dreams Market | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:25` | press |
| [[pub-bci-neural-review]] | is presented as hardware foundation of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/docs/SCIENTIFIC_RESEARCH_DATABASE.md:51` | patents |
| [[pub-bci-neural-review]] | reviews (registry edge; PDF unread) | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/MASTER_asrp-drift.md:132` | studies-inspira-drift-journal |
| [[pub-bci-neural-review]] | reviews | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:51` | studies-inspira-drift-journal |
| [[pub-bci-neural-review]] | flagship own document, content unread, of | [[asrp-drift]] | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:157` | studies-inspira-drift-journal |
| [[pub-bci-neural-review]] | publication, year unresolved (2025 vs 2026) | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/PATENT_TIMELINE.md:58` | studies-axionetic-art |
| [[pub-bci-neural-review]] | has ResearchGate id | 396126506 | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/metadata.yaml:12` | research-hub |
| [[pub-bci-neural-review]] | is | ASRP research group report #1 (October 2025) | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/README.md:4` | research-hub |
| [[pub-bci-neural-review]] | is written around | [[asrp-drift]] | `sources/research-hub/README.md:243` | research-hub |
| [[pub-bci-neural-review]] | points to site | [[asrp-tech]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p1` | research-hub |
| [[pub-bci-neural-review]] | is issued by | [[association-of-sleep-research-projects]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p2` | research-hub |
| [[pub-bci-neural-review]] | links neurointerfaces to | dream recording | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p16` | research-hub |
| [[pub-bci-neural-review]] | surveys devices of | [[neiry]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p30` | research-hub |
| [[pub-bci-neural-review]] | surveys device | [[rebis]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p71` | research-hub |
| [[pub-bci-neural-review]] | status | Technical Report | `sources/ecosystem-map/whitepaper/README.md:52` | ecosystem-web |
| [[pub-chrono-regulatory]] | tests directionality of | [[channel-19-21-taxonomy]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:19` | studies-inspira-drift-journal |
| [[pub-chrono-regulatory]] | uses as exposure source | [[fbhfs-patent]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:27` | studies-inspira-drift-journal |
| [[pub-chrono-regulatory]] | reports results of | [[hyperbolic-blood-plasma]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:31` | studies-inspira-drift-journal |
| [[pub-chrono-regulatory]] | reports preliminary observations of | [[hyperbolic-plants]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:79` | studies-inspira-drift-journal |
| [[pub-chrono-regulatory]] | reports results of | [[hyperbolic-saccharomyces]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:57` | studies-inspira-drift-journal |
| [[pub-dream-synchronisation]] | is presented as foundational method of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/docs/SCIENTIFIC_RESEARCH_DATABASE.md:21` | patents |
| [[pub-dream-synchronisation]] | analysed dreams with | [[mykhailo-kapustin]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:42` | studies-gfs-gms-dreams |
| [[pub-dream-synchronisation]] | has DOI | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/metadata.yaml:34` | studies-gfs-gms-dreams |
| [[pub-dream-synchronisation]] | has OSF preprint | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:10` | studies-gfs-gms-dreams |
| [[pub-dream-synchronisation]] | hypothesizes | Hive collective consciousness (min. 7 individuals) | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p6` | research-hub |
| [[pub-dream-synchronisation]] | was published in | International Internal Medicine Journal (Opast) | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[pub-dream-synchronisation]] | was published by | Opast Group LLC | `sources/research-hub/reports/banchenko-dream-synchronization/README.md:6` | research-hub |
| [[pub-dream-synchronisation]] | defines | Tag-Meme | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p6` | research-hub |
| [[pub-dream-synchronisation]] | was analysed with | [[arcanum12th-education]] | `sources/research-hub/reports/banchenko-dream-synchronization/README.md:30` | research-hub |
| [[pub-dream-synchronisation]] | belongs to study | [[banchenko-dream-research]] | `sources/research-hub/README.md:185` | research-hub |
| [[pub-dream-synchronisation]] | applies | [[blokhin-dreaming-cell]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p16` | research-hub |
| [[pub-dream-synchronisation]] | defines | [[kapustin-markers-algorithm]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p8` | research-hub |
| [[pub-dream-synchronisation]] | is deposited at | [[osf]] | `sources/research-hub/reports/banchenko-dream-synchronization/metadata.yaml:18` | research-hub |
| [[pub-dream-synchronisation]] | builds on | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p2` | research-hub |
| [[pub-dream-synchronisation]] | methodology later formalised in | [[pub-gms-gfs-whitepaper]] | `sources/ecosystem-map/whitepaper/README.md:38` | ecosystem-web |
| [[pub-dream-synchronisation]] | authored by | [[tatyana-burilova]] | `sources/ecosystem-map/whitepaper/README.md:33` | ecosystem-web |
| [[pub-dream-synchronisation]] | conceptual source (cell concept) discussed in | [[ilya-blokhin]] | `sources/knowledge/media-documents/documents/this-is-augmented-reality-ilya-sergeyevich-blokhin-talks-about-the-incredible-possibilities-that-studying-dreams-and-luc/content.en.md:29` | media-documents |
| [[pub-dream-synchronisation]] | synchronized dream elements in group of | 7 people | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:109` | press |
| [[pub-dream-synchronisation]] | uses | [[kapustin-markers-algorithm]] | `sources/press/press-mentions/from-side-project-to-scientific-research-the-road-to-real-innovation/article.en.md:21` | press |
| [[pub-dream-synchronisation]] | preprinted on | [[osf]] | `sources/press/press-mentions/will-brainwave-synchronization-allow-for-shared-dreaming/article.en.md:13` | press |
| [[pub-dream-synchronisation]] | has conceptual precursor in | What Are Dreams course fragment | `sources/knowledge/arcanum12th-documents/documents/what-are-dreams-a-fragment-of-the-course-the-art-of-dreaming-first-gates-first-lecture-first-cycle-part-one-bi/content.ru.md:7` | arcanum-docs-2 |
| [[pub-forecasting-banchenko-technology]] | has DOI / venue | Japan Journal of Research | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:16` | studies-gfs-gms-dreams |
| [[pub-forecasting-banchenko-technology]] | means dream bundle here but forecasting methodology in | [[gfs]] | `sources/research-hub/studies/banchenko-dream-research/analysis/cross-track-synthesis.md:74` | studies-gfs-gms-dreams |
| [[pub-forecasting-banchenko-technology]] | specifies | [[kapustin-markers-algorithm]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jjr-forecasting.md:17` | studies-gfs-gms-dreams |
| [[pub-forecasting-banchenko-technology]] | DOI 10.33425/2690-8077.1119 historically misattributed to | [[pub-inspira-x-validation]] | `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:25` | studies-inspira-drift-journal |
| [[pub-forecasting-banchenko-technology]] | defines | Beacons of Time | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p8` | research-hub |
| [[pub-forecasting-banchenko-technology]] | hypothesizes brain interaction with | Hyperbolic field (H-field) | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p12` | research-hub |
| [[pub-forecasting-banchenko-technology]] | was published in | Japan Journal of Research | `sources/research-hub/reports/forecasting-banchenko-technology/README.md:3` | research-hub |
| [[pub-forecasting-banchenko-technology]] | cites course material of | [[arcanum12th-education]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p15` | research-hub |
| [[pub-forecasting-banchenko-technology]] | cites interviews of | [[asrp-media]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[pub-forecasting-banchenko-technology]] | is linked to study | [[gfs]] | `sources/research-hub/README.md:184` | research-hub |
| [[pub-forecasting-banchenko-technology]] | introduces | [[gfs]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p11` | research-hub |
| [[pub-forecasting-banchenko-technology]] | builds on | [[pub-banchenko-market]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p14` | research-hub |
| [[pub-forecasting-banchenko-technology]] | builds on | [[pub-dream-synchronisation]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p2` | research-hub |
| [[pub-forecasting-banchenko-technology]] | has DOI | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/metadata.yaml:7` | research-hub |
| [[pub-forecasting-banchenko-technology]] | builds on | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p2` | research-hub |
| [[pub-forecasting-banchenko-technology]] | has DOI | DOI 10.33425/2690-8077.1119 | `sources/ecosystem-map/whitepaper/README.md:55` | ecosystem-web |
| [[pub-forecasting-banchenko-technology]] | has authors | [[denis-banchenko]] | `sources/knowledge/arcanum12th-documents/documents/docling-in-working-with-texts-languages-and-knowledge/content.en.md:85` | arcanum-docs-1 |
| [[pub-forecasting-banchenko-technology]] | has authors | [[mykhailo-kapustin]] | `sources/knowledge/arcanum12th-documents/documents/docling-in-working-with-texts-languages-and-knowledge/content.en.md:86` | arcanum-docs-1 |
| [[pub-gms-gfs-whitepaper]] | has authors | Banchenko, Kapustin, Bilovodenko, Ovseannicova, Savelev, Sepehri, Grivtsova | `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:27` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | has DOI / venue | Journal of Investment Banking and Finance | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:15` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | PDF is stored in repo of | [[asrp-art]] | `sources/research-hub/studies/gms/analysis/whitepaper-figures.md:25` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | is shared with | [[gfs]] | `sources/research-hub/studies/gms/metadata.yaml:36` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | describes | [[gms]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jibf-whitepaper.md:16` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | introduces | [[kapusta-money]] | `sources/research-hub/studies/global-forecasting-system/methodology-papers/analysis/paper-jibf-whitepaper.md:32` | studies-gfs-gms-dreams |
| [[pub-gms-gfs-whitepaper]] | 2025 publication in project history | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/PATENT_TIMELINE.md:48` | studies-axionetic-art |
| [[pub-gms-gfs-whitepaper]] | was published in | Journal of Investment, Banking and Finance (Opast) | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[pub-gms-gfs-whitepaper]] | proposes hypothesis | Quantum intelligence | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p15` | research-hub |
| [[pub-gms-gfs-whitepaper]] | reports operational dream-collecting Telegram bot | [[arcanum12th-bot]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[pub-gms-gfs-whitepaper]] | reports lucid-dreaming school | [[arcanum12th-education]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[pub-gms-gfs-whitepaper]] | reports media platform | [[asrp-media]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[pub-gms-gfs-whitepaper]] | announces launch of | [[asrp-science]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | research-hub |
| [[pub-gms-gfs-whitepaper]] | is the paper of studies | [[gfs]] | `sources/research-hub/README.md:182` | research-hub |
| [[pub-gms-gfs-whitepaper]] | describes architecture of | [[gfs]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/README.md:27` | research-hub |
| [[pub-gms-gfs-whitepaper]] | is the paper of studies | [[gms]] | `sources/research-hub/README.md:182` | research-hub |
| [[pub-gms-gfs-whitepaper]] | describes architecture of | [[gms]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/README.md:26` | research-hub |
| [[pub-gms-gfs-whitepaper]] | defines | [[mental-object]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p10` | research-hub |
| [[pub-gms-gfs-whitepaper]] | is a continuation of | [[pub-banchenko-market]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[pub-gms-gfs-whitepaper]] | introduces concept | [[pub-banchenko-market]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/README.md:28` | research-hub |
| [[pub-gms-gfs-whitepaper]] | builds on | [[pub-dream-synchronisation]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p9` | research-hub |
| [[pub-gms-gfs-whitepaper]] | builds on | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p4` | research-hub |
| [[pub-gms-gfs-whitepaper]] | has DOI | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/metadata.yaml:13` | research-hub |
| [[pub-gms-gfs-whitepaper]] | cites | [[pub-grivtsova-stress]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p9` | research-hub |
| [[pub-gms-gfs-whitepaper]] | builds on | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p9` | research-hub |
| [[pub-gms-gfs-whitepaper]] | published in | Journal of Investment Banking and Finance | `sources/ecosystem-map/whitepaper/README.md:17` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | section mapped to product | [[daat-crystal]] | `sources/ecosystem-map/whitepaper/README.md:141` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | authored by | [[denis-banchenko]] | `sources/ecosystem-map/whitepaper/README.md:13` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | section mapped to product | [[gfs]] | `sources/ecosystem-map/whitepaper/README.md:140` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | peer-reviewed rationale for | [[gms]] | `sources/website-content/tech/pages/chronology/content.ru.md:70` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | section mapped to product | [[kapusta-money]] | `sources/ecosystem-map/whitepaper/README.md:142` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | has DOI registered at | [[osf]] | `sources/ecosystem-map/whitepaper/README.md:18` | ecosystem-web |
| [[pub-gms-gfs-whitepaper]] | proposes | [[quantum-resistant-ledger]] | `sources/ecosystem-map/whitepaper/README.md:87` | ecosystem-web |
| [[pub-grivtsova-stress]] | provides preparation protocols for | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/docs/SCIENTIFIC_RESEARCH_DATABASE.md:36` | patents |
| [[pub-grivtsova-stress]] | was published in | American Journal of Medical and Clinical Research & Reviews | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p1` | research-hub |
| [[pub-grivtsova-stress]] | describes method | EEG-to-audio conversion | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p3` | research-hub |
| [[pub-grivtsova-stress]] | is deposited at | [[osf]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/README.md:9` | research-hub |
| [[pub-grivtsova-stress]] | cites | [[pub-banchenko-market]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p14` | research-hub |
| [[pub-grivtsova-stress]] | builds on | [[pub-dream-synchronisation]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p3` | research-hub |
| [[pub-grivtsova-stress]] | cites | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p14` | research-hub |
| [[pub-grivtsova-stress]] | has DOI | [[pub-grivtsova-stress]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/metadata.yaml:18` | research-hub |
| [[pub-grivtsova-stress]] | builds on | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p3` | research-hub |
| [[pub-grivtsova-stress]] | draws its sample from | [[strategy-medical-center]] | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p6` | research-hub |
| [[pub-grivtsova-stress]] | applied in | [[gfs]] | `sources/ecosystem-map/whitepaper/README.md:54` | ecosystem-web |
| [[pub-inspira-x-validation]] | compares Inspira-X mode against | Buteyko / VEDB breathing | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:115` | studies-inspira-drift-journal |
| [[pub-inspira-x-validation]] | said to validate respiratory biosensor within | [[daat-crystal]] | `sources/research-hub/studies/inspira-x/clinical-validation/analysis/MASTER_clinical-validation.md:37` | studies-inspira-drift-journal |
| [[pub-inspira-x-validation]] | validates | [[inspira-x]] | `sources/research-hub/studies/inspira-x/product-and-hardware/analysis/MASTER_inspira-x-product.md:118` | studies-inspira-drift-journal |
| [[pub-inspira-x-validation]] | is sole external-validation anchor of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/analysis/ecosystem-relations.md:151` | studies-inspira-drift-journal |
| [[pub-inspira-x-validation]] | evaluates | [[inspira-x]] | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:27` | studies-inspira-drift-journal |
| [[pub-inspira-x-validation]] | published in | [[asrp-science]] | `sources/research-hub/README.md:180` | research-hub |
| [[pub-inspira-x-validation]] | is self-published via | [[asrp-science]] | `sources/research-hub/metadata.yaml:216` | research-hub |
| [[pub-inspira-x-validation]] | is the paper of study | [[inspira-x]] | `sources/research-hub/README.md:180` | research-hub |
| [[pub-inspira-x-validation]] | is mirrored at | journal/documents/inspira-x | `sources/research-hub/metadata.yaml:217` | research-hub |
| [[pub-inspira-x-validation]] | published (2025–2026) for | [[inspira-x]] | `sources/website-content/tech/pages/chronology/content.ru.md:129` | ecosystem-web |
| [[pub-lucid-dreaming-induction]] | uses for verification | 7 Tholey / Klartraum criteria, no EEG | `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:19` | studies-gfs-gms-dreams |
| [[pub-lucid-dreaming-induction]] | is induction precondition for | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:88` | studies-gfs-gms-dreams |
| [[pub-lucid-dreaming-induction]] | has DOI | [[pub-lucid-dreaming-induction]] | `sources/research-hub/studies/banchenko-dream-research/metadata.yaml:25` | studies-gfs-gms-dreams |
| [[pub-lucid-dreaming-induction]] | was published in | Brain and Nerves (ISSN 2515-012X) | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[pub-lucid-dreaming-induction]] | affiliates all authors with | [[association-of-sleep-research-projects]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[pub-lucid-dreaming-induction]] | defines | [[banchenko-algorithm]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p4` | research-hub |
| [[pub-lucid-dreaming-induction]] | belongs to study | [[banchenko-dream-research]] | `sources/research-hub/README.md:187` | research-hub |
| [[pub-lucid-dreaming-induction]] | has Stream-1 counterpart | lucid-dreams-course | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/README.md:10` | research-hub |
| [[pub-lucid-dreaming-induction]] | defines framework | [[banchenko-algorithm]] | `sources/ecosystem-map/whitepaper/README.md:58` | ecosystem-web |
| [[pub-lucid-dreaming-induction]] | first canonical study, scientific basis for | [[gfs]] | `sources/website-content/tech/pages/chronology/content.ru.md:22` | ecosystem-web |
| [[pub-lucid-dreaming-induction]] | published in | journal "Brain and Nerves" | `sources/knowledge/media-documents/documents/dream-dictionary-of-the-21st-century-artificial-intelligence-and-dream-interpretation-how-ai-reveals-the-meaning-of-drea/content.en.md:1` | media-documents |
| [[pub-lucid-dreaming-induction]] | developed with | [[lev-shishkin]] | `sources/knowledge/media-documents/documents/the-banchenko-algorithm-a-method-for-stimulating-lucid-dreaming-that-has-a-positive-impact-on-health/content.en.md:1` | media-documents |
| [[pub-lucid-dreaming-induction]] | cited as proof of neuroplasticity | [[banchenko-algorithm]] | `sources/press/press-mentions/4-future-technologies-that-will-change-the-world/article.en.md:29` | press |
| [[pub-lucid-dreaming-induction]] | finds programmers among leaders in lucid dream induction | programmers | `sources/press/press-mentions/al-hulm-wal-ramz-kayf-talhim-al-ahlam-al-hayat-al-mubarmijin/article.en.md:15` | press |
| [[pub-reincarnation]] | invokes inter-brain circuit hypothesis of | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:15` | studies-inspira-drift-journal |
| [[pub-reincarnation]] | incorporates academic UAP literature relevant to | [[uap-reverse-engineering]] | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:15` | studies-inspira-drift-journal |
| [[pub-reincarnation]] | is self-published via | [[asrp-science]] | `sources/research-hub/metadata.yaml:218` | research-hub |
| [[pub-reincarnation]] | is mirrored at | journal/documents/reincarnation-interdisciplinary-research | `sources/research-hub/metadata.yaml:222` | research-hub |
| [[qtdsa]] | measurement core specified as | FPGA + TDC | `sources/research-hub/studies/qtdsa/README.md:132` | studies-hyperbolic-applied |
| [[qtdsa]] | reference system specified as | GPSDO / rubidium standard | `sources/research-hub/studies/qtdsa/README.md:140` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | PLFM RADAR | `sources/research-hub/studies/qtdsa/README.md:361` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | [[asrp-art]] | `sources/research-hub/studies/qtdsa/README.md:359` | studies-hyperbolic-applied |
| [[qtdsa]] | concept/design-stage project of | [[asrp-too-pnir-kazakhstan]] | `sources/research-hub/studies/qtdsa/README.md:387` | studies-hyperbolic-applied |
| [[qtdsa]] | has no IP basis in | [[fbhfs-patent]] | `sources/research-hub/studies/qtdsa/README.md:369` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | [[hyperbolic-agricultural]] | `sources/research-hub/studies/qtdsa/README.md:356` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/qtdsa/README.md:357` | studies-hyperbolic-applied |
| [[qtdsa]] | explicitly contrasted with Hyperbolic Field / consciousness-cluster studies | [[hyperbolic-field-platform]] | `sources/research-hub/studies/qtdsa/README.md:334` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/qtdsa/README.md:358` | studies-hyperbolic-applied |
| [[qtdsa]] | not tied to any filing at | [[kazpatent]] | `sources/research-hub/studies/qtdsa/README.md:334` | studies-hyperbolic-applied |
| [[qtdsa]] | solicits support via | [[patrons]] | `sources/research-hub/studies/qtdsa/README.md:25` | studies-hyperbolic-applied |
| [[qtdsa]] | lists as related repository | [[uap-reverse-engineering]] | `sources/research-hub/studies/qtdsa/README.md:360` | studies-hyperbolic-applied |
| [[quantum-resistant-ledger]] | is tokenization ledger for | [[mental-object]] | `sources/research-hub/studies/gms/analysis/gms-whitepaper-elements.md:64` | studies-gfs-gms-dreams |
| [[rebis]] | is credited as partner of | [[gms]] | `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:252` | studies-gfs-gms-dreams |
| [[rebis]] | partner on project | [[asrp-art]] | `sources/website-content/tech/pages/collaborations/content.en.md:27` | ecosystem-web |
| [[rebis]] | partner on project | [[gms]] | `sources/website-content/tech/pages/collaborations/content.en.md:27` | ecosystem-web |
| [[research-grants]] | outbound targets | [[michael-j-fox-foundation]] | `sources/ecosystem-map/graph/MONEY_FLOW.md:28` | ecosystem-web |
| [[robert-cardillo]] | is NOT same person as NSWCIHD author | [[nswc-ihd]] | `sources/research-hub/studies/uap-reverse-engineering/uap-scientific-publications/sources/cardillo-2026-langley-investigation.md:3` | studies-uap |
| [[stanford-university]] | third-party source of archived data in | RAW_DATA archive | `sources/research-hub/studies/hyperbolic-emitter-programs/RAW_DATA/README.md:46` | studies-hyperbolic-applied |
| [[strategy-medical-center]] | partner on project | [[arcanum12th-education]] | `sources/website-content/tech/pages/collaborations/content.en.md:22` | ecosystem-web |
| [[strategy-medical-center]] | led by | [[irina-grivtsova]] | `sources/website-content/tech/pages/collaborations/content.en.md:21` | ecosystem-web |
| [[tatyana-burilova]] | reviewed lesson M1-U2 | extrasensory-course | `sources/courses-hub/courses/extrasensory/docs/reviews/2026-09-07-verification.md:8` | courses-school |
| [[tatyana-burilova]] | co-author of | lucid-dreams-course | `sources/courses-hub/courses/lucid-dreams/knowledge/transcripts/README.md:9` | courses-school |
| [[tatyana-burilova]] | co-authored | [[pub-banchenko-market]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:8` | research-hub |
| [[tatyana-burilova]] | co-authored | [[pub-dream-synchronisation]] | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | research-hub |
| [[tatyana-burilova]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[tatyana-burilova]] | co-authored | [[pub-lucid-dreaming-induction]] | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | research-hub |
| [[tatyana-burilova]] | Supporting Donor in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:31` | ecosystem-web |
| [[tatyana-burilova]] | authored article for | [[asrp-media]] | `sources/knowledge/media-documents/documents/a-chance-shared-dream-led-to-a-unique-study-of-lucid-dreaming-the-personal-story-of-professor-v-b-dorokhov-a-member-of-t/content.en.md:37` | media-documents |
| [[temporal-desynchronization]] | communicated to | [[garry-nolan]] | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:60` | studies-hyperbolic-core |
| [[temporal-desynchronization]] | reading of blood-plasma work communicated to | [[stanford-university]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:57` | studies-hyperbolic-core |
| [[temporal-desynchronization]] | made formally tractable by | [[three-dimensional-time]] | `sources/ecosystem-map/README.md:348` | ecosystem-web |
| [[temporal-desynchronization]] | draws on | Vladimir Chernobrov hypothesis | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:57` | arcanum-docs-2 |
| [[tesla-business-program]] | granted to | [[asrp-llc-florida]] | `sources/website-content/tech/pages/chronology/content.ru.md:83` | ecosystem-web |
| [[tesla-business-program]] | accreditation presented as partnership on | [[asrp-tech]] | `sources/website-content/tech/pages/collaborations/content.en.md:37` | ecosystem-web |
| [[theta-hackathon-berlin]] | win claim is contradicted by | Devpost page | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:81` | studies-gfs-gms-dreams |
| [[theta-hackathon-berlin]] | produced | gfs v0.1.0 MVP | `sources/research-hub/studies/global-forecasting-system/product-and-build/analysis/hackathon-theta-eurocon.md:49` | studies-gfs-gms-dreams |
| [[three-dimensional-time]] | external theoretical support for | [[temporal-desynchronization]] | `sources/ecosystem-map/whitepaper/README.md:191` | ecosystem-web |
| [[uap-course-agent-team]] | started as | 14-agent team | `sources/courses-hub/courses/uap-reverse-engineering/agents/improvement-log.md:14` | courses-science |
| [[uap-course-agent-team]] | registry declares size | 52 agents | `sources/courses-hub/courses/uap-reverse-engineering/agents/registry.yaml:13` | courses-science |
| [[uap-course-agent-team]] | modelled on | Oncology_Treatment_Practical_Research | `sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:14` | courses-science |
| [[uap-course-agent-team]] | covers KZ/PCT portfolio via | [[asrp-too-pnir-kazakhstan]] | `sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:90` | courses-science |
| [[uap-course-agent-team]] | modelled on | prp-happiness-formula-course | `sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:13` | courses-science |
| [[uap-course-agent-team]] | builds | [[uap-reverse-engineering]] | `sources/courses-hub/courses/uap-reverse-engineering/agents/README.md:5` | courses-science |
| [[uap-course-agent-team]] | has no public catalog card on | [[arcanum12th-education]] | `sources/website-content/arcanum12th/README.md:99` | ecosystem-web |
| [[uap-reverse-engineering]] | has track | [[bob-lazar]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:95` | studies-uap |
| [[uap-reverse-engineering]] | declares outreach node | [[doe-los-alamos]] | `sources/research-hub/studies/uap-reverse-engineering/graph/README.md:109` | studies-uap |
| [[uap-reverse-engineering]] | states no patent basis | [[fbhfs-patent]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:554` | studies-uap |
| [[uap-reverse-engineering]] | declares patent node | [[fbhfs-patent]] | `sources/research-hub/studies/uap-reverse-engineering/graph/README.md:111` | studies-uap |
| [[uap-reverse-engineering]] | declares person node | [[garry-nolan]] | `sources/research-hub/studies/uap-reverse-engineering/graph/README.md:108` | studies-uap |
| [[uap-reverse-engineering]] | links as sibling to | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:579` | studies-uap |
| [[uap-reverse-engineering]] | has track | [[jinr-dubna]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:97` | studies-uap |
| [[uap-reverse-engineering]] | plans preregistration at | [[osf]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:545` | studies-uap |
| [[uap-reverse-engineering]] | places ECP artifact in | temporal category | `sources/research-hub/studies/uap-reverse-engineering/analysis/uap-taxonomy.md:70` | studies-uap |
| [[uap-reverse-engineering]] | declares theory anchors | [[three-dimensional-time]] | `sources/research-hub/studies/uap-reverse-engineering/graph/README.md:113` | studies-uap |
| [[uap-reverse-engineering]] | pairs with course on | [[uap-course-agent-team]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:390` | studies-uap |
| [[uap-reverse-engineering]] | has track | [[vadim-chernobrov]] | `sources/research-hub/studies/uap-reverse-engineering/README.md:96` | studies-uap |
| [[uap-reverse-engineering]] | grades ECP session as L0 author model | ECP | `sources/courses-hub/courses/uap-reverse-engineering/knowledge/research/archive-taxonomy-synthesis.md:26` | courses-science |
| [[uap-reverse-engineering]] | plans module on | ECP | `sources/courses-hub/courses/uap-reverse-engineering/modules/README.md:37` | courses-science |
| [[uap-reverse-engineering]] | is course on platform | [[arcanum12th-education]] | `sources/courses-hub/courses/uap-reverse-engineering/README.md:19-21` | courses-science |
| [[uap-reverse-engineering]] | is top of ladder for | [[arcanum12th-education]] | `sources/courses-hub/courses/uap-reverse-engineering/AGENTS.md:14` | courses-science |
| [[uap-reverse-engineering]] | explicitly disclaims | extraterrestrial origin | `sources/courses-hub/courses/uap-reverse-engineering/README.md:147` | courses-science |
| [[uap-reverse-engineering]] | course derives lesson from study archive | [[uap-reverse-engineering]] | `sources/courses-hub/courses/uap-reverse-engineering/knowledge/research/archive-taxonomy-synthesis.md:7` | courses-science |
| [[uap-reverse-engineering]] | has study repo | [[uap-reverse-engineering]] | `sources/research-hub/.gitmodules:12` | research-hub |
| [[uap-reverse-engineering]] | framed in decks as | archival/research methodology | `sources/knowledge/presentations/notes/generation-summary-2026-06-29.md:77` | ecosystem-web |
| [[uap-reverse-engineering]] | to be presented as | cautious research and archival methodology | `sources/knowledge/presentations/plans/presentation-roadmap.md:113` | ecosystem-web |
| [[uap-reverse-engineering]] | positioned with | explicit disclaimers | `sources/knowledge/presentations/notes/subagent-workstreams-2026-06-29.md:55` | ecosystem-web |
| [[uap-reverse-engineering]] | first federal reader (self-reported) | [[us-doe-lanl]] | `sources/ecosystem-map/README.md:501` | ecosystem-web |
| [[uap-reverse-engineering]] | cross-references field data of | [[vadim-chernobrov]] | `sources/ecosystem-map/README.md:517` | ecosystem-web |
| [[uspto-copyright-office]] | registered copyright for | [[body-food-system]] | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:32` | patents |
| [[uspto-copyright-office]] | registered copyright for | [[gfs]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:102` | patents |
| [[vadim-chernobrov]] | ran micro-temporal experiments | Lovondatr | `sources/research-hub/studies/uap-reverse-engineering/analysis/cross-archive-synthesis.md:29` | studies-uap |
| [[vadim-chernobrov]] | developed | Lovondatr | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/README.md:3` | studies-uap |
| [[vadim-chernobrov]] | patent application discontinued | RU 2003110067 | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/README.md:224` | studies-uap |
| [[vadim-chernobrov]] | does not state | hyperbolic geometry | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/analysis/topical/16_krugi_topical.md:343` | studies-uap |
| [[vadim-chernobrov]] | is canonical narrative of | parallel-reality and temporal categories | `sources/research-hub/studies/uap-reverse-engineering/analysis/uap-taxonomy.md:57` | studies-uap |
| [[vadim-chernobrov]] | reports physiological | [[temporal-desynchronization]] | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/analysis/topical/11_12_topical.md:188` | studies-uap |
| [[vadim-chernobrov]] | states time is | [[three-dimensional-time]] | `sources/research-hub/studies/uap-reverse-engineering/chernobrov-archive/analysis/topical/11_12_topical.md:220` | studies-uap |
| [[valeria-ovseannicova]] | is co-inventor of | [[axionetic-patent]] | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:130` | patents |
| [[valeria-ovseannicova]] | is applicant and inventor of | [[biophotonic-patent]] | `github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent/README.md:108` | patents |
| [[valeria-ovseannicova]] | is inventor (not applicant) of | [[drift-patent]] | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/README.md:138` | patents |
| [[valeria-ovseannicova]] | is applicant and co-inventor of | [[fbhfs-patent]] | `github.com/denisbanchenko/Kazpatent_Fractal_Biomedical_System_Patent/README.md:76` | patents |
| [[valeria-ovseannicova]] | is applicant of | [[gfs-patent]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:37` | patents |
| [[valeria-ovseannicova]] | is applicant and inventor of | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/README.md:61` | patents |
| [[valeria-ovseannicova]] | is named applicant in notice for | [[inspira-x-patent]] | `github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent/translations/2025-12-11_PositiveFormalResult_EN_RU.md:32` | patents |
| [[valeria-ovseannicova]] | chief researcher and methodology author of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:287` | studies-hyperbolic-core |
| [[valeria-ovseannicova]] | reproduced effect of | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-platform/analysis/MASTER_platform-synthesis.md:42` | studies-hyperbolic-core |
| [[valeria-ovseannicova]] | chief researcher of | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:479` | studies-hyperbolic-core |
| [[valeria-ovseannicova]] | confirmed label semantics for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:21` | studies-hyperbolic-core |
| [[valeria-ovseannicova]] | chief researcher and head of experimental work of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:261` | studies-hyperbolic-applied |
| [[valeria-ovseannicova]] | single operator reproducing plasma effect in | [[hyperbolic-blood-plasma]] | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:41` | studies-inspira-drift-journal |
| [[valeria-ovseannicova]] | chief biomedical engineer of | [[inspira-x]] | `sources/research-hub/studies/inspira-x/README.md:169` | studies-inspira-drift-journal |
| [[valeria-ovseannicova]] | co-author of | [[pub-bci-neural-review]] | `sources/research-hub/studies/asrp-drift/analysis/bci-technical-review.md:27` | studies-inspira-drift-journal |
| [[valeria-ovseannicova]] | first author of | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | studies-inspira-drift-journal |
| [[valeria-ovseannicova]] | coordinates protocol design and EEG/GSR glove integration | [[hyperbolic-daat-crystal]] | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:769` | studies-daat-crystal |
| [[valeria-ovseannicova]] | is project leader (CBO) of | [[pub-bci-neural-review]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p1` | research-hub |
| [[valeria-ovseannicova]] | is listed author of | [[pub-bci-neural-review]] | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/metadata.yaml:15` | research-hub |
| [[valeria-ovseannicova]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[valeria-ovseannicova]] | role | CBE, Founder ASRP | `sources/website-content/tech/pages/team/content.en.md:8` | ecosystem-web |
| [[valeria-ovseannicova]] | reproduced protocol of | [[hyperbolic-blood-plasma]] | `sources/ecosystem-map/README.md:504` | ecosystem-web |
| [[valeria-ovseannicova]] | linked channel | [[telegram-electronics-md]] | `sources/website-content/tech/pages/team/content.en.md:11` | ecosystem-web |
| [[valeria-ovseannicova]] | linked channel | [[tiktok-ovseannikova]] | `sources/website-content/tech/pages/team/content.en.md:12` | ecosystem-web |
| [[valeria-ovseannicova]] | co-author of | [[asrp-art]] | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:7` | media-documents |
| [[valeria-ovseannicova]] | leads | ASRP Department of Biomedical Research | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:3` | arcanum-docs-2 |
| [[vidrush]] | AI production layer of content factory feeding | [[dohoo]] | `sources/ecosystem-map/README.md:715` | ecosystem-web |
| [[vlada-bilovodenko]] | co-authored | [[pub-forecasting-banchenko-technology]] | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | research-hub |
| [[vlada-bilovodenko]] | co-authored | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | research-hub |
| [[vlada-bilovodenko]] | role | Co-Founder & CRO | `sources/ecosystem-map/whitepaper/README.md:75` | ecosystem-web |
| [[vlada-bilovodenko]] | Major Benefactor in | [[patrons]] | `sources/website-content/tech/pages/patrons/content.en.md:26` | ecosystem-web |
| [[woolf-university]] | listed partner of | [[asrp-tech]] | `sources/website-content/tech/pages/collaborations/content.en.md:31` | ecosystem-web |
| ADAM_KADMON reference field | baseline calibration used to normalise | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/REFERENCE_FIELDS/ADAM_KADMON/README.md:13` | studies-hyperbolic-applied |
| ASRP | developed AI dream-research model based on | [[pub-lucid-dreaming-induction]] | `sources/press/press-mentions/how-does-artificial-intelligence-help-in-studying-lucid-dreams/article.en.md:9` | press |
| ASRP Agents Hierarchy | agent roles executed design audit of | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/docs/UX_REVIEW.md:13` | studies-hyperbolic-applied |
| ASRP Board of Directors | also board of | [[association-of-sleep-research-projects]] | `sources/website-content/tech/pages/about/content.en.md:25` | ecosystem-web |
| ASRP Science-LLM v0.5 | analytical system for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:4` | studies-hyperbolic-core |
| Advanced Scientific Research Projects (international holding) | originated concept | [[body-food-system]] | `sources/press/press-mentions/halatan-haqiqatan-min-bahth-ghyr-najih-an-estithmarat/article.en.md:24` | press |
| Alexandr Ovseannicov | co-author of | [[pub-inspira-x-validation]] | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | studies-inspira-drift-journal |
| Anna Budanova | participated in | [[banchenko-algorithm]] | `sources/knowledge/media-documents/documents/its-as-if-you-become-a-superhuman-with-super-vision-and-a-sense-of-the-world-an-unusual-dream-during-scientific-research/content.en.md:7` | media-documents |
| Blind LLM photo analysis (2026-06-16) | cites patent | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:169` | studies-hyperbolic-applied |
| Blind LLM photo analysis (2026-06-16) | pilot report within | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-06-16_llm-blind-photo/report_en.md:13` | studies-hyperbolic-applied |
| Claude Opus 4.6 | validator model for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-26_llm-vision-analysis/report_en.md:4` | studies-hyperbolic-core |
| Claude Opus 4.8 | blind density scorer for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/README.md:435` | studies-hyperbolic-core |
| Claude Opus 4.8 | blind per-field vision scorer for | [[hyperbolic-saccharomyces]] | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:11` | studies-hyperbolic-core |
| Course: extrasensory | takes into account individual characteristics within | [[body-food-system]] | `sources/website-content/arcanum12th/catalog/extrasensory/card.en.md:1` | ecosystem-web |
| Course: lucid-dreams | takes into account individual characteristics within | [[body-food-system]] | `sources/website-content/arcanum12th/catalog/lucid-dreams/card.en.md:1` | ecosystem-web |
| DINOv2-large probe | CV classifier evaluated on | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-14_cv-ml-analysis/report_en.md:309` | studies-hyperbolic-core |
| ECP / percipient navigation | applied as subjective author-model layer in | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/reports/percipient_reports/PLANT_CENSOR_EVIDENCE_SO_FAR.md:4` | studies-hyperbolic-applied |
| Experiment 29 | sub-experiment of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/protocols/2026-06-29_exp29-irradiated-germination.md:6` | studies-hyperbolic-applied |
| GMS & GFS paper | presented with DOI 'Pending' | [[pub-gms-gfs-whitepaper]] | `sources/research-hub/studies/axionetic-art/docs/scientific-references/SCIENTIFIC_REFERENCES_DATABASE.md:332` | studies-axionetic-art |
| Gemini 2.5 Flash | blinded comparative rater for | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-03-12_comparative-llm-analysis/report_en.md:114` | studies-hyperbolic-core |
| KZ 2024/0998.1 (KZ 327274) | deemed withdrawn 2025-03-14; priority source for | [[axionetic-patent]] | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:13` | studies-axionetic-art |
| KZ 329742 (2024/1018.1) | claimed user rewards in | [[kapusta-money]] | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/docs/claims/2024-11-27_Claims_KZ329742_v1_Original_RU.docx:13` | patents |
| Microscopy cell-structure report (2026-07-02) | pilot report within | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-02_microscopy-cell-structure/report_en.md:68` | studies-hyperbolic-applied |
| Olesya Chirkova | independent blood-plasma specialist collaborating on | [[hyperbolic-blood-plasma]] | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:298` | studies-hyperbolic-core |
| Olesya Chirkova | consultant (blood plasma methodology) to | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:267` | studies-hyperbolic-applied |
| PCT/KZ2026/000010 (PCT 412362) | filed 2026-03-07, deemed withdrawn 2026-05-12 | [[axionetic-patent]] | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:15` | studies-axionetic-art |
| Pattern-embedding analysis (2026-07-03) | pilot report within | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:8` | studies-hyperbolic-applied |
| RAW_DATA archive | source material for forming channels of emitters under | [[fbhfs-patent]] | `sources/research-hub/studies/hyperbolic-emitter-programs/RAW_DATA/README.md:21` | studies-hyperbolic-applied |
| RAW_DATA archive | input to planned mathematical transform producing | [[hyperbolic-emitter-programs]] | `sources/research-hub/studies/hyperbolic-emitter-programs/README.md:116` | studies-hyperbolic-applied |
| RU 2848137 C1 | candidate core technology dependency for | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/PARTNER_PATENT_ANALYSIS.md:114` | studies-axionetic-art |
| RU 2848137 C1 (Neurosputnik LLC) | third-party method, rights to ASRP.art undocumented | [[asrp-art]] | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:16` | studies-axionetic-art |
| Research Institute of Sleep and Dreams (Moscow) | did joint lucid-dream induction research with | [[denis-banchenko]] | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:27` | research-hub |
| SASU Point Rouge | collaborator of | [[hyperbolic-agricultural]] | `sources/research-hub/studies/hyperbolic-agricultural/README.md:269` | studies-hyperbolic-applied |
| SEPHIROT/DAAT program (DAAT-1) | co-located on Tree with | [[daat-crystal]] | `sources/research-hub/studies/hyperbolic-emitter-programs/docs/TREE_OF_SEPHIROT.md:23` | studies-hyperbolic-applied |
| ai-agents course | is course on platform | [[arcanum12th-education]] | `sources/courses-hub/courses/ai-agents/README.md:12` | courses-science |
| ai-agents course | uses ASRP media only as framing | [[asrp-media]] | `sources/courses-hub/courses/ai-agents/knowledge/deep-research/school-context.md:87` | courses-science |
| ai-agents course | created for ASRP by | [[denis-banchenko]] | `sources/courses-hub/courses/ai-agents/.asrp/project.yaml:2` | courses-science |
| artifacts-course | published on | [[arcanum12th-education]] | `sources/courses-hub/courses/artifacts/course.yaml:7` | courses-school |
| artifacts-course | has direct school fragments | [[arcanum12th-education]] | `sources/courses-hub/courses/artifacts/knowledge/deep-research/school-context.md:34` | courses-school |
| artifacts-course | treats as hypothesis only | [[hyperbolic-daat-crystal]] | `sources/courses-hub/courses/artifacts/knowledge/deep-research/school-context.md:38` | courses-school |
| artifacts-course | uses only for boundary-setting | [[uap-reverse-engineering]] | `sources/courses-hub/courses/artifacts/knowledge/deep-research/school-context.md:28` | courses-school |
| asrp.research-hub | canonical registry and submodule host for | [[hyperbolic-field-platform]] | `sources/research-hub/studies/hyperbolic-platform/catalog/family-index.md:17` | studies-hyperbolic-core |
| body-building-course | wording taken from site of | [[arcanum12th-education]] | `sources/courses-hub/courses/body-building/knowledge/source-materials/README.md:7` | courses-school |
| body-building-course | uses media interview | [[asrp-media]] | `sources/courses-hub/courses/body-building/knowledge/deep-research/sources.yaml:189` | courses-school |
| breathing-practices-course | published on | [[arcanum12th-education]] | `sources/courses-hub/courses/breathing-practices/course.yaml:7` | courses-school |
| breathing-practices-course | adjacent topic to | [[inspira-x]] | `sources/courses-hub/courses/breathing-practices/modules/04-hrv-biofeedback/lessons/01-hrv-basics-and-resonance-breathing/content.md:19` | courses-school |
| building-an-app-store-review-analysis-pipeline-with-python-nlp-and-data-visualization | feeds as signal source | [[gfs]] | `sources/knowledge/arcanum12th-documents/documents/building-an-app-store-review-analysis-pipeline-with-python-nlp-and-data-visualization/content.en.md:1` | arcanum-docs-1 |
| communication-protocols | is course published via | [[arcanum12th-education]] | `sources/courses-hub/courses/communication-protocols/README.md:60` | courses-engineering |
| communication-protocols | uses orchestrator | [[asrp-tech]] | `sources/courses-hub/courses/communication-protocols/.asrp/project.yaml:25` | courses-engineering |
| crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif | says unsupported claim of | [[hyperbolic-field-theory]] | `sources/knowledge/arcanum12th-documents/documents/crystals-and-their-possible-interaction-with-the-so-called-human-energy-centers-chakras-an-attempt-at-scientif/content.en.md:105` | arcanum-docs-1 |
| embedded-systems | is course on platform | [[arcanum12th-education]] | `sources/courses-hub/courses/embedded-systems/README.md:119` | courses-engineering |
| embedded-systems | aimed at publication on | [[arcanum12th-education]] | `sources/courses-hub/courses/embedded-systems/docs/reviews/2026-09-07-verification.md:38` | courses-engineering |
| embedded-systems | uses UAP framing from | [[uap-reverse-engineering]] | `sources/courses-hub/courses/embedded-systems/knowledge/research/INTEGRATION-PLAN.md:128` | courses-engineering |
| extrasensory-course | title claims dependence on | [[body-food-system]] | `sources/courses-hub/courses/extrasensory/course.yaml:9` | courses-school |
| extrasensory-course | strongest tie to | [[body-food-system]] | `sources/courses-hub/courses/extrasensory/knowledge/COURSE_STRUCTURE.md:130` | courses-school |
| extrasensory-course | does not feature | [[hyperbolic-field-theory]] | `sources/courses-hub/courses/extrasensory/knowledge/COURSE_STRUCTURE.md:134` | courses-school |
| extrasensory-course | flags as hypothetical | [[hyperbolic-field-theory]] | `sources/courses-hub/courses/extrasensory/knowledge/documents/materials-analysis/crystals-energy-centers/analysis.md:13` | courses-school |
| extrasensory-course | contains claim attributed to | [[ivan-savelev]] | `sources/courses-hub/courses/extrasensory/docs/reviews/2026-09-07-verification.md:25` | courses-school |
| finsler-geometry course | is course on platform | [[arcanum12th-education]] | `sources/courses-hub/courses/finsler-geometry/README.md:11-14` | courses-science |
| finsler-geometry course | restricts physics claims | [[hyperbolic-field-theory]] | `sources/courses-hub/courses/finsler-geometry/README.md:58` | courses-science |
| finsler-geometry course | forbids implying unsupported physics/consciousness via Finsler | [[hyperbolic-field-theory]] | `sources/courses-hub/courses/finsler-geometry/knowledge/safety/finsler-geometry-safety.md:3-6` | courses-science |
| how-i-found-my-way-home-or-events-that-change-us-forever-part-five | compares sighting to craft of | [[bob-lazar]] | `sources/knowledge/arcanum12th-documents/documents/how-i-found-my-way-home-or-events-that-change-us-forever-part-five/content.en.md:3` | arcanum-docs-1 |
| how-i-found-my-way-home-or-events-that-change-us-forever-part-seven | retells interview of | [[bob-lazar]] | `sources/knowledge/arcanum12th-documents/documents/how-i-found-my-way-home-or-events-that-change-us-forever-part-seven/content.en.md:11` | arcanum-docs-1 |
| how-i-found-my-way-home-or-events-that-change-us-forever-part-six | narrates claims of | [[bob-lazar]] | `sources/knowledge/arcanum12th-documents/documents/how-i-found-my-way-home-or-events-that-change-us-forever-part-six/content.en.md:3` | arcanum-docs-1 |
| lucid-dreams-course | published on | [[arcanum12th-education]] | `sources/courses-hub/courses/lucid-dreams/course.yaml:7` | courses-school |
| lucid-dreams-course | platform backup commit of | [[arcanum12th-education]] | `sources/courses-hub/courses/lucid-dreams/knowledge/platform-snapshot/README.md:7` | courses-school |
| lucid-dreams-course | uses as context | [[asrp-media]] | `sources/courses-hub/courses/lucid-dreams/knowledge/source-materials/asrp-media.md:11` | courses-school |
| lucid-dreams-course | treats with caution | [[banchenko-algorithm]] | `sources/courses-hub/courses/lucid-dreams/knowledge/source-materials/asrp-media.md:31` | courses-school |
| lucid-dreams-course | omits platform module | [[banchenko-algorithm]] | `sources/courses-hub/courses/lucid-dreams/docs/reviews/2026-09-07-external-review.md:222` | courses-school |
| lucid-dreams-course | platform has module | [[banchenko-algorithm]] | `sources/courses-hub/courses/lucid-dreams/docs/reviews/2026-09-07-external-review.md:105` | courses-school |
| lucid-dreams-course | title claims dependence on | [[body-food-system]] | `sources/courses-hub/courses/lucid-dreams/course.yaml:5` | courses-school |
| lucid-dreams-course | promises but does not teach | [[body-food-system]] | `sources/courses-hub/courses/lucid-dreams/docs/reviews/2026-09-07-external-review.md:97` | courses-school |
| lucid-dreams-course | transcript intro with | [[ihna-ras]] | `sources/courses-hub/courses/lucid-dreams/knowledge/transcripts/README.md:10` | courses-school |
| microelectronics | is course published via | [[arcanum12th-education]] | `sources/courses-hub/courses/microelectronics/README.md:60` | courses-engineering |
| microelectronics | uses media context from | [[asrp-media]] | `sources/courses-hub/courses/microelectronics/knowledge/source-materials/README.md:17` | courses-engineering |
| microelectronics | uses orchestrator | [[asrp-tech]] | `sources/courses-hub/courses/microelectronics/.asrp/project.yaml:25` | courses-engineering |
| microelectronics | references media doc on | [[jinr-dubna]] | `sources/courses-hub/courses/microelectronics/knowledge/source-materials/README.md:21` | courses-engineering |
| press item 2024-01-18 | reports results of | [[pub-dream-synchronisation]] | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/MASTER_dream-synchronization.md:92` | studies-gfs-gms-dreams |
| robotics | is course published via | [[arcanum12th-education]] | `sources/courses-hub/courses/robotics/README.md:60` | courses-engineering |
| robotics | uses orchestrator | [[asrp-tech]] | `sources/courses-hub/courses/robotics/.asrp/project.yaml:25` | courses-engineering |
| rtos-embedded-os | is course published via | [[arcanum12th-education]] | `sources/courses-hub/courses/rtos-embedded-os/README.md:60` | courses-engineering |
| rtos-embedded-os | uses orchestrator | [[asrp-tech]] | `sources/courses-hub/courses/rtos-embedded-os/.asrp/project.yaml:25` | courses-engineering |
| security-ssh-debugging | is course published via | [[arcanum12th-education]] | `sources/courses-hub/courses/security-ssh-debugging/README.md:60` | courses-engineering |
| security-ssh-debugging | uses orchestrator | [[asrp-tech]] | `sources/courses-hub/courses/security-ssh-debugging/.asrp/project.yaml:25` | courses-engineering |
| tarot-course | published on | [[arcanum12th-education]] | `sources/courses-hub/courses/tarot/course.yaml:7` | courses-school |
| tarot-course | uses school documents of | [[arcanum12th-education]] | `sources/courses-hub/courses/tarot/knowledge/deep-research/school-context.md:60` | courses-school |
| tarot-course | uses interview with | [[denis-banchenko]] | `sources/courses-hub/courses/tarot/knowledge/deep-research/school-context.md:82` | courses-school |
| tarot-course | platform thread titled like registered work | [[uspto-copyright-office]] | `sources/courses-hub/courses/tarot/knowledge/deep-research/school-context.md:50` | courses-school |
| time-as-medicine | central mechanism is | [[hyperbolic-field-theory]] | `sources/courses-hub/courses/extrasensory/knowledge/documents/materials-analysis/time-as-medicine/analysis.md:39` | courses-school |
| time-as-medicine | speculative roots include | [[vadim-chernobrov]] | `sources/courses-hub/courses/extrasensory/knowledge/documents/materials-analysis/time-as-medicine/analysis.md:62` | courses-school |

## Кандидаты в новые сущности (очередь обучения)

Часто встречаются в источниках, но страниц в `maps/entities/` нет. Заводить — решением куратора (тип из закрытого словаря AGENTS.md; внешних частных лиц без публичной роли не заводить).

| Название | тип (предложение) | почему | источник | упоминаний | корпус |
|---|---|---|---|---|---|
| gfs-model / gfs-api / gfs-website / gfs-mcp code repositories | tooling-class | The actual private engineering components of GFS, created 2026-08-06, each with distinct claimed/implemented/live state. | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:22` | 40 | studies-gfs-gms-dreams |
| Banchenko Algorithm | theory-anchor | Core lucid-dream induction method defined in 2023 and invoked as the basis of every later paper, GFS and GMS. | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p4` | 40 | research-hub |
| CH17 (channel 17) | theory-anchor | Emitter channel with a-priori unknown effect; carries the +83% yeast headline; untested in plasma. | `sources/research-hub/studies/hyperbolic-saccharomyces/reports/experiment_protocol_en.md:27` | 30 | studies-hyperbolic-core |
| UAP-FRAG-001 | event | Artifact under Track 1; ECP+AI study subject | `sources/research-hub/studies/uap-reverse-engineering/README.md:147` | 30 | studies-uap |
| Mental Object | theory-anchor | Unit of value of the GMS design (tokenized consciousness state); zero code hits in the organisation. | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:93` | 25 | studies-gfs-gms-dreams |
| Association of Sleep Research Projects | institution | Second expansion of 'ASRP' used as affiliation in every paper and on the BCI report cover. | `sources/research-hub/reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf:p1` | 25 | research-hub |
| Hyperbolic Field Emitter Programs | project | Study repo with no entity page; catalogue of audio programs (8 active/35 reserved) on Tree of Sephirot plus RAW_DATA archive. | `sources/research-hub/studies/hyperbolic-emitter-programs/README.md:5` | 20 | studies-hyperbolic-applied |
| Kapustin Markers Algorithm / AI Dream Matching Model | theory-anchor | Named analytic method bridging the dream-synchronization paper, Paper 2 and the GFS product; code unpublished. | `sources/research-hub/studies/banchenko-dream-research/dream-synchronization/analysis/methods-glossary.md:33` | 20 | studies-gfs-gms-dreams |
| ASRPART-EXP-001 | event | Draft viewer-response feasibility protocol, unregistered | `sources/research-hub/studies/axionetic-art/docs/experimental-design/ASRPART-EXP-001.md:7` | 20 | studies-axionetic-art |
| Kapustin Markers Algorithm / Kapustin's AI Dream Matching Model (Arcanum12th model) | theory-anchor | AI dream-marker extraction and dream-to-news matching engine; technical core of GFS forecasting module. | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p8` | 18 | research-hub |
| ASRP.media editorial authors (Anna Budanova, Marina Kutsina, Irina Bukach, Tatiana Burilova, Oksana Golovina) | person·team | Recurring bylines across the 29 documents; only Burilova exists as an entity | `sources/knowledge/media-documents/documents/a-chance-shared-dream-led-to-a-unique-study-of-lucid-dreaming-the-personal-story-of-professor-v-b-dorokhov-a-member-of-t/content.en.md:37` | 17 | media-documents |
| Channel 17 (The Star) | theory-anchor | Only channel actually used in agricultural pilots and largest emitter program (88 segments). | `sources/research-hub/studies/hyperbolic-emitter-programs/CHANNELS/CHANNEL_17/README.md:13` | 15 | studies-hyperbolic-applied |
| Banchenko Algorithm | theory-anchor | Lucid-dream induction method underlying Track 1 and described as early methodology of arcanum12th-bot. | `sources/research-hub/studies/banchenko-dream-research/lucid-dreaming-induction/analysis/MASTER_banchenko-algorithm.md:17` | 15 | studies-gfs-gms-dreams |
| RU 2848137 C1 (Neurosputnik LLC) — Method for processing brain signals | patent | Third-party patent proposed as state-similarity engine core; rights undocumented | `sources/research-hub/studies/axionetic-art/docs/patents/PARTNER_PATENT_ANALYSIS.md:27` | 15 | studies-axionetic-art |
| Neiry | institution | Neurointerface maker named as ASRP collaborator in the GMS paper and catalogued in the BCI review. | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p13` | 15 | research-hub |
| KZ 2024/1018.1 (internal No. 329742) — withdrawn first GFS application | patent | Withdrawn 01.04.2025; currently only a note inside gfs-patent and claims-ledger C13. | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:75` | 14 | patents |
| Arcanum12th course catalog (14 courses) | project | Individual courses (lucid-dreams, tarot, extrasensory, breathing-practices) carry product links but have no entity slugs. | `sources/website-content/arcanum12th/README.md:21` | 14 | ecosystem-web |
| PCT/KZ2026/000010 (international application, internal No. 412362) | patent | Separate international application of the art-platform family, filed 07.03.2026, deemed withdrawn 12.05.2026; memory treats its number as a renumbering of 2025/ | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/translations/2026-05-12_PCT_WithdrawalNotice_EN_RU.md:60` | 12 | patents |
| Polymarket betting subsystem (gfs-model) | project | Real wallet-signing trading code attributing bets to dreams; live unauthenticated until 2026-08-06; unrelated to Kapusta/GMS branding. | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/gms-reconciliation.md:107` | 12 | studies-gfs-gms-dreams |
| Kapustin Markers Algorithm | tooling-class | Named AI Prediction layer of drift, said to be shared with GFS and dream research; three repos use different node ids. | `sources/research-hub/studies/asrp-drift/analysis/ecosystem-relations.md:60` | 12 | studies-inspira-drift-journal |
| KZ 2024/0998.1 (KZ 327274) | patent | Withdrawn first filing; priority source for 0592.1 | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:13` | 12 | studies-axionetic-art |
| Mnemonic Dream Synchronization Method (Banchenko) | theory-anchor | Group co-viewing/tag-meme method; second pillar of 'Banchenko-Technology' cited by forecasting, Grivtsova and GMS papers. | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p4` | 12 | research-hub |
| Quantum intelligence (four-regions hypothesis) | theory-anchor | Speculative particle-identity hypothesis in the GMS paper discussion, with white-hole/black-hole regions figure. | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p15` | 12 | research-hub |
| Banchenko-Market | project | Named marketplace concept (Global Market of Lucid Dreams) central to GMS and two flagship papers; no own slug, only pub-banchenko-market. | `sources/ecosystem-map/README.md:484` | 12 | ecosystem-web |
| KZ 2024/0998.1 (internal No. 327274) — withdrawn first art-platform application | patent | First national filing of 18.11.2024, withdrawn 14.03.2025; priority source for later filings; number absent from memory registry. | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/README.md:38` | 10 | patents |
| Hyperbolic_Field_Platform_Study | project | Theory/synthesis umbrella repo of the Hyperbolic Field family; referenced in rnd.md but has no entity page. | `sources/research-hub/studies/hyperbolic-platform/metadata.yaml:21` | 10 | studies-hyperbolic-core |
| QTDSA — Quantum-Grade Time Deviation Sensor Array | project | Study repo with no entity page; concept-stage metrology spec, single README, no patent. | `sources/research-hub/studies/qtdsa/README.md:1` | 10 | studies-hyperbolic-applied |
| PCT/KZ2026/000010 (PCT 412362) | patent | Separate withdrawn PCT filing, distinct identity in repo vs memory's cabinet 2026/000010 | `sources/research-hub/studies/axionetic-art/docs/patents/ASRP_ART_PATENT_FAMILY.md:15` | 10 | studies-axionetic-art |
| PURSUE declassification archive | publication | 225 DoW/FBI/NASA/State/CIA/DOE/ODNI records, Track 11 | `sources/research-hub/studies/uap-reverse-engineering/README.md:374` | 10 | studies-uap |
| Banchenko-Market | project | Proposed market of lucid dreams and transcendental states; titles two papers; distinct from the publication entity pub-banchenko-market. | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p1` | 10 | research-hub |
| Hyperbolic field (H-field, Pavlov–Kokarev) | theory-anchor | Physics hypothesis the forecasting paper uses to explain precognitive dreams; conceptual bridge to the Hyperbolic Field study family. | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p12` | 10 | research-hub |
| asrp.research-hub | project | The registry itself: three-stream index of studies, publications and patents; natural hub node for the publication graph. | `sources/research-hub/README.md:63` | 10 | research-hub |
| SPR — Sensing Platform of Reactions | theory-anchor | Measurement/certification layer of ASRP.art; basis of paid SPR certification revenue. | `sources/ecosystem-map/README.md:376` | 10 | ecosystem-web |
| Foreign-applicant patent-attorney requirement (Kazpatent notices of 18.05.2026) | event | Notices on at least four applications plus a deadline-bound query on 2026/0347.1; open procedural risk for the portfolio. | `github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent/translations/2026-05-18_ForeignApplicantQuery_EN_RU.md:58` | 9 | patents |
| Kapustin-Banchenko algorithm | theory-anchor | Named element of the GFS independent claim (both 2024 and 2025 filings) for matching dream descriptions with events. | `sources/legal/patents-hub/patents/kazpatent/documents/2025_1096.1/GFS_CLAIMS_V1.docx:5` | 8 | patents |
| OSF registration osf.io/8q42f (DOI 10.17605/OSF.IO/GWA9E) | publication | Pre-registration record of the plasma study; stable external ID. | `sources/research-hub/studies/hyperbolic-blood-plasma/OSF_PREREGISTRATION.md:13` | 8 | studies-hyperbolic-core |
| asrp.research-hub | project | Canonical study registry and submodule host named by the platform repo. | `sources/research-hub/studies/hyperbolic-platform/catalog/family-index.md:17` | 8 | studies-hyperbolic-core |
| Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants (DOI 10.66082/asrp-2026-003) | publication | Third journal article, unknown to memory; the only published write-up of the hyperbolic plasma/yeast/plant studies, with stated limitations. | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/metadata.yaml:2` | 8 | studies-inspira-drift-journal |
| Certified Expert Evaluator programme | project | Specified (not implemented) certification of expert evaluators C0-C4 with held-out validation | `sources/research-hub/studies/axionetic-art/docs/product/CERTIFIED_EXPERT_EVALUATOR.md:7` | 8 | studies-axionetic-art |
| extrasensory-course | project | Largest course repo (40 lessons, 9 modules, RU/EN); ties to Body Food System and Banchenko lectures | `sources/courses-hub/courses/extrasensory/README.md:32` | 8 | courses-school |
| Blokhin's Dreaming Cell Concept (Dream Honeycombs / Cubbit Theory) | theory-anchor | 7-member (6+1) 'hive' model of collective dreaming used as theoretical frame in 2024 papers. | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p16` | 8 | research-hub |
| Ilya Blokhin | person·external | Co-author of two papers; Founder & CEO, Center for Neurotechnology of Sleep and Wakefulness; author of the dreaming-cell concept. | `sources/research-hub/reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf:p1` | 8 | research-hub |
| Grivtsova stress diagnosis and correction method (EEG-to-audio alpha neurotraining) | theory-anchor | Distinct method positioned as subsystem of the Banchenko Algorithm and entry step to GFS participation. | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p12` | 8 | research-hub |
| Banchenko Dream Research Study | project | Registered private study repo, declared empirical foundation of GFS/GMS; home of three dream papers. | `sources/research-hub/README.md:158` | 8 | research-hub |
| OSF registration osf.io/vxkum | publication | Pre-registration record of the yeast study (2026-04-04, DOI pending). | `sources/research-hub/studies/hyperbolic-saccharomyces/OSF_PREREGISTRATION.md:12` | 7 | studies-hyperbolic-core |
| Kazakhstan patents 36553 / 37070 / 37321 and innovation patents 8277 / 8502 / 8609 | patent | Six patent numbers for hyperbolic field generator, DAAT crystal production and application method listed only in the Body Food README; unverified and absent fro | `github.com/denisbanchenko/Kazpatent_Body_Food_System_Patent/README.md:158` | 6 | patents |
| Hyperbolic_Field_Emitter_Programs | project | Fifth active sub-study (private) listed by all three repos; no entity. | `sources/research-hub/studies/hyperbolic-platform/analysis/family-roadmap.md:22` | 6 | studies-hyperbolic-core |
| Experiment 29 (2×2 seeds × water germination) | event | Only actually executed designed experiment in the agricultural repo; set up 2026-06-29. | `sources/research-hub/studies/hyperbolic-agricultural/protocols/2026-06-29_exp29-irradiated-germination.md:1` | 6 | studies-hyperbolic-applied |
| Channel 14 (mutagenic / Temperance) | theory-anchor | Separate mutagenesis hypothesis in agricultural protocol; active audio program in emitter repo; not covered by channel-19-21 taxonomy. | `sources/research-hub/studies/hyperbolic-agricultural/README.md:135` | 6 | studies-hyperbolic-applied |
| Ilya Blokhin | person·external | Co-author of the dream-synchronization paper and author of the Dreaming Cell Concept; listed in study team. | `sources/research-hub/studies/banchenko-dream-research/metadata.yaml:110` | 6 | studies-gfs-gms-dreams |
| tproger.ru article 2023-06-16 (Kapustin) | event | Independently dated press description of the Pinecone/Elasticsearch/OpenAI dream-analysis stack preceding GFS similar-dreams search. | `sources/research-hub/studies/global-forecasting-system/analysis/ecosystem-relations.md:11` | 6 | studies-gfs-gms-dreams |
| Reincarnation as an Object of Interdisciplinary Research and Its Legal, Social, and Political Implications (DOI 10.66082/asrp-2026-002) | publication | Published journal article with Crossref DOI, 7 authors; memory registry lists it without an entity page. | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/metadata.yaml:2` | 6 | studies-inspira-drift-journal |
| OSF m9h6g (DAAT Crystal Study v1.3 preregistration) | publication | registration ID to key in identifiers registry | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:813` | 6 | studies-daat-crystal |
| UAP origin taxonomy (Banchenko) | theory-anchor | Interstellar/parallel-reality/temporal classification placing ECP artifact in temporal | `sources/research-hub/studies/uap-reverse-engineering/analysis/uap-taxonomy.md:3` | 6 | studies-uap |
| lucid-dreams-course | project | Arcanum12th course repo (7 local lessons, 53 platform lessons) not in entities; evidence for the course-product layer | `sources/courses-hub/courses/lucid-dreams/course.yaml:3` | 6 | courses-school |
| Banchenko-Technology Set | theory-anchor | Umbrella term bundling Algorithm, Mnemonic Synchronization, Grivtsova audio method and state transfer; matches patent entity banchenko-technology-patent. | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p12` | 6 | research-hub |
| Mental Object | theory-anchor | Defined term: form- and content-stable creation of consciousness that can be induced into others' dreams and tokenized. | `sources/research-hub/reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf:p10` | 6 | research-hub |
| Stress Relief Center "Strategy" | institution | Grivtsova's centre; source of the 25-patient sample and her affiliation in three papers. | `sources/research-hub/reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf:p6` | 6 | research-hub |
| Mental Object | theory-anchor | Core concept: tokenised stable neural pattern; proposed asset class traded on ASRP.exchange. | `sources/ecosystem-map/whitepaper/README.md:110` | 6 | ecosystem-web |
| Banchenko Algorithm study (2-month cohort, 2022-23) | project | Participant cohort study underpinning pub-lucid-dreaming-induction and Arcanum12th; recurs in 6 articles | `sources/knowledge/media-documents/documents/its-as-if-you-become-a-superhuman-with-super-vision-and-a-sense-of-the-world-an-unusual-dream-during-scientific-research/content.en.md:25` | 6 | media-documents |
| Art of Lucid Dreaming / First Gates course | event | Banchenko online course (27 Jun - 08 Aug 2020) many articles are fragments of | `sources/knowledge/arcanum12th-documents/documents/i-see-you-is-an-ancient-greeting-among-one-of-the-african-peoples-namely-the-zulus/content.en.md:89` | 6 | arcanum-docs-1 |
| ASRP Agents Hierarchy | tooling-class | Registry of agent roles under which emitter-programs RAW_DATA work and UX audit are recorded. | `sources/research-hub/studies/hyperbolic-emitter-programs/RAW_DATA/WORK_LOG.md:15` | 5 | studies-hyperbolic-applied |
| Rebis | institution | Neurointerface company credited on ASRP collaborations page as partner for ASRP.art and Global Mental System; thematic only. | `sources/research-hub/studies/gms/analysis/ecosystem-relations.md:250` | 5 | studies-gfs-gms-dreams |
| Devpost submission (Polkadot Cloud hackathon, 2025-10-19) | event | The page cited as proof of a Theta EuroCon win shows no award and a different hackathon tag. | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:81` | 5 | studies-gfs-gms-dreams |
| Gershtein archive (Track 10) | publication | ~62 interview corpus; plasma-phenomena theme | `sources/research-hub/studies/uap-reverse-engineering/README.md:361` | 5 | studies-uap |
| Arcanum course repo skeleton (CourseKit) | tooling-class | 5 малых курсов + ещё курсы делят идентичный скелет .asrp/knowledge/modules; стоит одной записью | `sources/courses-hub/courses/robotics/README.md:5` | 5 | courses-engineering |
| Dream Diary (multilingual web application) / Event Diary | project | Data-collection product feeding the forecasting pipeline; described as developed and implemented. | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p4` | 5 | research-hub |
| QTDSA — Quantum-Grade Time Deviation Sensor Array | project | Public study repo in the registry with no entity slug. | `sources/research-hub/README.md:151` | 5 | research-hub |
| Hermes interface (Rebis) | institution | Neurointerface named as collaborator in the GMS paper and profiled in the BCI review. | `sources/research-hub/reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf:p71` | 5 | research-hub |
| Hyperbolic Field Platform | project | Shared platform framing behind plasma, yeast, agriculture, DAAT studies; has its own planned deck. | `sources/knowledge/presentations/plans/presentation-roadmap.md:59` | 5 | ecosystem-web |
| Institute of Higher Nervous Activity and Neurophysiology RAS (IHNA RAS) | institution | Named partner in lucid-dreaming study; Dorokhov and Blokhina cited | `sources/press/press-mentions/study-of-clear-dreams-in-russia/article.en.md:5` | 5 | press |
| H-field theory (Pavlov / Kokarev) | theory-anchor | External physics the platform rests on; developed in GFS whitepaper. | `sources/research-hub/studies/hyperbolic-platform/analysis/theory-foundations.md:15` | 4 | studies-hyperbolic-core |
| KZ 329742 (2024/1018.1) — withdrawn first GFS application | patent | Predecessor of KZ 2025/1096.1, filed 2024-11-27, withdrawn 2025-04-01; priority source of the re-filing. | `sources/research-hub/studies/global-forecasting-system/methodology-papers/catalog/identifiers.md:33` | 4 | studies-gfs-gms-dreams |
| EG&G -> Amentum corporate genealogy (Track 7) | cluster | Corporate sub-archive linking Lazar employer claim to defense primes | `sources/research-hub/studies/uap-reverse-engineering/corporate-economic-analysis/README.md:11` | 4 | studies-uap |
| Beacons of Time | theory-anchor | Named concept: intense historical epochs/events correlating with peaks of dream activity. | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p8` | 4 | research-hub |
| Hyperbolic Field Emitter Programs | project | Private planned study repo in the Hyperbolic Field family with no entity slug. | `sources/research-hub/README.md:153` | 4 | research-hub |
| Hyperbolic Field Platform Study | project | Private planned theoretical-umbrella study over the hyperbolic-* family with no entity slug. | `sources/research-hub/README.md:154` | 4 | research-hub |
| Igor Nekhaev (Siberia) | person·external | Co-author of the 2023 market and 2024 forecasting papers; titled Head of Respiration Science Research. | `sources/research-hub/reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf:p1` | 4 | research-hub |
| Medical Center "Strategy" (Stress Relief Center, Tomsk) | institution | Partner led by Irina Grivtsova; source of stress-diagnostics method used in GFS preparation. | `sources/website-content/tech/pages/collaborations/content.en.md:20` | 4 | ecosystem-web |
| Journal of Investment Banking and Finance | institution | Journal that published the GMS/GFS flagship paper. | `sources/ecosystem-map/whitepaper/README.md:17` | 4 | ecosystem-web |
| NCI SBIR Notice 75N91025R00005 | funding-source | External solicitation ID usable as foreign key for nci-sbir-fy26. | `sources/ecosystem-map/README.md:533` | 4 | ecosystem-web |
| Blokhin Dream Network Concept / Kapustin Dream Match Search AI Model | theory-anchor | Named methods inside the Banchenko-Technology Set and dream-synchronisation paper. | `sources/ecosystem-map/whitepaper/README.md:124` | 4 | ecosystem-web |
| Banchenko Algorithm / lucid dream induction (JBN 2023) | publication | Frequently cited as basis in Kapustin tproger pieces; may be pub-lucid-dreaming-induction | `sources/press/press-mentions/how-does-artificial-intelligence-help-in-studying-lucid-dreams/article.en.md:9` | 4 | press |
| US Copyright VAu 001-625-508 | legal-disclosure | GFS README attributes a second (visual art) copyright number to GFS; not in memory registry, unverified. | `github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent/README.md:99` | 3 | patents |
| Olesya Chirkova | person·external | Independent blood-plasma specialist (SASU Point Rouge France), collaborator and OSF contributor. | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:298` | 3 | studies-hyperbolic-core |
| ASRP Science-LLM | tooling-class | In-house FastAPI+PyTorch analysis platform used for the first plasma report. | `sources/research-hub/studies/hyperbolic-blood-plasma/original_research/reports/2026-02-25_ai-analysis/report_en.md:162` | 3 | studies-hyperbolic-core |
| OSF preregistration osf.io/gwa9e (Chrono-Regulatory and Biochronal Therapeutics framework) | publication | Framework preregistration (2026-01-25, DOI 10.17605/OSF.IO/GWA9E) cited as covering the blood-plasma line. | `sources/research-hub/journal/documents/documents/chrono-regulatory-hyperbolic-field/content.en.md:153` | 3 | studies-inspira-drift-journal |
| DAAT-1 specimen set ASRP-CRYSTAL-DAAT-SPF-HF-202602 (VORTEX, MOSEDEUS, MOZO, ZEURTEX) | project | four catalogued reference crystals, no sham twins | `sources/research-hub/studies/hyperbolic-daat-crystal/protocols/README.md:39` | 3 | studies-daat-crystal |
| uap-reverse-engineering-course | project | Separate course repo (6 modules/14 lessons draft) vs the study; no entity distinguishes course from study | `sources/courses-hub/courses/uap-reverse-engineering/course.yaml:4` | 3 | courses-science |
| ASRP_Agent_Hierarchy | tooling-class | Central agent control plane referenced by every course repo bootstrap | `sources/courses-hub/courses/ai-agents/.asrp/project.yaml:9-11` | 3 | courses-science |
| tarot-course | project | Tarot research course; platform thread title resembles registered work TXu002122428 | `sources/courses-hub/courses/tarot/knowledge/deep-research/school-context.md:50` | 3 | courses-school |
| Reincarnation as an Object of Interdisciplinary Research (10.66082/asrp-2026-002) | publication | Second ASRP Science DOI-bearing article; registry row 9 has no publication entity. | `sources/research-hub/README.md:188` | 3 | research-hub |
| KZ Media License KZ20VPY00087939 (21.02.2024) | accreditation | Media licence in asrp.media footer; external ID suitable as registry key. | `sources/website-content/media/pages/footer-nav/content.en.md:42` | 3 | ecosystem-web |
| Kosmopoisk | institution | Research group (with Chernobrov) whose archive is cross-referenced in the UAP study. | `sources/ecosystem-map/README.md:518` | 3 | ecosystem-web |
| Neiry (portable neurointerfaces vendor) | institution | Neurointerface vendor used by ASRP.art for EEG measurement of viewer response; ASRP shown among its partners | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:35` | 3 | media-documents |
| Maxim Myakyshev-Rempel (DNA resonance researcher) | person·external | Saveliev DNA-biophysics collaborator 2018+; link to ASRP hinges through Saveliev | `sources/knowledge/media-documents/documents/path-of-knowledge-from-the-biophysics-of-neurons-to-the-mysteries-of-dna-and-dreams/content.en.md:19` | 3 | media-documents |
| Ilya Blokhin (Dream Cube / Dreaming Cell concept) | person·external | Co-researcher; his concept underpins dream-synchronization study | `sources/press/press-mentions/economy-of-dreams-how-do-our-dreams-affect-the-global-markets/article.en.md:111` | 3 | press |
| Yulia Khimyak | person·external | Psychologist interviewed with Banchenko on castes and extraterrestrial civilisations (public podcasts) | `sources/knowledge/arcanum12th-documents/documents/how-to-become-a-successful-person-or-what-am-i-doing-wrong/content.en.md:171` | 3 | arcanum-docs-1 |
| Jambonz voice-AI article / Kapustin engineering articles | publication | CTO-authored 2025 technical articles (Jambonz, ADK, agent infrastructure) evidencing ASRP tech capability | `sources/knowledge/arcanum12th-documents/documents/voice-ai-systems-based-on-jambonz-from-telephony-to-human-machine-dialogue/content.en.md:9` | 3 | arcanum-docs-2 |
| BWTC Metaverse Store | institution | Japanese company cited in the 11.07.2025 petition to expand the art-platform application scope. | `github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent/legal/correspondence-log.md:74` | 2 | patents |
| Olesya Chirkova | person·external | Publicly credited consultant (blood plasma methodology) on the agricultural study. | `sources/research-hub/studies/hyperbolic-agricultural/README.md:267` | 2 | studies-hyperbolic-applied |
| PLFM RADAR | project | Listed as related research repository in agricultural and QTDSA READMEs; no entity. | `sources/research-hub/studies/qtdsa/README.md:361` | 2 | studies-hyperbolic-applied |
| US Copyright VAu 001-625-508 (Global Foresight System, visual art) | patent | Second 2018-08-27 copyright registration alongside TXu 002-114-560, registered to Banchenko personally. | `sources/research-hub/studies/global-forecasting-system/ecosystem-reconciliation/analysis/MASTER_reconciliation.md:80` | 2 | studies-gfs-gms-dreams |
| Nikolai Khorev | person·external | Publicly credited co-author of the Reincarnation article (ORCID listed). | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3` | 2 | studies-inspira-drift-journal |
| Uladzislau Semiletau | person·external | Publicly credited co-author of the Reincarnation article (ORCID listed). | `sources/research-hub/journal/documents/documents/reincarnation-interdisciplinary-research/content.en.md:3` | 2 | studies-inspira-drift-journal |
| Galina Ovseannicova | person·external | Publicly credited co-author of the Inspira-X validation article (ORCID listed). | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | 2 | studies-inspira-drift-journal |
| Alexandr Ovseannicov | person·external | Co-author of the Inspira-X article; may be the existing entity alexander-ovsyannikov under another transliteration — identity not established. | `sources/research-hub/journal/documents/documents/inspira-x/content.en.md:3` | 2 | studies-inspira-drift-journal |
| Combined report DOI 10.66082/asrp-2026-003 (hyperbolic field in plasma, yeast, plants) | publication | external DOI cited as basis for prior data; verify in registry | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:640` | 2 | studies-daat-crystal |
| Cyprus research institute (collaboration pending) | institution | named partner, details pending, relevant to ethics approval | `sources/research-hub/studies/hyperbolic-daat-crystal/README.md:776` | 2 | studies-daat-crystal |
| Yulia Khimyak | person·external | Psychologist, interview partner in 'Castes' I-XI lectures that feed the extrasensory course | `sources/courses-hub/courses/extrasensory/knowledge/COURSE_STRUCTURE.md:29` | 2 | courses-school |
| Vladislava Semiletova | person·external | Named co-author of the practical axis of the extrasensory course | `sources/courses-hub/courses/extrasensory/knowledge/COURSE_STRUCTURE.md:47` | 2 | courses-school |
| Research Institute of Sleep and Dreams (Moscow) | institution | Named partner of Banchenko in partly NFT-funded lucid-dream induction research. | `sources/research-hub/reports/banchenko-market-nft-funding/README.md:28` | 2 | research-hub |
| Neiry (incl. Neiry/Waverox) | institution | EEG/neurointerface maker listed as partner; tech integrated into Arcanum12th courses. | `sources/website-content/tech/pages/collaborations/content.en.md:15` | 2 | ecosystem-web |
| Rebis (incl. NeuroSputnik cluster) | institution | Non-invasive neurointerface partner on ASRP.art and GMS. | `sources/website-content/tech/pages/collaborations/content.en.md:25` | 2 | ecosystem-web |
| ASRP.drift publication in International Internal Medicine Journal (2024) | publication | Claimed peer-reviewed publication not among the 8 canonical works. | `sources/ecosystem-map/README.md:237` | 2 | ecosystem-web |
| Dmitry Pavlov (Finsler geometry / hyperbolic fields) | person·external | Interviewed expert whose hyperbolic-field theory is the external theory anchor for ASRP hyperbolic-field studies; Banchenko also cites hyperbolic fields | `sources/knowledge/media-documents/documents/hyperbolic-fields-and-pyramids-of-giza-how-ancient-civilizations-influenced-time-and-space/content.en.md:37` | 2 | media-documents |
| Vladimir Dorokhov (sleep psychophysiology) | person·external | Interviewed; shared-dream claim later challenged by Gorelik in another ASRP.media interview | `sources/knowledge/media-documents/documents/a-chance-shared-dream-led-to-a-unique-study-of-lucid-dreaming-the-personal-story-of-professor-v-b-dorokhov-a-member-of-t/content.en.md:35` | 2 | media-documents |
| Strategy International Research Center (Grivtsova, alpha neurotraining) | institution | Tomsk/St Petersburg neurotraining centre cited in Grivtsova interview and in Banchenko joint study (you-have-match) | `sources/knowledge/media-documents/documents/stress-kills-how-to-bring-the-brain-back-to-normal-life/content.en.md:17` | 2 | media-documents |
| Theta EuroCon / BlockJam Hackathon 2025 organizers (Chang Cao, Siamon Piazolo) | person·external | Two ASRP.media interviews at event; entity theta-hackathon-berlin exists, organizers not | `sources/knowledge/media-documents/documents/innovating-at-blockjam-2025-an-interview-with-chang-cao/content.en.md:3` | 2 | media-documents |
| Ovsyannikova-Banchenko hypothesis (crystals/biological systems) | publication | Two-part 2026-01 hypothesis article, no existing pub slug | `sources/knowledge/arcanum12th-documents/documents/the-relationship-between-crystalline-structures-and-biological-systems-the-ovsyannikova-banchenko-hypothesis-p-2/content.en.md:3` | 2 | arcanum-docs-2 |
| SASU Point Rouge France | institution | Affiliation of the external plasma specialist. | `sources/research-hub/studies/hyperbolic-blood-plasma/README.md:298` | 1 | studies-hyperbolic-core |
| SASU Point Rouge (France) | institution | Named collaborator of the agricultural study. | `sources/research-hub/studies/hyperbolic-agricultural/README.md:269` | 1 | studies-hyperbolic-applied |
| finsler-geometry-course | project | Arcanum12th course c41fafce-..., draft, 10 lessons; no entity | `sources/courses-hub/courses/finsler-geometry/course.yaml:2` | 1 | courses-science |
| ai-agents-course | project | Arcanum12th course 8ca42d7c-..., draft; used as scaffold template for 7 courses | `sources/courses-hub/courses/ai-agents/course.yaml:2` | 1 | courses-science |
| Time as Medicine (ASRP biomedicine hypothesis) | theory-anchor | School document claiming locally modulated time rhythm as active therapeutic factor; hyperbolic fields as mechanism | `sources/courses-hub/courses/extrasensory/knowledge/documents/materials-analysis/time-as-medicine/analysis.md:17` | 1 | courses-school |
| DRAKON visual language module | theory-anchor | 10-уроковый модуль в embedded-systems, не связан с продуктами ASRP | `sources/courses-hub/courses/embedded-systems/README.md:97` | 1 | courses-engineering |
| Banchenko Business Model (NFT-funding) — OSF osf.io/3k7tn | publication | Registry row 10 (2024-06) with OSF id only; no entity and no report folder. | `sources/research-hub/README.md:189` | 1 | research-hub |
| Woolf University | institution | Listed blockchain-accredited education partner. | `sources/website-content/tech/pages/collaborations/content.en.md:30` | 1 | ecosystem-web |
| OSNOVA GmbH | institution | German digital-platform firm listed as partner on analytical modules. | `sources/website-content/tech/pages/collaborations/content.en.md:33` | 1 | ecosystem-web |
| Traktor CAMP 6 (5–7 June 2026, Moldova) | event | Event on asrp.tech with three founders participating. | `sources/website-content/tech/pages/events/content.en.md:7` | 1 | ecosystem-web |
| GITEX AI Central Asia & Caucasus (4–5 May 2026, Almaty) | event | Event on asrp.tech with three founders participating. | `sources/website-content/tech/pages/events/content.en.md:25` | 1 | ecosystem-web |
| UAP Proof of Concept session (21 May 2026, Berlin; speaker Georg Boch) | event | UAP deep-tech session attended by four team members. | `sources/website-content/tech/pages/events/content.en.md:31` | 1 | ecosystem-web |
| Association of Research Projects in Consciousness and Sleep | institution | Second organisation named in the ASRP board teaser. | `sources/website-content/tech/pages/about/content.en.md:25` | 1 | ecosystem-web |
| Dmitry Pavlov (Finsler geometry research) | person·external | Researcher whose work underlies the Finsler geometry course. | `sources/website-content/arcanum12th/catalog/finsler-geometry/card.en.md:5` | 1 | ecosystem-web |
| DNA Resonance Research Foundation | institution | Affiliation of CSO Ivan Savelev in the whitepaper author table. | `sources/ecosystem-map/whitepaper/README.md:76` | 1 | ecosystem-web |
| Alexandra Bernadotte (Rebis / bIIrezka, HyperCortex) | person·external | Co-interviewee with Banchenko on states-of-consciousness market and HR synchronisation; neurointerface developer | `sources/knowledge/media-documents/documents/you-have-match/content.en.md:127` | 1 | media-documents |
| ASRP trademark KZ certificate No. 94456 | legal-disclosure | Article asserts ASRP logo registered in Kazakhstan 30.09.2024; verify against registry | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:43` | 1 | media-documents |
| Russian Gallery XXI (magazine) | publication | Banchenko says the ASRP.art article ran there (editor Pavel Sokolov) | `sources/knowledge/media-documents/documents/asrpart-the-awakening-of-art-or-how-dreams-become-the-soul-of-the-canvas/content.en.md:17` | 1 | media-documents |
| SMP Robotics Systems Corp | institution | Banchenko's stated 2021 employer | `sources/press/press-mentions/who-will-lead-the-neural-revolution-dmitry-panshinco-talks-about-space-and-mental-movement/article.en.md:7` | 1 | press |
| Konstantin Zusmanovich | person·external | Co-author of get-investor.ru piece, financial analyst | `sources/press/press-mentions/halatan-haqiqatan-min-bahth-ghyr-najih-an-estithmarat/article.en.md:3` | 1 | press |
| Docling | tooling-class | Open-source document tool adopted for ASRP.science paper ingestion | `sources/knowledge/arcanum12th-documents/documents/docling-in-working-with-texts-languages-and-knowledge/content.en.md:5` | 1 | arcanum-docs-1 |
| Nikolai Kozyrev | theory-anchor | Time-as-physical-medium work cited as theoretical root of ASRP temporal medicine | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:55` | 1 | arcanum-docs-2 |
| Time as Medicine (ASRP biomedicine article) | publication | Public ASRP article tying hyperbolic fields to biological-time modulation | `sources/knowledge/arcanum12th-documents/documents/time-as-medicine-prospective-asrp-research-in-biomedicine/content.en.md:1` | 1 | arcanum-docs-2 |
| Banchenko Tarot book/course copyright TXu 2-122-428 | patent | Distinct US copyright registration of Banchenko, separate from Body Food TXu002116250 | `sources/knowledge/arcanum12th-documents/documents/you-have-the-right/content.ru.md:37` | 1 | arcanum-docs-2 |

## Расхождения между документами (найдено харвестом)

Противоречия источников между собой и с каноном. Разбирать по Conflict Rule; решённое — переносить в `materials/claims-ledger.md` / `identifiers.md`.

- (patents) Memory caveat (h) calls 2026/000010 a renumbering of 2025/0592.1; documents show a separate international application PCT/KZ2026/000010, deemed withdrawn 12.05.2026, while 2025/0592.1 stays the national number.
- (patents) Memory row "KZ 2025/0592.1 + PCT 412362" presents the PCT as live; the PCT route ended 12.05.2026 and 412362 is an internal six-digit number.
- (patents) Claims-ledger C1 says the public site cites numbers the office no longer has; per documents 2025/0592.1 is still a pending (not withdrawn, not granted) national application and 413554 is the pre-registration number of 2026/0347.1.
- (patents) identifiers.md says the TOO holds the whole patent portfolio; no assignment exists and in June 2026 the applicant was still asking Kazpatent whether transfer to the TOO is allowed.
- (patents) Memory lists a "KZ application (Body Food)"; the public repository has no Kazpatent application, only US copyright TXu002116250, and dates it 2024 against memory 2018-09-08.
- (patents) Memory writes Inspira-X as "(№ 399693)"; the repository calls 399693 an internal number. Second applicant is ambiguous: one cell reads "Banchenko / TOO".
- (patents) Biophotonic repository reuses FBHFS barcodes (3805316, 3845793, 3900450) and dates a response after the stated positive result; its correspondence chronology is unreliable.
- (patents) GFS README claims priority both from 2024 application KZ 329742 and from a 2018 US copyright; no office document confirms either.
- (patents) Drift query deadline of 18.08.2026 passed before this study; the corpus has only a letter disputing the requirement, no attorney appointment and no office reply.
- (patents) Kapustin is described as citizen of Ukraine in the GFS response but as a foreign person of Germany in Kazpatent notices.
- (studies-hyperbolic-core) Plasma headline −37%/−42% clot numbers come from a CV detector the 2026-02-26 report rates at 95%+ false positives and 'glass artifacts'; README and issue 8 still present them as key/significant findings.
- (studies-hyperbolic-core) Plasma OSF registration is dated 2026-01-25 yet first donor session is 2026-01-24; registered primary outcomes (clot formation time, degradation rate, ANOVA) are not what reports measure.
- (studies-hyperbolic-core) Plasma p=0.027 is one blinded Gemini run on 19 triplets, one-sided, uncorrected; other blinded providers sit at chance and the comparative report says the sample is insufficient for significance testing.
- (studies-hyperbolic-core) Plasma issue 5 reports fibrinogen r=0.72 and D-dimer findings while other documents state there is no biochemical data.
- (studies-hyperbolic-core) Yeast +83% rests on two cycles; cycle 1 reverses the ordering (CH21 +74%). README says 'reproducible directional effect', report says 'not yet a reproducible effect'.
- (studies-hyperbolic-core) Yeast OSF_PREREGISTRATION.md embeds obtained results among 'preregistered elements' and report v2 says 'CH19 framing corrected'; whether CH19 'count ≈ control' predates data cannot be established from the repo.
- (studies-hyperbolic-core) Yeast registered tools and statistics (YeastSAM, 1-5 LLM scale, LME, fermentation indices) differ from what was applied (Cellpose cyto2, cell estimates, descriptive statistics, density only).
- (studies-hyperbolic-core) The 'failed group-2' is a single spilled sample coded 2-0-P1, not a group; memory and platform wording 'group-2' is imprecise.
- (studies-hyperbolic-core) Platform synthesis dates the plasma dataset as ECP-2026-04-04, but plasma data were collected 2026-01-24 to 2026-02-07.
- (studies-hyperbolic-core) Memory taxonomy '17/19/21 + ch14 mutagenic, applied in blood-plasma' is not supported by these repos: plasma used only 0/19/21, CH14 is absent from all three, CH17 was 'not tested in plasma'.
- (studies-hyperbolic-core) Platform ecosystem-relations cites stale README line numbers (237, 240) and says Pavlov is cited '10+ times' in theory-foundations, where the name occurs three times.
- (studies-hyperbolic-core) Platform is behind memory: patent exam status, both theory DOIs and plants/fish-caviar OSF registration are still TO VERIFY in the repo but recorded as verified in rnd.md.
- (studies-hyperbolic-core) Entity title 'Hyperbolic_Field_Yeast_Study' differs from the repo name Hyperbolic_Field_SaccharomycesCerevisiae_Study; memory overview describes it as fermentation kinetics while only cell density was measured.
- (studies-hyperbolic-core) Not read: per-donor plasma READMEs (health data), RU mirrors, most of platform SPEC/STYLE_GUIDE, yeast per-photo inventory; data, scripts and graph files are absent from the sparse clones.
- (studies-hyperbolic-applied) Memory entity hyperbolic-agricultural says 'Live agricultural field trials, Day-4+ measurements; double-blind activation'; repo README:60 says no quantitative results exist; no field trials, Day-4 or double-blind wording anywhere in repo.
- (studies-hyperbolic-applied) Memory overview.md:99 ties agricultural study to HFAS commerce; repo has zero mentions of HFAS and states the study is exploratory with no separate IP claim.
- (studies-hyperbolic-applied) Memory rnd.md:80 calls qtdsa an empty submodule and 'biochronal sensor line'; repo now has a 409-line README describing an oscillator metrology concept; no 'biochronal' wording, no hyperbolic-field tie.
- (studies-hyperbolic-applied) Memory channel-19-21-taxonomy defines ch19=acceleration, ch21=deceleration; emitter repo defines channels as Tree paths/tarot arcana (19 The Sun active, 21 The World reserved, no audio); agricultural repo defines none of them.
- (studies-hyperbolic-applied) Memory conflicts with itself on emitter-programs visibility (rnd.md:76 public vs science.md:40 private); repo states only a proprietary licence, not visibility.
- (studies-hyperbolic-applied) Agricultural report 2026-07-03 labels treatment 'channels 17+19 + fractal' while MANIFEST.md:27 and report 2026-07-02:60 record the researcher's correction to channel 17 only.
- (studies-hyperbolic-applied) Agricultural README tree promises protocols/ (v8.3) but only the exp29 protocol file exists; protocol v8.3 text, the 6 crop names, randomization and blinding are not in the repo text.
- (studies-hyperbolic-applied) Emitter repo counts disagree: RAW_DATA 54 vs 75 files and ≈46 MB vs ≈175 MB; Sun 14 vs 29 files; Muladhara 24 vs 25 files; Mars/Earth Structures PLANNED vs ARCHIVED.
- (studies-hyperbolic-applied) Emitter EGYPT_GREAT_PYRAMID README lists meditation tracks and numpy-generated tones under RAW_DATA, contradicting the authenticity rule (STRUCTURE.md:54) and the catalog's '0 files PLANNED'.
- (studies-hyperbolic-applied) PII note: agricultural repo path reports/percipient_reports/2026-06-30-*/ contains a session participant's first name; path redacted in this JSON.
- (studies-hyperbolic-applied) Emitter corpus coverage: Russian mirrors (*.ru.md), 35 reserved-slot stubs and per-dataset third-party provenance READMEs are not given individual doc rows; they are templated duplicates.
- (studies-gfs-gms-dreams) GFS Track 2 MASTER_product still asserts a 'working product with a live API' and 5-pass pipeline; Track 4 shows no analyze route on the product domain since 2026-08-06 and no single valid pass count.
- (studies-gfs-gms-dreams) GFS kapusta-rating-mechanism.md:19, MASTER_pipeline.md:50 and cross-track-synthesis.md:78 keep 'holder ASRP LLP'; identifiers.md:32 says applicants are three individuals. GMS README:61 and dream data-pipeline:48 repeat the LLP claim.
- (studies-gfs-gms-dreams) GFS narrative says Kapusta settles over QRL (kapusta-rating-mechanism.md:35); GMS ecosystem-relations.md:198 says no source states Kapusta runs on QRL.
- (studies-gfs-gms-dreams) Paper 2 summary gives 158 dreams with a split 86/34/16 that sums to 136 (paper-jjr-forecasting.md:36).
- (studies-gfs-gms-dreams) Dream-sync summary states lucid-dream count 62→48 as −33%; arithmetic gives about −23% (MASTER_dream-synchronization.md:59); '16 days' of viewing vs dates 06-04…06-24.
- (studies-gfs-gms-dreams) Lucid-induction track gives percentages (90% / 10%) but no sample size anywhere in the repo text; protocol detail is marked TO VERIFY against the PDF.
- (studies-gfs-gms-dreams) GMS has three status labels: metadata 'Preliminary', MASTER 'Active 2023–2026' (product page), research-hub 'Planned' (GFS decision-queue.md:155).
- (studies-gfs-gms-dreams) GFS MASTER_reconciliation.md:68 says asrp.memory has not absorbed the 2026-08-06 cutover; asrp.memory rnd.md and claims-ledger C9–C14 now do, so that repo statement is stale.
- (studies-gfs-gms-dreams) RG 370913525: dream and GFS studies call it fabricated and removed; asrp.memory identifiers.md:68 marks it as disputed, noting it appears in sources/research-hub.
- (studies-gfs-gms-dreams) Site and Tracks 1–3 say 'up to 3 real events' per dream; code default per Track 4 is 10 (gfs-gms-ecosystem-map.md:60).
- (studies-gfs-gms-dreams) ASRP.art patent: GMS ecosystem-relations.md:141 treats No. 327274 (2024-11-18) vs KZ 2025/0592.1 as unresolved; asrp.memory identifiers.md:54 records 327274 as a priority claim that evolved into 0592.1.
- (studies-gfs-gms-dreams) Founder Catalyst / Techstars deck is not in the GFS study repo; it is only referenced in Track 4 raw notes as an unreconciled draft with an unverified DOI.
- (studies-inspira-drift-journal) Paper title and authorship differ: study hub says 'Methodology for Correcting Breathing Patterns via Biofeedback', co-author Banchenko; journal gives longer title and six authors led by Ovseannicova.
- (studies-inspira-drift-journal) Hub claims the paper validates the DAAT Crystal respiratory biosensor; the article text never mentions DAAT Crystal, ECG, AI analysis or 22 methodologies.
- (studies-inspira-drift-journal) Article 001 header date 'Sept. 13, 2025' conflicts with DOI year 2026 and DB publication date 2026-04-11.
- (studies-inspira-drift-journal) Article 001 percent changes in Tables 2-3 do not match their Pre/Post values (e.g. QoL 58.7 to 74.9 stated as 19.11%); 'more than 25%' RR drop vs table -24.70.
- (studies-inspira-drift-journal) drift hub records 'BCI review reviews ASRP.drift' while admitting the PDF is unread; memory's lineage notes the PDF text does not mention drift.
- (studies-inspira-drift-journal) Memory overview lists drift stage as 'Development'; the drift repo states only that status/API/roadmap/code/demo are not published.
- (studies-inspira-drift-journal) Journal name varies: 'ASRP Journal of Ontology & Complex Systems' (001/002 metadata), 'ASRP.science' (003), 'ASRP Science' (study hubs); 'peer-reviewed' label has no supporting process evidence in repo.
- (studies-inspira-drift-journal) Article 002 issue numbering unresolved (PDF 'Issue No.2' vs site 'Issue 1 Article 2'); RU abstract lacks the sixth-section paragraph present in EN.
- (studies-inspira-drift-journal) Memory files do not know DOI 10.66082/asrp-2026-003 and mark texts of 001/002 as locally unavailable, though the journal submodule now contains them.
- (studies-inspira-drift-journal) Article 003 Figure 1 shows a 'Groq' blinded detector at 33.3% that the running text never mentions.
- (studies-inspira-drift-journal) drift metadata says visibility public while repo is private; exam_status TO VERIFY while patent card says examination ongoing after renumbering.
- (studies-daat-crystal) README badge/At a glance says status 'recruitment' while protocols checklist shows all 7 pre-data steps Open and ethics approval absent; issues #3-#7 due Q2-Q3 2026 are still open in Nov 2026.
- (studies-daat-crystal) Memory (rnd.md:72, overview.md:96) says the study 'validates DAAT Crystal' and 'results pending'; repo has a protocol only, Inspira-X not operated, no results to be pending.
- (studies-daat-crystal) Fig. 15 caption says 64 photos and 7 videos; MANIFEST says 82 photos and 9 videos.
- (studies-daat-crystal) Literature counts inconsistent: 719 sources (131 + six bases) vs six bases '653 entries, 620 unique'.
- (studies-daat-crystal) Patent statuses in README (0914.1 'scientific publication pending'; 413554 no status) differ from memory registry (0914.1 not in cabinet; 413554 = cabinet 2026/0347.1).
- (studies-axionetic-art) Memory says cabinet 2026/000010 is a renumbering of KZ 2025/0592.1; repo says 2026/000010 is PCT/KZ2026/000010 deemed withdrawn 2026-05-12 while 0592.1 (KZ 380648) is in substantive exam. Reconcile with Kazpatent extracts.
- (studies-axionetic-art) Memory/ecosystem sources use 'SPR' and 'SPR-certified Mental Objects'; the repo never uses SPR or Mental Object, and says neurodata-to-value is NOT SUPPORTED.
- (studies-axionetic-art) Memory lists Rebis as partner and Neiry as viewer-impact measurement; repo has 0 Rebis mentions and Neiry only as supported-device list with integration task Todo.
- (studies-axionetic-art) Repo patent index conflicts on KZ 327274 priority date (18 vs 24 Nov 2024); canonical 2024-11-18, official receipt absent.
- (studies-axionetic-art) BCI review year: PDF metadata 2025-01-12 vs repo label 2026 (OQ-022).
- (studies-uap) README says all eleven tracks available (line 106) but RU line 108 says ten active, track 10 reserved; Track 7 'Available' vs 'placeholder' in graph README.
- (studies-uap) Outreach to DoE/LANL (first reader), NSWC IHD, Stanford/Nolan has no evidence in repo text; NSWCIHD appears only as author of an external LinkedIn post; Nolan only as PiAS author.
- (studies-uap) AI report 0.98 (cropped) vs 0.8912 (full photo, indistinguishable from echinoid fossils) while reference calls material 'biometal'; discrepancy not discussed.
- (studies-uap) memory says Lazar fails 5/5 OSINT criteria; repo shows S-4 and gravity narratives fail criteria 1-3 while Element 115 passes as standard physics; no '5/5' wording found.
- (studies-uap) Chernobrov period/counts inconsistent: 1988-2017 vs 1982-2017 vs Kosmopoisk 1980/1988; ~22 vs 21(19 distinct) transcripts.
- (courses-science) Memory entity uap-course-agent-team gives 52, 14-agent, and 'Состав (24)' simultaneously; repo: 52 current, 14 initial, 24 stale heading; .opencode/agent file count not verifiable in sparse clone.
- (courses-science) modules/README.md:27-38 lists 8-module OCW map with phantom module 07 ECP; only 6 modules exist.
- (courses-science) Three different UAP course titles in course.yaml:5, SYLLABUS.md:4-6, .asrp/context.md:9.
- (courses-science) hyperbolic-field-theory entity ties H-field to Finsler geometry; the Finsler course contains no such claim, so the tie lives only in memory/ASRP publications.
- (courses-science) education.md:74 says 14-agent team; registry says 52.
- (courses-school) Memory education.md: Tarot 25 lessons, Lucid 33, Bodybuilding for Women; repos show 10, 7 (53 on platform), 10 and no 'women' anywhere. Metrics come from the site crawl, not the repos.
- (courses-school) Memory education.md:59 attaches TXu002122428 to a 'TARO' reference repo that is not in courses-hub; the tarot course repo never mentions the registration, only the platform thread title resembles it.
- (courses-school) Memory places Extrasensory as psychophysiological; the repo's own reviews describe an esoteric author model with author_model/contested/mainstream labels.
- (courses-school) Extrasensory is internally inconsistent: 15 vs 16 source videos, COURSE_STRUCTURE says 21 lessons/7 modules while README says 40/9.
- (courses-engineering) education.md:57 держит все шесть в «0/0» без объёма; в репо — 10 или 52 написанных урока.
- (courses-engineering) Название автора: «Bachenko» в project.yaml vs «Banchenko» в памяти.
- (courses-engineering) embedded-systems: syllabus 24 лабы vs calendar 15 vs labs/README 28; лабораторных заданий нет.
- (courses-engineering) microelectronics: course.yaml обещает CMOS/timing, уроков по ним нет.
- (research-hub) README caveat says rows 1 and 8 are ASRP-imprint and rows 3, 4, 6 are conceptual; the table shows imprint rows 1 and 9 and conceptual rows 3, 5, 7. Row numbers in the caveat are stale.
- (research-hub) CLAUDE.md still calls journal/documents and researchgate/ unimplemented and cites flat reports/<name>.pdf paths; README/metadata say Stream 3 was connected 2026-07-19 and reports are nested folders.
- (research-hub) Lucid-dreaming paper: 18 volunteers, '11 people dropped out', then 'of the remaining 11 participants, 7 completed'. Arithmetic is inconsistent; dropouts are relabelled as the control group.
- (research-hub) Dream-synchronisation paper: abstract says lucid-dream frequency 'remained stable'; results say it fell from 62 to 48, called 33% (arithmetically about 23%). 'Risen to 100%' sits beside 1/6 → 8/30.
- (research-hub) Forecasting paper: Discussion says dream–market correlations were 'demonstrated', yet reports R²=0.111, non-significant coefficients, and calls coincidences 'extremely unlikely coincidences'. 158 dreams split 86/34/16 sums to 136.
- (research-hub) README states the BCI review is 'written around' ASRP.drift; the PDF's extracted text never mentions drift or any ASRP device. Report metadata has study_repo null while the registry row links studies/asrp-drift.
- (research-hub) BCI review announces '30 devices' but its list page names 12 makers; README says it covers 'experimental analysis' though no ASRP experiment appears. Report is Russian-only.
- (research-hub) Report READMEs for dream-synchronisation and GMS/GFS say 'no dedicated study repository'; the root registry links them to banchenko-dream-research, global-forecasting-system and gms. Lucid-dreaming row cites lucid-dreams-course instead.
- (research-hub) Grivtsova paper date: registry and hub metadata say 2024-08; report metadata says 2024-09 (published 05 Sep 2024). Citation says pages 1-11; PDF footers and README say 15 pages.
- (research-hub) Title of the Grivtsova paper spells 'Bancheko' throughout; hub keeps the misspelling. Forecasting paper cites the dream-synchronisation paper with DOI 10.17605/OSF.IO/BKFHX, not 10.33140/iimj.02.01.06.
- (research-hub) Lucid-dreaming co-author is 'Saveliev L.V.' (Arambol, India). Not evidently ivan-savelev (I.V. Savelev, DNA Resonance Research Foundation); do not merge without external check.
- (research-hub) Author order differs between report metadata and PDFs (forecasting, GMS/GFS). Titles drift: Ovseannicova is CBE in 2025-01 and CBO in 2025-10; Shishkin is CSO in 2024, Savelev CSO in 2025.
- (research-hub) GMS whitepaper cites the forecasting work as an OSF preprint (2wh6s) with a longer 'Banchenko-Market' title; registry row 10 lists another OSF item (3k7tn). Relationship between these OSF records is unresolved.
- (research-hub) Entity list types lev-shishkin, tatyana-burilova and olena-mutsalkhanova-yushchenko as person·external, but papers title them CSO, CFO and CFO/CVO of ASRP. Blokhin, Nekhaev, Budanova, Bukach have no entities.
- (research-hub) GMS whitepaper says ASRP Science 'will be launched soon' and Kapusta emission is 'prepared'; hub labels all as conceptual. kapusta-money and asrp-exchange entities should carry that not-deployed status.
- (research-hub) Not readable locally: Banchenko-Market PDF (file: null), both ASRP Science articles (journal/documents empty) and all 14 study repos. Inspira-X validation claims and sample sizes therefore remain uncaptured here.
- (research-hub) Lucid-dreaming and dream-synchronisation PDFs print participants' names with blood-test and practice data; these were deliberately not recorded. Memory pages should cite aggregate figures only.
- (ecosystem-web) UK entity: README, MONEY_FLOW and chronology say "reinstatement/reinstating"; entity list titles asrp-uk-entity "dissolved 2019". Conflict Rule: check Companies House.
- (ecosystem-web) Patent counts differ: README "6 Kazpatent + 1 PCT + 1 US Copyright"; asrp.tech/patents "KZ Applications 7, US Copyrights 2"; MONEY_FLOW "8 patents" in TOO and 9 IP assets.
- (ecosystem-web) MONEY_FLOW lists pat-gms and pat-banchenko-tech; README patent table (7 rows) and asrp.tech/patents have no GMS or Banchenko-Technology filing or number.
- (ecosystem-web) Body Food System copyright year: README and chronology place TXu002116250 in 2024; commerce-hub README says 2018-09-08, with 2018 product docs.
- (ecosystem-web) DAAT revenue status: MONEY_FLOW marks direct sales "realised"; README says pilots are "not revenue-stage pipelines"; no price or sales figures anywhere.
- (ecosystem-web) Yeast study OSF ID: README and chronology give osf.io/Jgt3h; presentations source-map gives osf.io/vxkum. Blood Plasma OSF/DOI appear only in presentations.
- (ecosystem-web) Patron tiers: README and chronology say 7 tiers; asrp.tech/patrons page shows 6 levels; README Support line lists different tier names (Strategic Partner, Major Patron).
- (ecosystem-web) GFS on asrp.tech is "monitoring and optimization of energy flows"; README and patent page describe dream/biosensor-based event forecasting.
- (ecosystem-web) Arcanum12th scale: README "~10 courses in pilot"; catalog 14 courses, 8 with zero lessons, max 127 students; landing claims 250K+ students, 1,800+ courses, 1.2M students.
- (ecosystem-web) Robert Cardillo: chronology calls him former NGA director; README describes Configuration Management at NSWC IHD W7. Likely two different people conflated.
- (ecosystem-web) Florida LLC role: README/MONEY_FLOW "operational/commercial", KZ TOO patent holder; transparency page calls LLC "the US holding company" and KZ entity a "subsidiary".
- (ecosystem-web) LLC name change: README and chronology 28 Feb 2018; transparency page lists it as "2019 Name Change".
- (ecosystem-web) Graph README header says 147 entities/245 connections/16 types; its own table totals 115 entities/138 connections and text says 14 types; entity list has 148.
- (ecosystem-web) Team composition: live team page has 7 people without Bilovodenko, Sepehri, Grivtsova; whitepaper author table has those three but not Zmiienko, Kryliuk, Gromyko.
- (ecosystem-web) Graph README line 101 names the Czech cultured-meat partner, while entity czech-cellular-meat-partner is "name withheld"; treat the name as not cleared for publication.
- (ecosystem-web) ASRP.drift "peer-reviewed publication" (International Internal Medicine Journal, 2024) and patent status "registration pending" are cited as proof; neither is in the 8-paper list.
- (ecosystem-web) asrp.art, asrp.shop, asrp.market, asrp.exchange domains were dead; ASRPshop "domain reportedly acquired"; products exist only as asrp.tech project pages.
- (ecosystem-web) Arcanum12th footer gives Astana, Kazakhstan with ASRP LLC copyright; KZ TOO is registered in Baikonur. No entity for an Astana presence.
- (ecosystem-web) ecosystem-map/QUESTIONS.md is referenced by whitepaper README (line 66) but absent from the submodule; reconciliation of team listing is therefore missing.
- (ecosystem-web) Roadmap mentions CH17 and "17-ch modulation" (README:904) besides Channel-19/21; entity channel-19-21-taxonomy does not cover channel 17.
- (ecosystem-web) asrp.media "100+ articles in 13 languages / 23+ authors" appears only as Arcanum12th cross-promo; 29 articles actually migrated.
- (ecosystem-web) Collaborations page presents Tesla Business Program and DARPA BAA registration as "partners"; README itself says DARPA access is not an award.
- (media-documents) README/metadata say 29 documents; documents/ holds 29 article folders (plus README.md; recounted 2026-11-19), brief said 30.
- (media-documents) Claims published results of Banchenko Algorithm study in British journal "Brain and Nerves"; not matched to a DOI in entity list (pub-lucid-dreaming-induction) - verify.
- (media-documents) ASRP expanded variously as Advanced Scientific Research Projects, Advanced Science Research Projects, and "& Association of Sleep Research Projects"; names differ across articles.
- (media-documents) Banchenko spelled Banshenko/Banshchenko/Banchenko inconsistently; "alliance ASRP" archive claim (dubna) is unverifiable and marketing-framed.
- (media-documents) Banchenko interview asserts extraterrestrial-artifact market and time-travel control; presented as fact-like speculation, must not be recorded as established.
- (media-documents) Saveliev interview cites ASRP-related DNA work; entity ivan-savelev role is not tied to a specific publication here.
- (press) ASRP not named at all in: Moon/Yenisei, Havana, Ryazan ritual (kp.ru), postpartum, Keys to Subconscious, IHNA study, how-to-learn, What-motivates, FacePay, Word-of-God, IQ, return-BTC, winter insomnia, insomnia, shared-dreaming, dream-market goods.
- (press) Slug 'who-will-lead...dmitry-panshinco...' names Dmitry Panshin but article text is an interview with Denis Banchenko; slug/title mismatch.
- (press) Roles of Banchenko differ from entity list (person·team): head of SMP Robotics European office (2021), 'mystic, psychokinetic', independent researcher, 'writer', 'inventor and software engineer'; 2021 text says he headed 'Perspective Research and Development' (St. Petersburg), 2024 says 'Advanced Scientific Research Projects' (St. Petersburg).
- (press) postnews.ru piece names group 'Advanced Research and Development' and 'Sleep Research Projects', not 'Advanced Scientific Research Projects'; match probable, undated. tproger expands ASRP as 'Advanced Scientific Research Projects & Association of Sleep Research Projects'.
- (press) Unverified/self-hosted only (no outlet found): alimentation, how-to-learn, return-BTC, shared-dreaming, insomnia (arq); study-of-clear-dreams and sleep-quality are only probable matches; the-future-belongs lists only short summary.
- (press) Kapustin is styled 'CTO' (tproger) and 'technical director' (AiF 2024), and 'CTO of the AI Project Development Department'; dates in index.json vs meta differ for some PRIME items (published 2023-07-18/31 vs recorded 2023-08/10).
- (press) Kapustin-authored tproger pieces are self-promotional; shared-dreaming summary itself notes no peer review and a self-named method.
- (arcanum-docs-1) Several folders named content.en.md contain Russian text (artifacts, bits, electronics, communication, chosen-ones, hard-in-learning, part-four lack EN files); kak-zapuskat RU-named folder holds English text.
- (arcanum-docs-1) Neurointerface review has no ASRP author or affiliation in text; link to pub-bci-neural-review rests only on topic/hub listing, not document content.
- (arcanum-docs-1) Crystals document says hyperbolic fields lack experimental support, while hyperbolic-* entities are ASRP projects; tension to note for claim status.
- (arcanum-docs-2) Crystalline hypothesis docs are titled Ovsyannikova-Banchenko but body text names neither author nor DAAT/hyperbolic products; link to daat-crystal is only thematic.
- (arcanum-docs-2) Time-as-Medicine spells director as Valeria/Valeriya Ovsyannikova; entity slug uses Ovseannicova.
- (arcanum-docs-2) Several documents lack content.en.md (RU only), so EN-first pipelines miss about 13 docs of this half.
- (arcanum-docs-2) The Arcanum12th school articles claim magical efficacy; they conflict with the scientific framing of ASRP research documents.
