---
visibility: internal
id: hyperbolic-blood-plasma
kind: project
title: "Hyperbolic field - blood plasma study"
status: draft
updated: 2026-12-13
---

# Blood plasma study (first experiment of the family)

**What it is.** A small exploratory study of whether plasma irradiated by emitter channels 19 and 21 differs from control in clot-related photographs: 7 participants, 101 photos, collected 2026-01-24 to 2026-02-07 [f:hyperbolic-blood-plasma.c19-data], [f:hyperbolic-blood-plasma.data-collection-2026-01-24]. Public repo [f:hyperbolic-blood-plasma.repo-asrp-hyperbolic-field-bloodplasma-study].

## How it came to be
It is the earliest of the three sample studies and defines the channel taxonomy later reused by yeast. Registered on OSF as a framework preregistration dated after the first donor session, not a protocol for one experiment [f:hyperbolic-blood-plasma.osf-gwa9e-framework-late]. Analysis went from a built-in clot detector (rejected by the repo itself, >95 % false positives [f:hyperbolic-blood-plasma.s-blp-4]) to blind multi-provider LLM scoring (2026-02-26, 2026-03-12/14) [f:hyperbolic-blood-plasma.comparative-llm-2026-03-12]. Its LLM provider layer was adapted from the asrp.science-llm app and later copied to yeast [f:study-toolchain.provider-layer-lineage].

## Built on
- [[hyperbolic-field-theory]] and the emitter ([[hyperbolic-emitter-generator]]) as treatment source.
- [[channel-19-21-taxonomy]] (defined here).
- [[study-toolchain]] (strong).

## Leads to
- [[hyperbolic-saccharomyces]] (grew out of it: channel hypotheses and provider code) (strong).
- [[pub-chrono-regulatory]] (combined report) and [[fbhfs-patent]] (link asserted by repo text only [f:fbhfs-patent.plasma-crystal-link-claimed]).

## Honest status
- **Proven:** the dataset exists as described; photos match the logs [f:hyperbolic-blood-plasma.s-blp-1].
- **Proven (limits):** p=0.027 is one run of one model, 11 of 19 triplets; other models are at chance [f:hyperbolic-blood-plasma.c19-pvalue]; it does not survive multiplicity, as the article itself says [f:hyperbolic-blood-plasma.c19-multiplicity]; the emitter audit puts all verdicts at chance [f:hyperbolic-emitter-generator.plasma-audit-recount].
- **Refuted wording:** "the hyperbolic field changes coagulation (p=0.027, -37 %/-42 %)" [f:hyperbolic-blood-plasma.c19-claim].
- **Not done:** clotting-time measurement, biochemistry, randomised labels [f:hyperbolic-blood-plasma.s-blp-8]. No ethics or consent record [f:pub-chrono-regulatory.caveat-no-ethics]: signed consent is specified in the protocol issue, but no consent form, ethics document or screening record is held in the repository [f:hyperbolic-blood-plasma.consent-specified-not-held].
- **Proven (own limits):** since its 2026-11-19 rewrite the study says clotting was never measured and that it only generates hypotheses [f:hyperbolic-blood-plasma.readme-no-coagulation-measure].
- **Open:** protocol, unit and clock discrepancies [f:hyperbolic-blood-plasma.oq-blp-1], [f:hyperbolic-blood-plasma.oq-blp-3]. Donor-level data are not opened by memory. The protocol summary records two donors on antibiotics, against the study's own screening rule [f:hyperbolic-blood-plasma.antibiotics-protocol-deviation]; the public repository holds per-donor files that its own ethics page flags as restricted and due for review [f:hyperbolic-blood-plasma.donor-material-classification].

## How to say it outside
"A small exploratory plasma study (7 donors, one operator). One blinded image analysis favoured channel 19 but does not survive correction for multiple tests; other analyses are at chance. It is not evidence of an effect."
