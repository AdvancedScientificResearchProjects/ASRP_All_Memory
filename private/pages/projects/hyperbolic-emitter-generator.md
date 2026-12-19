---
visibility: internal
id: hyperbolic-emitter-generator
kind: project
title: "Hyperbolic emitter generator (hardware archive)"
status: draft
updated: 2026-11-20
---

# Hyperbolic emitter generator (hardware)

**What it is.** The hardware archive and calculation repo of the emitter: two mutually perpendicular coils and a pyramid of four "arrows", CAD geometry, coil design for an audio amplifier, six hypotheses about a "hyperbolic wave", and a programme of verification experiments (private repo) [f:hyperbolic-emitter-generator.experiment-programme].

## How it came to be
The device was drawn in 2022 sketches (variants with metal sheets and heavy coils); the as-built emitters are all-plastic, 3D-printed, driven by a class-D audio amplifier with an STM32 control module [f:hyperbolic-emitter-generator.as-built-plastic]. The mathematics comes from the Kokarev-Pavlov book; the repo computes what it implies for this device and marks every step as an extension [f:hyperbolic-emitter-generator.built-on-kokarev-pavlov]. The 2026 documentation went through several versions and independent critiques; an evidence audit (2026-11-11) rewrote its claims about the sample experiments downward [f:hyperbolic-emitter-generator.samples-tier-c]. Earlier memory said the emitter is described nowhere; this repo is where it is described.

## Built on
- [[hypercomplex-hyperbolic-math]] and [[kokarev-pavlov-book]] (strong).
- [[hyperbolic-field-theory]] (the hypothesis it makes computable).

## Leads to
- The MP3 programs are what the amplifier plays; the generator's review measured 192 audio files, of which 138 are programme files and 54 are raw input recordings [f:hyperbolic-emitter-generator.audio-192-split], and found the left and right channels practically identical [f:hyperbolic-emitter-generator.programs-practically-identical].
- [[hyperbolic-daat-crystal]]: crystals are to be grown "under the emitter"; the emitter configuration is not fixed in that protocol (stated).
- The experiments on [[hyperbolic-blood-plasma]], [[hyperbolic-saccharomyces]], [[hyperbolic-agricultural]]: audited as Tier C.

## Honest status
- **Proven (calculation):** field per ampere-turn from CAD; the plastic pyramid does not change the magnetic field and is not a lens [f:hyperbolic-emitter-generator.field-calculated-not-measured].
- **Not measured:** the device field, the coils, the amplifier output; the speed of the wave [f:hyperbolic-emitter-generator.wave-speed-unmeasured].
- **Unconfirmed:** the hyperbolic wave itself; hypotheses H1-H6 are Tier D [f:hyperbolic-emitter-generator.hyperbolic-wave-unconfirmed].
- **Audit of the samples:** plasma choices at chance over all verdicts [f:hyperbolic-emitter-generator.plasma-audit-recount]; yeast not significant per dish [f:hyperbolic-emitter-generator.yeast-audit-dish-level]; plant classes confounded with session [f:hyperbolic-emitter-generator.plants-audit-session-confound].
- **Gap:** the CH21 program file is not archived [f:hyperbolic-emitter-generator.programs-practically-identical].
- **Wording to fix:** a green "Patent" badge shows an application number [f:hyperbolic-emitter-generator.patent-badge].

## How to say it outside
"The emitter is a printed plastic device with two coils driven by audio. Its magnetic field is calculated, not yet measured on the device. Whether a separate hyperbolic field exists is unconfirmed; a programme of 33 experiments is written but not yet run [f:hyperbolic-emitter-generator.experiment-programme]." Internal-only: repo is private.
