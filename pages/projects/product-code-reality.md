---
id: product-code-reality
kind: project
title: "Product code reality: what ASRP's product repositories build (read 2026-12-09)"
status: draft
updated: 2026-12-09
---

# Product code reality (read 2026-12-09)

## What it is
A reading of the default branches of ASRP's product repositories, one report per product family, each checked by a
second agent (verifier ≠ writer). Nothing was run; statuses come from reading code. Three families passed
verification and are summarised here: GFS/GMS/exchange, journal and media, and the school with its bot. The fourth
report (ASRP.art, the Tech repositories, the top umbrella and the AION command centre) has no verifier pass yet, so
nothing from it is in memory (see "Not covered"). All facts below are internal (`external: no`).

Three words are used strictly: **built** = code present and wired end to end; **partial / off** = code present but
switched off, unconnected or incomplete; **absent** = searched for and not found.

## GFS, GMS and ASRP.exchange
**Built.** GFS is an engine, a business API, a website, infrastructure and an MCP wrapper [f:gfs.code-repo-map].
The engine extracts events from dream text with a language model that rates its own confidence
[f:gfs.code-event-extraction], labels them by sphere and maps them to standard codes [f:gfs.code-sphere-taxonomy], and
checks them against news in fixed windows after the dream date with hand-set thresholds
[f:gfs.code-news-verification]. Those windows hard-code the twelve-case interval idea of the 2024 paper; nothing tests
it [f:gfs.code-interval-prior]. The engine is large and well tested and mounts analyze and prediction routes
[f:gfs.code-engine-size]; a similar-dreams search exists, without the dream collection in the repository
[f:gfs.code-similar-dreams]. The business API has sign-in, API keys and organisation roles [f:gfs.code-api-auth];
the deployment is one Compose host where the engine relies on network isolation [f:gfs.code-deploy].

**Partial or off.** Fact-checking and causal passes are off by default [f:gfs.code-optional-passes]. Prediction
records are saved only by a separate call and carry no outcome [f:gfs.code-prediction-store]. Plans and
subscriptions are stored without payment or metering [f:gfs.code-plans-no-billing]. A prediction-market betting
module runs without real bets by default and is not a test of dream forecasts [f:gfs.code-polymarket-module]. The MCP
wrapper is complete but configured for a retired address [f:gfs.code-mcp]. The new website is Russian-only
[f:gfs.code-website]; its customer cabinet is an unshipped prototype [f:gfs.code-dashboard-prototype]. Only the
engine and the business API have tests [f:gfs.code-maturity].

**Absent.** The business API has no route that runs a forecast; forecast requests are only specified
[f:gfs.code-no-forecast-route]. No outcome-based validation of dream-to-event predictions exists; only the news-search
step is benchmarked [f:gfs.code-no-outcome-validation]. Input is dream text only, never biosensor data
[f:gfs.code-text-input-only]. GMS has specifications and no code [f:gms.code-no-code-2026-12-09], so the whitepaper's
"partially implemented" is refuted for GMS [f:gms.code-whitepaper-implemented-claim]. ASRP.exchange has no code
[f:asrp-exchange.code-docs-only]. No code links forecast accuracy to Kapusta [f:kapusta-money.code-no-accuracy-link].

**Stated outside, contradicted by code.** The GFS developer page advertises a public analysis API and SDKs that do
not exist [f:gfs.code-site-developer-api-unbacked]; the exchange page says GFS predictions trigger automated trades
[f:asrp-exchange.code-gfs-site-trading-text]; the home page shows the 2024 regression figures as headlines, with the
caveat only on the investors page [f:gfs.code-site-r2-headline]. These are owner items
(`owner/proposals/code-reality-2026-12-09.md`).

## ASRP.science journal and ASRP.media
**Built.** Both run one NestJS API with a public site, an author centre, a staff panel and an author MCP server; the
old GraphQL APIs are retired [f:asrp-science.code-platform-map] [f:asrp-media.code-platform-map]. The journal is a
copy of the media platform, not a shared package [f:asrp-science.code-same-platform-as-media]. Authors draft and
submit [f:asrp-science.code-author-submission] [f:asrp-media.code-author-submission]; review is an internal staff
workflow, a reviewer then an independent chief editor [f:asrp-science.code-internal-review]
[f:asrp-media.code-editorial-review], and every review step is recorded [f:asrp-science.code-review-records-in-schema].
Publication of scientific texts needs all authors verified in Tech [f:asrp-science.code-accreditation-gate]. Readers
can read, comment and bookmark [f:asrp-science.code-public-reading]; LaTeX compile works [f:asrp-science.code-latex-compile];
co-authors can be invited [f:asrp-science.code-coauthors]. AI assistants can draft, never publish
[f:asrp-science.code-author-mcp] [f:asrp-media.code-author-mcp]. Both share one upload service
[f:asrp-media.code-shared-media-service]. The media site interface has 14 locales [f:asrp-media.code-site-locales].

**Partial or off.** DOIs are registered by a manual step outside the platform; the deposit service is not deployed
[f:asrp-science.code-doi-not-automated], and its code types articles as datasets [f:asrp-science.code-doi-typed-dataset].
Paid access exists in the journal [f:asrp-science.code-paid-access] and is off in the media
[f:asrp-media.code-paid-access-off]. Staff permissions are declared log-only in the deployment file
[f:asrp-science.code-staff-grants]. An LLM metadata service and an authoring studio are unconnected
[f:asrp-science.code-unconnected-services]; the media mobile app targets a retired API
[f:asrp-media.code-mobile-dead-backend]. The journal API's CI does not run on every push [f:asrp-science.code-maturity].

**Absent.** No external peer review in the software [f:asrp-science.code-no-external-peer-review]; no issues,
volumes or ISSN of the journal's own [f:asrp-science.code-issues-mock-foreign-issn]; no e-mail
[f:asrp-science.code-no-email]; no DOI code in the media [f:asrp-media.code-no-doi]. The "journal Telegram bot"
repository is an unrelated tool [f:asrp-science.code-telegram-bot-not-journal].

**Stated outside, contradicted by code.** The article template carries peer-review wording the platform does not
back [f:asrp-science.code-site-peer-review-text]; the issues and subscription pages are placeholders with another
journal's ISSN [f:asrp-science.code-issues-mock-foreign-issn]. The team page lists a one-person editorial board
[f:asrp-science.code-team-page-editorial-board].

## Arcanum12th school and bot
**Built.** One NestJS API and a Nuxt site; the old landing and GraphQL API are retired
[f:arcanum12th-education.code-repo-map]. Course delivery works end to end [f:arcanum12th-education.code-course-delivery];
authors edit in a cabinet and staff publish [f:arcanum12th-education.code-author-and-staff]. Courses can be uploaded
from their repositories as drafts with an author tool [f:arcanum12th-education.code-upload-path]. Site counters come
from the database [f:arcanum12th-education.code-platform-stats]; the Telegram mini app calls the real platform
[f:arcanum12th-education.code-miniapp]. The bot records dreams and gives an AI interpretation
[f:arcanum12th-bot.code-interpretation-no-matching]. The code is well tested [f:arcanum12th-education.code-maturity].

**Partial or off.** Homework is graded by hand [f:arcanum12th-education.code-homework-grading]; chat has no live
updates on the site [f:arcanum12th-education.code-chat]; "certificates" are a list without documents
[f:arcanum12th-education.code-certificates]; AI features rely on outside models
[f:arcanum12th-education.code-ai-features]; video, research tariff and league are mostly off
[f:arcanum12th-education.code-switched-off-modules]; the mobile app is pre-alpha [f:arcanum12th-education.code-mobile];
the current bot's deployment is not confirmed [f:arcanum12th-bot.code-grammy-head-2026-12-01].

**Absent.** No dream matching between users and no trained matching model [f:arcanum12th-bot.code-no-trained-model];
no biosensor data [f:arcanum12th-education.code-no-biosensor-data]. Only dream text goes to GFS, one dream at a time
[f:arcanum12th-bot.code-gfs-text-only] [f:asrp-tech.code-forwards-dreams-to-gfs].

## asrp.tech, seen from the products
The school, journal and media sign users in, check accreditation and take payments through Tech
[f:asrp-tech.code-account-and-commerce-hub]. Tech's own repositories await a verified reading.

## Not covered
- ASRP.art (marketplace, sensing pipeline), the Tech repositories themselves, the top umbrella and the AION command
  centre: the report exists but its verifier failed, so no fact, page correction or neuron was written from it.
- Production data (users, live courses, which switches are on) is not in code.

## Built on
- [[gfs]], [[gms]], [[asrp-exchange]], [[kapusta-money]], [[asrp-science]], [[asrp-media]], [[arcanum12th-education]],
  [[arcanum12th-bot]], [[asrp-tech]] (the products read); [[gfs-code-repositories]].

## Leads to
- Corrections on the product pages: [asrp.tech](asrp-tech.md), [school](arcanum12th-education.md),
  [bot](arcanum12th-bot.md), [journal](asrp-science-journal.md).
- Owner decisions: `owner/proposals/code-reality-2026-12-09.md` (secrets, personal-data paths, money, public-site text).

## Honest status
- **Proven:** code locations confirmed by a second agent; see each fact's `note` for the report entry and verifier run.
- **Stated:** maturity counts and absence searches marked `stated` [f:gfs.code-maturity] [f:arcanum12th-education.code-no-biosensor-data].
- **Open:** anything about live hosts, production data or users.

## How to say it outside
Nothing here is cleared for outside use (`external: no`). Inside: "the code builds X; Y is switched off; Z is not
built", with the fact reference.
