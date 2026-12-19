---
visibility: internal
id: arcanum12th-bot
kind: project
title: "Arcanum12th bot (dream journal)"
status: draft
updated: 2026-11-20
---

# Arcanum12th bot

## What it is (product card)
A Telegram dream journal: it records dreams and interprets them with an AI model [f:arcanum12th-bot.origin-2023-media].
Matching similar dreams between users is stated in the media but not built: the 2023 version only counted dream objects shared across all
dreams, and no trained model exists
[f:arcanum12th-bot.code-interpretation-no-matching] [f:arcanum12th-bot.code-no-trained-model]. Several private repos (original, grammY rewrite, web app). Dream content and user
data are PII-class and not in memory [f:arcanum12th-bot.dream-interpretation-pii].

## How it came to be
Released in 2023 by Mikhail Kapustin on the research of Denis Banchenko [f:arcanum12th-bot.origin-2023-media]. The original repository begins on 2023-07-18 and its last commit is 2023-10-23 [f:arcanum12th-bot.first-commit-2023-07-18]; an earlier note that took 2023-10-23 for the first commit was a shallow-clone artefact.
Development began in 2023 [f:arcanum12th-bot.dev-started-2023-owner]. An apparent 2021 trace (a Kapusta points balance whose migration file name carries 2021-06-23) is not older than the bot: the file was added to the API in 2024 [f:arcanum12th-bot.kapusta-balance-predates-bot-code]. Media articles
route readers from the method to the dictionary article to the bot [f:arcanum12th-bot.media-chain].

## Built on
- [[banchenko-dream-research]] (stated); [[kapustin-dream-match-search]] (match feature); [[kapusta-money]] (the 2021 points balance, hypothesis lineage).

## Leads to
- [[gfs]] and [[gms]] as claimed data source [f:banchenko-dream-research.s-drm-4] (claim only); [[arcanum12th-education]] (school).

## Honest status
- Stated: grammY version's latest commit is 2026-12-01; deployment and users not confirmed [f:arcanum12th-bot.code-grammy-head-2026-12-01].
- Proven (code): only dream text goes to GFS, one dream at a time [f:arcanum12th-bot.code-gfs-text-only].
- Stated: it is the data input of the studies [f:banchenko-dream-research.s-drm-4].
- Settled: no bot in 2021 [f:arcanum12th-bot.dream-journal-2021-hint]; no corpus or code in the research study [f:banchenko-dream-research.s-drm-6]; no checked link from bot data to GFS [f:gfs.c10-biosensors].

## How to say it outside
"A dream-journal Telegram bot released in 2023." Do not state user numbers or that its data powers forecasts.
