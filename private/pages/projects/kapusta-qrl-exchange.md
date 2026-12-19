---
visibility: internal
id: kapusta-money
kind: project
title: "Kapusta / QRL / ASRP.exchange (product card)"
status: draft
updated: 2026-11-20
---

# Kapusta.money, QRL and the exchange

## What it is
A proposed settlement and reputation layer: a compliance-first central ledger plus a post-quantum-anchored layer on the QRL
ecosystem, with a bridge. In shipped services "Kapusta" is only a points column (+N per published dream) [f:kapusta-money.c11-balance].

## Code versus claim
- Exists as code: a local simulation prototype of ledger and bridge, an explorer/API, four contracts [f:kapusta-money.readme-vs-status], offline tests [f:kapusta-money.spec-repo-status].
- Does not exist: network, token sale, external audit [f:kapusta-money.no-sale-no-mainnet]; no code implements the GMS/Mental-Object/QRL token design [f:kapusta-money.c14-narrow].
- Claimed, unbacked: "Kapusta works over QRL" [f:kapusta-money.c25-on-qrl]; "forecast accuracy maps to credit" [f:kapusta-money.c11-rating].
- Repo contradicts itself: README says no implemented components, STATUS says prototype [f:kapusta-money.readme-vs-status].

## How it came to be
Named inside ASRP; motivated by ASRP.art requirements and the GFS rating idea [f:kapusta-money.rating-mechanism-from-gfs-patent]; QRL named as the settlement substrate
[f:quantum-resistant-ledger.definition]. The exchange (ASRP.exchange) is only repos and a plan [f:asrp-exchange.repo-asrp-exchange-core].

## Built on
- [[gfs-patent]] (rating idea, stated); [[quantum-resistant-ledger]]; [[mental-object]] (hypothesis).

## Leads to
- [[asrp-art]] (blocked on it); [[gms]] (planned substrate); [[asrp-exchange]].

## Honest status
- Proven: spec plus simulation only [f:kapusta-money.spec-repo-status]. Stated: rating role [f:kapusta-money.definition]. Open: README versus STATUS [f:kapusta-money.readme-vs-status].

## How to say it outside
"Kapusta is a specified design with a local prototype; no token is on sale and no network is live." Never "cryptocurrency in operation" or investment language.
