---
id: neiry-bci
kind: project
title: "Neiry_BCI (EEG headband driver)"
status: draft
updated: 2026-11-20
---

# Neiry_BCI

## What it is
Engineering repo (code and protocol level only): a Linux driver, codec and UI to read the Neiry Capsule EEG headband, built with a
team of AI agents [f:neiry-bci.purpose]. No participant or session data belongs in memory.

## How it came to be
Neiry is a partner listed on the website [f:neiry.partner-collaborations-page]. ASRP needed headband access on its own stack
to feed Arcanum12 and ASRP.art; partner apps run only on other systems [f:neiry-bci.purpose].

## Built on
- [[neiry]] (partner hardware).

## Leads to
- [[channel19-chocolate-study]] (planned electrophysiology) [f:channel19-chocolate-study.design-and-phase]; [[asrp-drift]] needs EEG hardware (hypothesis, no document links them).

## Honest status
- Proven: code version differs from what the agent instructions say [f:neiry-bci.version-mismatch].
- Stated: BLE pairing still blocked at the last recorded state [f:neiry-bci.blocked-pairing].
- Open: whether a stable live EEG session has since been reached; not documented after the 2026-08 snapshot [f:neiry-bci.blocked-pairing].

## How to say it outside
"ASRP is developing its own Linux driver for a partner EEG headband; work in progress." Do not imply a working neurointerface; partner binaries are not public.
