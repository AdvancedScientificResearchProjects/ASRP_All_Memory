---
visibility: internal
id: gfs
kind: project
title: "Global Forecasting System (GFS)"
status: draft
updated: 2026-12-13
---

# Global Forecasting System (GFS)

## What it is
A concept and code base for forecasting events from dream text (B2G/B2B pitch) [f:gfs.definition]. Today there are several private
repos (model, API, site, bot, infrastructure, study); the product plane does not serve forecasts. The study repo
(Global Forecasting System Study) is the evidence hub for it.
What the code does: it takes free text with a date and runs a four-stage core (event extraction, sphere classification, taxonomy mapping, news verification) [f:gfs.four-stage-core]; the verifier looks for matching news in fixed windows around the dream date [f:gfs.verification-windows-code]; an analysis returns no identifier and is not stored as a prediction record, so nothing is scored later [f:gfs.analyze-returns-no-id]; a separate call can save a record, but no outcome is recorded for it [f:gfs.code-prediction-store]. The code check of 2026-12-09 is summarised in [product code reality](product-code-reality.md).

## How it came to be
- Name collision: the 2018 US copyright "Global Foresight System" is Banchenko's personally [f:gfs.us-copyright-2018-08-27];
  the title differs from "Forecasting" [f:gfs.mf59-title].
- First public text of the idea: media interview 2024-10-06 [f:gfs.idea-first-text-2024-10-06], then the first filing
  [f:gfs-patent.first-application-filed-2024-11-27], withdrawn [f:gfs-patent.c13-withdrawn] and refiled
  [f:gfs-patent.refiled-2025-11-08]. This mirrors ASRP.art [f:asrp-art.withdraw-refile-parallel-gfs].
- Whitepaper with GMS in 2025 [f:pub-gms-gfs-whitepaper.published-2025-01]; the only empirical test is a 2024 regression on ten rows [f:global-forecasting-system.s-gfs-3].

## Publication lineage
Each step cites the one before it [f:gfs.publication-chain-cites]; the first step is linked only by name [f:gfs.chain-copyright-name-only].
1. **Name, 2018.** US Copyright TXu002114560 "Global Foresight System", registered 2018-08-27 to Banchenko personally [f:copyright-txu002114560.registration]. No document shows the 2024 design derives from it (hypothesis: continuity of the idea).
2. **Methods.** Lucid-dreaming induction paper (Banchenko Algorithm), 2023-03-24, DOI 10.15761/JBN.1000134 [f:pub-lucid-dreaming-induction.doi] [f:pub-lucid-dreaming-induction.submit-accept-publish-2023]; dream-synchronisation paper, published 2024-01-29, DOI 10.33140/IIMJ.02.01.06 [f:pub-dream-synchronisation.doi] [f:pub-dream-synchronisation.submit-accept-publish-2024]. The forecasting paper cites both as its methods.
3. **Banchenko-Market, 2023-08.** Moscow Economic Journal, DOI 10.55186/2413046X_2023_8_8_414 [f:pub-banchenko-market.doi] [f:pub-banchenko-market.published-2023-08]; the idea has press traces from 2022-01-25 [f:banchenko-market.first-appearance].
4. **Forecasting paper (Banchenko-Technology), 2024-07-04.** DOI 10.33425/2690-8077.1119 (Japan Journal of Research) [f:pub-forecasting-banchenko-technology.doi] [f:pub-forecasting-banchenko-technology.submit-accept-publish-2024]; the earliest text under the name GFS [f:gfs.first-appearance].
5. **GMS/GFS whitepaper, 2025-01.** DOI 10.33140/JIBF.03.01.03, "a logical continuation" of the 2023 market paper [f:pub-gms-gfs-whitepaper.doi] [f:pub-gms-gfs-whitepaper.published-2025-01].
6. **Kazpatent application KZ 2025/1096.1,** filed 2025-11-08, by the three founders as individuals [f:gfs-patent.number-and-filing] [f:gfs-patent.applicants-three-cofounders]; predecessor 2024/1018.1 withdrawn [f:gfs-patent.predecessor-2024-1018-1].
Honest reading: the chain is documented by citations (steps 2 to 5) and by dates (step 6); it is a paper trail, not evidence that forecasting works. The forecasting paper's regression tables are extractable text: ten cases, no significant coefficient, R2 = 0.111 [f:pub-forecasting-banchenko-technology.regression-tables-values]. The 2026 founder deck lists all 13 published forecasts with ASRP's own status grading and claims no accuracy rate [f:gfs-founder-catalyst-deck-2026.thirteen-forecasts-status-table] [f:gfs-founder-catalyst-deck-2026.no-accuracy-claimed]. The 2024 press interview on a "market of dreams" came 24 days before step 4 [f:gfs.media-precursor-2024-06-10] (hypothesis: a media precursor).

## Inventory of the forecasting work (dossier of 2026-11-21)
Roles, not names, except published authors. "Where" is the home of the record.

| Item | Date | Made by | Where | Status |
|---|---|---|---|---|
| US copyright "Global Foresight System" | 2018-08-27 [f:gfs.us-copyright-2018-08-27] | founder, personally | US Copyright Office | registered; name only |
| Dream-analysis stack article (similar-dream search precursor) | 2023-06-16 [f:press-2023-06-16-tproger-ai-lucid-dreams.what] | CTO, guest article | tproger.ru | live; no forecasting content [f:kapustin-dream-match-search.precursor-2023-architecture] |
| Banchenko-Market paper | 2023-08 [f:pub-banchenko-market.published-2023-08] | ASRP authors | Moscow Economic Journal | published |
| "Economy of dreams" interview | 2024-06-10 [f:press-2024-06-10-economy-of-dreams.what] | founder | AiF Samara | press, ASRP voice |
| Forecasting paper (Banchenko-Technology) | 2024-07-04 [f:pub-forecasting-banchenko-technology.submit-accept-publish-2024] | 14 authors [f:pub-forecasting-banchenko-technology.licence-cc-by-4] | Japan Journal of Research | published; ten-row null regression [f:global-forecasting-system.s-gfs-3] |
| "Predict decisions from dreams" interview | 2024-10-06 [f:gfs.idea-first-text-2024-10-06] | founder | ASRP.media | published |
| First GFS patent application | 2024-11-27, withdrawn 2025-04-01 [f:gfs-patent.c13-withdrawn] | three founders as individuals | Kazpatent | withdrawn |
| GMS/GFS whitepaper | 2025-01 [f:pub-gms-gfs-whitepaper.published-2025-01] | ASRP authors | Journal of Investment, Banking and Finance | published; design only |
| Hackathon prototype (v0.1.0) | 2025-09-07..11, v0.1.0 2025-09-12 [f:gfs.build-versions-2025] | team of six (roles: web, bot, mapping, science, stage) [f:asrp-tech.events-page-gfs-hackathon-demonstration] | Theta EuroCon / BlockJam, Berlin | presented; no award [f:theta-hackathon-berlin.c12-win] |
| v1.0.0 "Production" | 2025-10-14 [f:gfs.build-versions-2025] | engineering | private gfs-* repos | engine real, 407 commits [f:gfs.engine-code-size] |
| AstanaHub Digital Bridge pitch | 2025 [f:gfs.digital-bridge-2025-not-selected] | ASRP | AstanaHub | not selected |
| Investor screening (Allosta Partners) | 2025-10-19 and 2026-09-18 [f:allosta-partners-screening.rejected-2025-and-2026] | ASRP | fund | rejected twice |
| Second GFS application KZ 2025/1096.1 | 2025-11-08 [f:gfs-patent.refiled-2025-11-08] | three founders as individuals | Kazpatent | substantive examination [f:gfs-patent.stage] |
| LLM prediction-market dry run | 2026-02-13 [f:gfs.llm-market-dry-run-2026] | engineering | internal note | virtual money; 5 positions, none won |
| gfs-mcp (71 tools) | 2026-03-22 [f:gfs.mcp-71-tools] | engineering | private repo | unpublished |
| Techstars Founder Catalyst application and deck | 2026 [f:gfs-founder-catalyst-deck-2026.what-it-is] | founders | Techstars | not selected 2026-09-17 [f:techstars-founder-catalyst-2026.not-selected-2026-09-17] |
| Public forecast path switched off | 2026-08-06 [f:gfs.c9-410] | engineering (security fix) | product domain | 410 Gone; no forecast route [f:gfs.c9-no-routes] |
| DARPA abstract PA-026 | rejected 2026-08-19 [f:darpa-2026-abstracts.three-rejected] | ASRP | DARPA | rejected |
| Design step: one-school loop | 2026-08-12 [f:gfs.design-step-school-loop] | owner and agents | study design folder | decisions, nothing built |
| Two videos (product collage, stage pitch) | added 2026-11-17 [f:gfs.videos-added-2026-11-17] | not documented | study media folder | stored |
| Sealed Log campaign drafts, five application packs, two films | 2026-11-17 [f:gfs-sealed-log-campaign.five-application-packs] [f:gfs-sealed-log-campaign.films] | campaign agents | crowdfunding repo | drafts; nothing submitted |
| Old Kickstarter draft 1930095567 | date not documented [f:gfs-sealed-log-campaign.old-kickstarter-draft] | ASRP | Kickstarter (creator view) | unpublished; claims unusable |
| Study literature base | 2026-11-20 [f:global-forecasting-system.references-base-2026-11-20] | agents | study references/ | merged 21 Nov |

## Measured: forecasts made, sealed, scored
- **Made.** The site lists 13 dated forecasts with ASRP's own labels [f:gfs.prediction-log-site-2026-11-11]; the deck grades the same 13 differently [f:gfs-founder-catalyst-deck-2026.thirteen-forecasts-status-table] [f:gfs.prediction-log-labels-disagree]. One entry is claimed as a hit in one place and "not realized" in another [f:gfs.nuclear-flag-contradiction].
- **Sealed.** None. No forecast is documented as time-stamped by an outside party before its outcome [f:gfs.no-scored-track-record].
- **Scored.** None. No question text, resolution rule, probability or base rate exists for the logged forecasts, and the engine does not store a prediction record after an analysis [f:gfs.analyze-returns-no-id]. The only published number is the ten-row regression with no significant coefficient [f:global-forecasting-system.s-gfs-3]; a language-model market trial lost on virtual money [f:gfs.llm-market-dry-run-2026].
- Verdict: there is no real track record. See [[sealed-log]] for what a fair test needs.

## Outside literature and verdicts
- The study's literature base checks the papers and the campaign against outside sources [f:global-forecasting-system.references-base-2026-11-20].
- Neither paper cites the forecast-scoring literature, preregistration or the failed replications of precognition [f:global-forecasting-system.papers-cite-no-scoring]; the largest preregistered replication found chance [f:sealed-log.nearest-precedent-transparent-psi].
- The 2024 paper reproduces source abstracts in the first person [f:global-forecasting-system.paper-abstracts-first-person] and cites several sources for things they do not say [f:global-forecasting-system.citation-misreports-count].
- Public statements about GFS that ASRP's own evidence contradicts (the "can surpass Aladdin" line, the hackathon badge, the working product, biosensor input) are kept in the public claims register: [public claims](../flows/public-claims.md).

## Built on
- [[pub-lucid-dreaming-induction]], [[pub-dream-synchronisation]], [[pub-banchenko-market]] (cited by the forecasting paper; see Publication lineage); [[copyright-txu002114560]] (name only, hypothesis).
- [[banchenko-dream-research]] (lineage, hypothesis); [[kapustin-dream-match-search]] (reuse unconfirmed) [f:kapustin-dream-match-search.reuse-in-gfs-unconfirmed];
  [[brain-h-field-antenna]] (hypothesis) [f:gfs.antenna-hypothesis].

## Leads to
- [[pub-forecasting-banchenko-technology]] and [[pub-gms-gfs-whitepaper]] (the publication chain above); [[gfs-patent]]; [[gms]] (whitepaper umbrella); [[kapusta-money]] (named rating mechanism) [f:kapusta-money.rating-mechanism-from-gfs-patent].
- Recorded next design step: a closed loop at the scale of one school, adults only, without money (a decision about what to build, not a result) [f:gfs.design-step-school-loop].
- [[gfs-sealed-log-campaign]], which applies [[sealed-log]]: a draft crowdfunding campaign that would pay for the first sealed, pre-scored test [f:gfs-sealed-log-campaign.what-and-status].

## Honest status
- Proven: no analysis or forecast route in the live API [f:gfs.c9-no-routes]; old path disabled [f:gfs.c9-410]; "Active" means billing only [f:gfs.c9-active-label];
  code accepts free text, not biosensor data [f:gfs.c10-biosensors].
- Stated: hackathon win, live API, patent held by the LLP [f:global-forecasting-system.s-gfs-4]; applicants are three individuals [f:gfs-patent.applicants-three-cofounders].
- Proven (limits): the verification windows are a generalisation from twelve cases in the 2024 paper [f:gfs.windows-origin-twelve-cases]; that paper states the survivorship objection to its own idea [f:gfs.paper-2024-self-critique]; per-statement verdicts are not a track record, and calibration was never established [f:gfs.verdict-not-a-track-record].
- Proven (process): the study's four adversarial passes each narrowed a headline finding [f:global-forecasting-system.adversarial-passes-narrowed].
- Open: stage of the application [f:gfs-patent.stage]; request lifecycle and billing never built [f:global-forecasting-system.s-gfs-7]; which labelling of the published forecasts is current [f:gfs.prediction-log-labels-disagree].
- Proven (track record): nothing sealed, nothing scored [f:gfs.no-scored-track-record].

## How to say it outside
"GFS is a forecasting concept with an early code base; a patent application is pending and no forecasting service is live."
Never "working product" [f:gfs.c9-working-product] or "company patent" [f:gfs-patent.c13-holder].
