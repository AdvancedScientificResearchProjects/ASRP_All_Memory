---
visibility: internal
id: qtdsa
kind: project
title: "QTDSA (time-deviation sensor array)"
status: draft
updated: 2026-12-13
---

# QTDSA

## What it is
A specification of a multi-channel instrument that estimates time deviation indirectly from phase and frequency instability of
many oscillators [f:qtdsa.definition]. Before the showcase restructuring the repo was one README [f:qtdsa.s-qtd-1]; it now also holds guide pages, diagrams and tools, and still no hardware, firmware or data [f:qtdsa.showcase-files-2026-11].

## How it came to be
Appears in the 2026 study wave [f:qtdsa.last-commits-2026-07-18]; the repo itself separates QTDSA from the Hyperbolic Field patents. The earlier memory wording
"biochronal sensor line of the hyperbolic platform" was refuted [f:qtdsa.c24-biochronal].

## Built on
- Metrology of oscillator arrays (external). No ASRP document names a parent idea; ties to [[three-dimensional-time]] are not documented.

## Leads to
- Nothing documented: no patent, publication or course.

## Honest status
- Proven: documents only; "a single README" is true of the pre-showcase state [f:qtdsa.c24-readme-only] [f:qtdsa.showcase-files-2026-11].
- Proven (own limits): the study guide publishes seven inconsistencies inside its own repository [f:qtdsa.seven-inconsistencies-self-listed].
- Stated: channel count, picosecond resolution, delay model [f:qtdsa.s-qtd-2]; "Quantum-Grade" is undefined [f:qtdsa.s-qtd-3].
- Open: minimum channels disagree [f:qtdsa.oq-qtd-1]; planned files not created [f:qtdsa.oq-qtd-3].
- Proven (spec text): the delay formula has three correction terms for four listed delay sources; connectors have no term [f:qtdsa.delay-model-three-terms-four-sources].

## How to say it outside
"A concept-stage specification; no hardware built, no measurements." Not part of the patent applications.
