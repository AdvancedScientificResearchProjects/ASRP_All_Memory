---
visibility: internal
id: public-claims
kind: flow
title: "Flow: ASRP's public claims (register)"
status: draft
updated: 2026-11-21
---

# ASRP's public claims

**What it is.** The register of factual claims that ASRP and its people made to outside audiences: press interviews and
guest articles (2021-2025), ASRP.media articles (2023-2025), the asrp.tech, asrp.media and asrp.science pages, the
journal's own articles, and one public repository README. Each claim is a fact in `brain/facts/public-claims.yaml` with
its support status, its quote, where and when it was said, and the facts it was checked against (`refs`).

How to read the status: **supported** = an ASRP document or a record shows it (fact status `proven`);
**stated only** = ASRP says it and its own evidence does not reach that far (`stated`); **contradicted** = ASRP's own
documents or the public record say otherwise (`refuted`); **NOT FOUND** = no evidence anywhere in memory (`open`).

## Evidence status
- **file:** every claim below is quoted from a file in memory or a live page fetched on 2026-11-21; the support verdict is matched against memory facts and the per-study digests of 2026-11-20.
- **self-report:** claims inside ASRP's own channels (ASRP.media, Habr and tproger articles by ASRP's CTO) are ASRP's voice even when an outside guest speaks.
- **claim only:** the 30 NOT FOUND items have no evidence behind them at all.

## The register in one table (58 claims)

| Area | Supported | Stated only | Contradicted | NOT FOUND |
|---|---|---|---|---|
| Medical and health (16) | 0 | 2 | 3 | 11 |
| Science and results (7) | 0 | 3 | 1 | 3 |
| Prediction (3) | 0 | 0 | 1 | 2 |
| Products and devices (6) | 0 | 1 | 2 | 3 |
| Status and credentials (12) | 4 | 2 | 5 | 1 |
| Partners (5) | 0 | 1 | 0 | 4 |
| Money (4) | 0 | 2 | 0 | 2 |
| UAP and named organisations (5) | 0 | 0 | 1 | 4 |

Counts are by the `support` field of the 58 facts (agent count, 2026-11-21).

## Contradicted (13: twelve by ASRP's own documents or records, one by the public record)

| Claim (short) | Where, when | Contradicted by | Fact |
|---|---|---|---|
| "Clinical validation" of Inspira-X, "high effectiveness" | asrp.science article, 2026 | its own methods: pilot, before/after, outside clinic, no device output | [f:public-claims.inspira-x-clinical-validation-2026] |
| Respiratory rate fell "by more than 25%" | same article | its own Table 1: -24.70 % | [f:public-claims.inspira-x-rr-25-percent-2026] |
| "N=250 participants, sensitivity 94.2%" | public Inspira-X patent repository README, 2026-01 | the only study has 77 people and no sensitivity | [f:public-claims.inspira-x-n250-sensitivity-2026] |
| Dreams "were indeed synchronized ... including cases of lucid dreams" | tproger guest article, 2023-09-05 | the paper: lucid dreams did not rise | [f:public-claims.dream-sync-confirmed-2023] |
| GFS "can surpass Aladdin" | Habr report, 2025-09-17 | the 2024 paper: ten rows, no significant coefficient | [f:public-claims.gfs-beats-aladdin-2025] |
| GFS won the Theta EuroCon hackathon | GitHub organisation badge | Devpost shows no award; ASRP's own Habr report and events page claim none | [f:public-claims.gfs-hackathon-win] |
| GFS is a working product with a public API | site, map | no caller could get a forecast on 2026-08-11 | [f:public-claims.gfs-working-product] |
| GFS analyses biosensor data | site, definition | code takes dream text, date and language only | [f:public-claims.gfs-biosensors] |
| "Peer-reviewed scientific journal" | asrp.tech projects page | self-published, no review records | [f:public-claims.journal-peer-reviewed] |
| "Our patented technologies", "Total Patents: 7" | asrp.tech patents page | applications only, no grant documented | [f:public-claims.patented-technologies] |
| "Medical Scientific Articles on Brain Research" | asrp.media title, live 2026-11-21 | the outlet carries interviews and explainers | [f:public-claims.media-medical-title] |
| "13 languages, 100+ articles, 23+ authors" | school landing | the media site shows 31 articles, 12 writers, English only | [f:public-claims.media-13-languages-100-articles] |
| Element 115 synthesised "in 2010" | ASRP.media Dubna article, 2025-12-09 | public record: 2003-2004 | [f:public-claims.dubna-115-in-2010] |

## Medical claims (16, all for the owner)
None is supported. The strongest are cure claims for children in a 2024 ASRP.media interview
[f:public-claims.stress-method-cures-2024], a cancer warning about melatonin pills [f:public-claims.melatonin-pills-cancer-2023],
rejuvenation through lucid dreams [f:public-claims.lucid-rejuvenation-2021], and the Inspira-X validation wording
[f:public-claims.inspira-x-clinical-validation-2026]. The list with one line each is in `owner/proposals/media-2026-11-21.md`.

## Supported (4)
ASRP.media did interview outside dream researchers in 2023 [f:public-claims.first-media-interviews-2023]; the outlet has a
media licence [f:public-claims.media-licence]; the induction paper has a DOI [f:public-claims.induction-paper-doi]; GFS was
presented, not awarded, at the Berlin hackathon [f:public-claims.gfs-presented-hackathon-2025].

## Patterns
- **The outside voice is more careful than ASRP's.** Interviewees in ASRP.media say the theory is unfinished or the data are
  not evidence; ASRP's headlines and later retellings drop the caution [f:asrp-media.outside-voices-register]
  [f:public-claims.hyperbolic-no-dark-matter-2025].
- **Claims grow as they are retold.** The seven-person dream study becomes "we learned to synchronize dreams"
  [f:public-claims.seven-person-sync-2024]; a ten-row regression becomes "surpass Aladdin" [f:public-claims.gfs-beats-aladdin-2025].
- **The careful wording already exists.** The asrp.science site no longer calls itself peer-reviewed and the combined field
  report calls itself "not proof" [f:public-claims.chrono-reproducible-signal-2026]; the asrp.tech events page says "showcasing", not "won".

## Built on
- The press archive, read in full on 2026-11-20 [f:press-mentions-archive-2021-2024.typology]; [[press-mentions-archive-2021-2024]].
- ASRP.media archive and live site [f:asrp-media.site-live-2026-11-21]; [[asrp-media]].
- Study papers whose own data are the yardstick: [[pub-dream-synchronisation]], [[pub-forecasting-banchenko-technology]],
  [[pub-lucid-dreaming-induction]], [[pub-inspira-x-validation]], [[pub-chrono-regulatory]].

## Leads to
- Speech rules and page corrections on asrp.tech, asrp.media and the Inspira-X repository (owner decision).
- Campaign pages: any sentence a campaign borrows from this register must carry the `say_en` wording, not the original.
- [[school-media-journal]] (the website claims audit on that page is the site-level part of this register).
