---
visibility: internal
id: sealed-log
kind: idea
title: "Sealed Log"
status: draft
updated: 2026-11-21
---

# Sealed Log

## What it is
A way to test whether dream-based forecasts beat chance: fix every statement before its outcome exists, publish a fingerprint of it the same day, give it a yes/no question, an end date and a settling source in advance, score it with a rule announced in advance against outside yardsticks, and publish every result, misses included [f:sealed-log.definition]. It was proposed in the GFS campaign work as the only honest form of a GFS campaign: money for a test, not for forecasts or access [f:gfs-sealed-log-campaign.what-and-status].

## How it came to be
- GFS has no scored track record. The engine stores no prediction record after an analysis [f:gfs.analyze-returns-no-id]; per-statement verdicts are not a track record [f:gfs.verdict-not-a-track-record]; the site log of dated forecasts has ASRP's own labels and no scoring rule [f:gfs.prediction-log-site-2026-11-11], and the labels differ between the site and the deck [f:gfs.prediction-log-labels-disagree]. Summary: [f:gfs.no-scored-track-record].
- The 2024 forecasting paper itself names the objection a sealed test answers: coincidences are remembered while misses are forgotten [f:gfs.paper-2024-self-critique]. Its only test is a regression on ten rows with no significant coefficient [f:global-forecasting-system.s-gfs-3].
- The engine's checker is generous: the default windows cover about half of the first weeks after a dream [f:gfs.window-coverage-arithmetic-verified-2026-11-20]. Without a base rate a "verified" label means little.

## What a Sealed Log campaign can honestly promise
- A test run in public, with the rules written first, and a report that gives a no-skill result the same weight as any other [f:gfs-sealed-log-campaign.seven-rules].
- A seat for a backer: answer the same questions and get a private scorecard (call it a scorecard unless it shows calibration by probability bin) [f:sealed-log.calibration-card-wording].
- Not: forecasts, access to the program, an accuracy figure, or any claim that dreams predict events. The campaign draft already says no accuracy figure exists [f:gfs-sealed-log-campaign.no-accuracy-shown].

## What it needs before it can promise even that
| Need | Why | Fact |
|---|---|---|
| Independent time-stamp for each day's fingerprints (an RFC 3161 service or a public registry) | A hash shows the text is unchanged, not when it was fixed; the draft sentence "nobody, including us, can edit" is not true without it | [f:sealed-log.independent-timestamp-needed] [f:gfs-sealed-log-campaign.fingerprint-sentence-overstated] |
| A random secret value added to each sealed line before hashing | A yes/no answer can be recovered by hashing both words | [f:gfs-sealed-log-campaign.short-answers-need-salt] |
| Question list and scoring rule filed in advance | Postdictions are not tests; proper scoring rules reward honesty | [f:sealed-log.rules-before-results] |
| Yardsticks: base rate and a news-only model | A constant 0.5 scores 0.25 Brier; a news-reading model already scored about .18 | [f:sealed-log.yardsticks-numbers] |
| A false-date control arm, and no credit for news from before the dream | Separates chance matches from skill | [f:gfs-sealed-log-campaign.wrong-date-control] |
| Published misses and data | The nearest precedent, the Transparent Psi Project, published everything and found chance | [f:sealed-log.nearest-precedent-transparent-psi] |
| Consented dream texts, an independent statistician, an ethics host, a working internal run | None exists today; the campaign card makes them launch conditions | [f:gfs-sealed-log-campaign.proposed-dates] [f:gfs-sealed-log-campaign.sequence-after-dream-line] |

The wording "Good Judgment Project" needs one fix: it was the winning team, not the tournament [f:sealed-log.gjp-wording]. Dream-ESP studies guess hidden pictures and cannot be cited as support for forecasting news [f:sealed-log.dream-esp-context].

## Built on
- [[gfs]] (the engine under test), [[pub-forecasting-banchenko-technology]] (the claim to test and its own survivorship sentence), [[global-forecasting-system]] (the study's literature base).

## Leads to
- [[gfs-sealed-log-campaign]] (draft campaign that applies the idea).
- [[gms]] registry work: an append-only, hash-chained record of objects and consents is the same kind of artefact as a sealed log (hypothesis) [f:gms.redefined-rights-registrar].

## Honest status
- Proven: nothing has been sealed; the film shows an example hash because no real entry exists [f:sealed-log.nothing-sealed-yet].
- Stated: the launch conditions and dates are proposals, not decisions [f:gfs-sealed-log-campaign.proposed-dates].

## How to say it outside
"We have not tested whether our dream-based forecasts beat chance. The Sealed Log is the test we plan: rules filed first, every statement time-stamped by an outside service, all results published."
