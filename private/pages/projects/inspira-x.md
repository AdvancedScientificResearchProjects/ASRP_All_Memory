---
visibility: internal
id: inspira-x
kind: project
title: "Inspira-X (respiratory biofeedback)"
status: draft
updated: 2026-11-20
---

# Inspira-X

## What it is
A hardware and software system for breathing training with biofeedback. A physical unit exists and is photographed: two belts and two modules [f:inspira-x.cover-photo-two-modules]; whether and how it works is not documented, and four descriptions of the hardware disagree [f:inspira-x.build-descriptions-conflict]. The work has two tracks: product/hardware and a
clinical-validation article. The study repo is a synthesis of one data pack, with no code or demo [f:inspira-x.s-inx-1].

## How it came to be
Applied for in KZ on 2025-09-20 [f:inspira-x-patent.filed-2025-09-20]; positive formal examination 2025-12-11
[f:inspira-x-patent.stage]. A pilot article appeared in ASRP's own journal [f:pub-inspira-x-validation.doi].
Positioned as the respiratory module of [[asrp-drift]] [f:inspira-x.s-inx-5].

## Built on
- [[asrp-drift]] (stated, one authoring pipeline) [f:asrp-drift.s-drf-3]; breathing practices.

## Leads to
- [[inspira-x-patent]]; [[pub-inspira-x-validation]]; pre-orders through the Florida LLC are a plan [f:inspira-x.s-inx-5].

## Honest status
- Proven: no code, 22 methodologies is a number only [f:inspira-x.s-inx-2]; DAAT Crystal and ECG are not in the article [f:inspira-x.c18-daat-link].
- Proven (limits): the article reports no output of the device itself; every outcome comes from other instruments [f:pub-inspira-x-validation.no-device-signal-in-article]; the RevA documentation pack is a generated template with placeholder certificate numbers [f:inspira-x.reva-pack-generated].
- Proven (arithmetic): the article's two outcome tables compute percent change in two different ways [f:pub-inspira-x-validation.percent-columns-two-formulas].
- Stated: the article validates the device [f:inspira-x.s-inx-3].
- Open: which build exists and works [f:inspira-x.build-descriptions-conflict]; the article text is now extracted (protocol and sample are facts) [f:pub-inspira-x-validation.training-protocol] [f:pub-inspira-x-validation.sample-composition], which closes the earlier gap [f:inspira-x.oq-inx-1]; application missing from the cabinet snapshot [f:inspira-x-patent.not-in-cabinet-snapshot].

## How to say it outside
"A prototype breathing-training system; a pilot article is published in ASRP's own journal (the pilot was uncontrolled [f:pub-inspira-x-validation.c18-design] and reports no signal from the device [f:pub-inspira-x-validation.no-device-signal-in-article]); patent application is pending; the applicant record in the file is not settled (it lists the company alongside an individual)." [f:inspira-x-patent.applicants]
