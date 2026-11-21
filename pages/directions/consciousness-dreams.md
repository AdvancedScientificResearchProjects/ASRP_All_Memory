---
id: consciousness-dreams
kind: direction
title: "Consciousness and dreams"
status: draft
updated: 2026-11-21
---

# Consciousness and dreams

## What it is
The oldest research line of ASRP: dreams (lucid dreaming first) as a measurable state of consciousness, then
the attempt to turn dreams and states of consciousness into data, forecasts and tradable objects. It holds one
real experiment (dream synchronisation), one bot, and a layer of architecture papers (GMS, GFS, Mental Object,
Kapusta) that is much larger than the code behind it.

## How it came to be
- 2023: the dream-synchronisation experiment [f:banchenko-dream-research.dream-sync-experiment-2023] and the first
  wave of media articles [f:era-2023-dream-publications.media-chronology]. The Arcanum12th bot appears the same year
  as a dream journal "based on the research" [f:arcanum12th-bot.origin-2023-media].
- The dream-journal bot is developed from 2023: its repository starts on 2023-07-18 [f:arcanum12th-bot.first-commit-2023-07-18] [f:arcanum12th-bot.dev-started-2023-owner]. A "2021" Kapusta trace in the API is only a migration file-name timestamp; the file was added in 2024 [f:kapusta-money.first-appearance].
- 2023-2024 articles on lucid dreams and blockchain funding lead into ASRP.art [f:asrp-art.publication-chain-2023-2026].
- 2024-10-06: the first public statement of "predict decisions from dreams" [f:gfs.idea-first-text-2024-10-06], 52 days
  before the first GFS filing [f:gfs-patent.first-application-filed-2024-11-27].
- 2025: GMS/GFS whitepaper [f:pub-gms-gfs-whitepaper.published-2025-01]; both patent families are withdrawn and refiled
  [f:asrp-art.withdraw-refile-parallel-gfs].
- 2026: protocol work (N-of-1 protocol) begins to appear, still without results
  [f:channel19-chocolate-study.design-and-phase].

## Chain: dreams to bot to forecast
| Link | Evidence |
|---|---|
| Experiment to publication | file: [f:pub-dream-synchronisation.doi] |
| Publication to media to bot | file (articles link to the bot): [f:arcanum12th-bot.media-chain] |
| Bot to GFS | claim only: code takes free text, not biosensor data [f:gfs.c10-biosensors]; reuse of the algorithm in GFS is not confirmed [f:kapustin-dream-match-search.reuse-in-gfs-unconfirmed] |
| GFS to forecast | not built: no analysis route in the live API [f:gfs.c9-no-routes] |
| GMS to Kapusta | design only [f:gms.s-gms-1] [f:kapusta-money.spec-repo-status] |

## Data readiness per dream-related line
Companion to the all-lines table in [[hyperbolic-field]]. Only the first row holds observations from a study; the other rows are code, specifications or plans.

| Line | Own data that exists | Design / specification only | Empty or absent |
|---|---|---|---|
| Dream research | Track 2: 8 participants, 366 dreams, 2023-05-05..07-30, 164 before and 202 after synchronisation [f:banchenko-dream-research.dream-sync-experiment-2023] [f:banchenko-dream-research.s-drm-1]; Track 1: 18 volunteers, 11 remained, 7 completed [f:banchenko-dream-research.s-drm-2] | Track 3 is abstract level only | no control group; the algorithm's effect has no evaluation [f:banchenko-dream-research.s-drm-5]; no Arcanum12th corpus, dataset or code in the study [f:banchenko-dream-research.s-drm-3] |
| Arcanum12th bot | code and history: first commit 2023-07-18, 191 commits to 2023-10-23 in the original repo [f:arcanum12th-bot.first-commit-2023-07-18] | | deployment and users not confirmed [f:arcanum12th-bot.last-commit-2026-11-07]; participant data is not stored in memory (PII rule) |
| GFS | live API: 24 paths, 33 operations, no analyze/forecast route [f:gfs.c9-no-routes]; versions v0.1.0 (2025-09-12) and v1.0.0 (2025-10-14) [f:gfs.build-versions-2025] | the forecast-requests module is specified, not built; GMS/GFS whitepaper | no biosensor input in code [f:gfs.c10-biosensors]; product plane unavailable since 2026-08-06 [f:gfs.api-disabled-2026-08-06] |
| GMS | none | paper design: Markdown/Mermaid/YAML only [f:gms.s-gms-1] | 0 code files, no dataset, no patent number [f:gms-patent.no-number] |
| Kapusta | an integer balance column in the platform database [f:kapusta-money.c11-balance] | spec repo: ledger and bridge are a simulation prototype [f:kapusta-money.spec-repo-status] | no token sale, no mainnet [f:kapusta-money.no-sale-no-mainnet]; no chain code found in 220 manifests [f:kapusta-money.c14-narrow] |
| ASRP.art | a limited local synthetic demo; 21 Crossref-checked references [f:asrp-art.s-axa-2] [f:asrp-art.s-axa-3] | design-only: certified evaluators, passport schema, rights matrix [f:asrp-art.s-axa-5] [f:asrp-art.artist-passport-specified] | no human-subject studies, no ethics approval, no replication [f:asrp-art.s-axa-7] [f:asrp-art.s-axa-8] |
| ASRP.drift | two primary documents: an application and a BCI review [f:asrp-drift.s-drf-1] | | no code, data or measurement; the PDF review is not in the repo (it is in the memory sources: a technology overview with no ASRP experiment [f:pub-bci-neural-review.no-own-experiment]) [f:asrp-drift.s-drf-5] |
| Channel19 chocolate | baseline stage only [f:channel19-chocolate-study.design-and-phase] | N-of-1 pre/post protocol | nothing in the repo is a Channel19 result; no electrophysiology recorded |

## Where the dreams -> journal -> patent -> money chain breaks
- **Evidence strength.** The one experiment is small and the paper itself says synchronisation does not raise lucidity [f:banchenko-dream-research.s-drm-1]; claims of causation have no control group [f:banchenko-dream-research.s-drm-5]. The experiment is reported in an outside journal (Opast) under a DOI [f:pub-dream-synchronisation.doi]; no independent replication is documented and no external review is documented.
- **Journal.** The dream-synchronisation paper (2024) and the GMS/GFS whitepaper (January 2025) were published outside ASRP.science [f:pub-dream-synchronisation.published-2024] [f:pub-gms-gfs-whitepaper.published-2025-01]; the in-house ASRP.science article on this line is the reincarnation essay, which admits no empirical proof [f:asrp-science.s-jrn-5].
- **Patent.** GFS: first application filed 2024-11-27, withdrawn 2025-04-01, refiled 2025-11-08 [f:gfs-patent.first-application-filed-2024-11-27] [f:gfs-patent.c13-withdrawn]; applicants are individuals, the claim that a company holds it is refuted [f:gfs-patent.c13-holder]. ASRP.art repeated the withdraw-refile pattern [f:axionetic-patent.first-application-withdrawn-2025-03-14]; its PCT is deemed withdrawn [f:axionetic-patent.pct-withdrawn]. No grant is documented [f:kazpatent.no-granted-patents]. The filings carry no data from the one experiment: the link from experiment to GFS patent is the shared name and idea only [f:gfs.chain-copyright-name-only].
- **Money.** The GFS site lists plan prices, but the live API has no forecast route and the product plane has been unavailable since 2026-08-06 [f:gfs.api-disabled-2026-08-06] [f:gfs.public-plans-prices-measured] [f:gfs.c9-working-product]; the DARPA abstract for GFS was rejected [f:darpa-2026-abstracts.three-rejected]; no revenue is documented [f:flow-money.revenue-unproven].
- Break points in order: effect not established (small sample, no control); algorithm reuse in GFS not confirmed [f:kapustin-dream-match-search.reuse-in-gfs-unconfirmed]; no forecast route; no payment.

## Own work vs taken from outside
| Layer | Owner |
|---|---|
| Dream-synchronisation experiment, the Banchenko Algorithm, the bot, GFS/GMS designs, Kapusta | ASRP's own (individuals as authors/applicants) [f:pub-dream-synchronisation.doi] |
| Theory anchors cited by the ASRP.art reference base: Tononi 2008 (integrated information, DOI 10.2307/25470707), Hameroff and Penrose 2014 (DOI 10.1016/j.plrev.2013.08.002), LaBerge 2000 (DOI 10.1017/S0140525X00574020), Voss 2009 (DOI 10.1093/sleep/32.9.1191) | external classics, Crossref-verified, not ASRP work [f:ref-tononi-2008-iit.doi] [f:ref-hameroff-penrose-2014-orch-or.doi] [f:ref-laberge-2000-lucid-dreaming.doi] [f:ref-voss-2009-lucid-dreaming.doi] |
| Kaplan 2024 in the same reference base | a YouTube podcast, not a paper; no DOI [f:asrp-art.kaplan-2024-not-a-paper] |
| Art-market figures (Art Basel and UBS) | external, not ASRP results [f:asrp-art.market-layer-2025] |
| Brain as H-field antenna | ASRP hypothesis on external Pavlov-Kokarev theory; no code or data [f:gfs.antenna-hypothesis] |

## Built on
- [[banchenko-dream-research]] (method and the only dataset), [[hyperbolic-field-theory]] (hypothesis, weak); [[kapusta-money]] (the 2021 points balance predates the concept, hypothesis lineage to [[arcanum12th-bot]]).

## Leads to
- [[arcanum12th-bot]], [[gfs]], [[gms]], [[asrp-art]], [[kapusta-money]], [[asrp-drift]],
  [[channel19-chocolate-study]]; ideas [[mnemonic-dream-synchronization]], [[mental-object]], [[brain-h-field-antenna]].

## Honest status
- Proven: one small self-report experiment [f:banchenko-dream-research.s-drm-2]; GFS has no forecasting route [f:gfs.c9-no-routes];
  GMS has no code [f:gms.s-gms-1].
- Stated: the whole chain from dream data to rated forecast [f:banchenko-dream-research.s-drm-4].
- Open: whether the first-appearance order (media idea, then filing) reflects one design; weak link only (hypothesis).

## How to say it outside
- "Dream research began in 2023 with a small self-report experiment; later papers propose forecasting and rating
  layers that are concepts, not working systems." Do not say the bot feeds a working forecast [f:gfs.c9-working-product].
