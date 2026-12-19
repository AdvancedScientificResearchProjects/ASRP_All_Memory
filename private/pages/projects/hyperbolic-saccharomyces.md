---
visibility: internal
id: hyperbolic-saccharomyces
kind: project
title: "Hyperbolic field - yeast study"
status: draft
updated: 2026-11-20
---

# Yeast (Saccharomyces cerevisiae) study

**What it is.** A study of yeast cultures exposed to channels 17, 19, 21 versus control, planned around fermentation kinetics but analysed so far as cell density in microscope fields [f:hyperbolic-saccharomyces.c20-n2]. Public repo [f:hyperbolic-saccharomyces.repo-asrp-hyperbolic-field-saccharomycescerevisiae-study].

## How it came to be
Second in the family. The README says it depends on the plasma study for the meaning of channels 19 and 21; its scorer code was modelled on the plasma provider layer, with only one model active [f:hyperbolic-field.plasma-yeast-dependency], [f:study-toolchain.provider-layer-lineage]. Registered on OSF 2026-04-04 (not publicly viewable) [f:hyperbolic-saccharomyces.osf-vxkum]; imaged 2026-04-19..22 [f:hyperbolic-saccharomyces.imaging-2026-04-19]; the density report followed 2026-06-09 and the preregistration file was committed afterwards [f:hyperbolic-saccharomyces.osf-prereg-committed-2026-06-10]. A late edit replaced "group-2 superiority" by the CH17 cell-count result [f:hyperbolic-saccharomyces.group2-correction].

## Built on
- [[hyperbolic-blood-plasma]] (grew out of it) (strong); [[channel-19-21-taxonomy]]; [[hyperbolic-emitter-generator]] (hardware); [[study-toolchain]].

## Leads to
- [[pub-chrono-regulatory]] (yeast section), [[hyperbolic-platform]] (synthesis), and the plant design that reuses channels [[hyperbolic-agricultural]].

## Honest status
- **Proven:** CH17 mean field density +83 % and CH21 -21 % versus control, cycles 2-3 only [f:hyperbolic-saccharomyces.s-sac-1]; split by medium, the CH17 excess sits in the neutral-medium dishes and CH17 is close to control in the nutrient medium (agent recomputation, confirmed by a second run, not in the study report) [f:hyperbolic-saccharomyces.medium-split-recomputed]; cycle 1 reverses the order [f:hyperbolic-saccharomyces.s-sac-2]; the emitter audit finds dish-level p=0.064 [f:hyperbolic-emitter-generator.yeast-audit-dish-level].
- **Refuted wording:** "CH17 +83 % effect on fermentation kinetics" [f:hyperbolic-saccharomyces.c20-claim].
- **Stated, not shown:** fermentation, gas, OD600 outcomes; an 11-hypothesis RCT with N=25-50 [f:hyperbolic-saccharomyces.s-sac-3], [f:hyperbolic-saccharomyces.s-sac-5].
- **Not described:** what the control dishes experienced during exposure [f:hyperbolic-saccharomyces.protocol-exposure-conditions]; the composition of the neutral and nutrient media [f:hyperbolic-saccharomyces.protocol-organism-batch].
- **Open:** preregistration contains an already-obtained result [f:hyperbolic-saccharomyces.oq-sac-1]; osf id attribution [f:hyperbolic-field.osf-jgt3h-attribution].

## How to say it outside
"A preliminary yeast study: one channel showed higher cell density in two of three cycles, and the third reversed. It is not statistically confirmed and says nothing yet about fermentation."
