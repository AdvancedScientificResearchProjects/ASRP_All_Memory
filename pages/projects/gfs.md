---
id: gfs
kind: project
title: "Global Forecasting System (GFS)"
status: draft
updated: 2026-11-21
---

# Global Forecasting System (GFS)

## What it is
A concept and code base for forecasting events from dream text (B2G/B2B pitch) [f:gfs.definition]. Today there are several private
repos (model, API, site, bot, infrastructure, study); the product plane does not serve forecasts. The study repo
(Global Forecasting System Study) is the evidence hub for it.
What the code does: it takes free text with a date and runs a four-stage core (event extraction, sphere classification, taxonomy mapping, news verification) [f:gfs.four-stage-core]; the verifier looks for matching news in fixed windows around the dream date [f:gfs.verification-windows-code]; an analysis returns no identifier and is not stored as a prediction record, so nothing is scored later [f:gfs.analyze-returns-no-id].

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

## Built on
- [[pub-lucid-dreaming-induction]], [[pub-dream-synchronisation]], [[pub-banchenko-market]] (cited by the forecasting paper; see Publication lineage); [[copyright-txu002114560]] (name only, hypothesis).
- [[banchenko-dream-research]] (lineage, hypothesis); [[kapustin-dream-match-search]] (reuse unconfirmed) [f:kapustin-dream-match-search.reuse-in-gfs-unconfirmed];
  [[brain-h-field-antenna]] (hypothesis) [f:gfs.antenna-hypothesis].

## Leads to
- [[pub-forecasting-banchenko-technology]] and [[pub-gms-gfs-whitepaper]] (the publication chain above); [[gfs-patent]]; [[gms]] (whitepaper umbrella); [[kapusta-money]] (named rating mechanism) [f:kapusta-money.rating-mechanism-from-gfs-patent].
- Recorded next design step: a closed loop at the scale of one school, adults only, without money (a decision about what to build, not a result) [f:gfs.design-step-school-loop].

## Honest status
- Proven: no analysis or forecast route in the live API [f:gfs.c9-no-routes]; old path disabled [f:gfs.c9-410]; "Active" means billing only [f:gfs.c9-active-label];
  code accepts free text, not biosensor data [f:gfs.c10-biosensors].
- Stated: hackathon win, live API, patent held by the LLP [f:global-forecasting-system.s-gfs-4]; applicants are three individuals [f:gfs-patent.applicants-three-cofounders].
- Proven (limits): the verification windows are a generalisation from twelve cases in the 2024 paper [f:gfs.windows-origin-twelve-cases]; that paper states the survivorship objection to its own idea [f:gfs.paper-2024-self-critique]; per-statement verdicts are not a track record, and calibration was never established [f:gfs.verdict-not-a-track-record].
- Open: stage of the application [f:gfs-patent.stage]; request lifecycle and billing never built [f:global-forecasting-system.s-gfs-7].

## How to say it outside
"GFS is a forecasting concept with an early code base; a patent application is pending and no forecasting service is live."
Never "working product" [f:gfs.c9-working-product] or "company patent" [f:gfs-patent.c13-holder].
