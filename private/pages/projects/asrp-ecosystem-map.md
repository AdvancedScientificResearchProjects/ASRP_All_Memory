---
visibility: internal
id: asrp-ecosystem-map
kind: project
title: "ASRP Ecosystem map - the external self-portrait"
status: draft
updated: 2026-12-13
---

# ASRP Ecosystem map (what the company says about itself vs the facts)

**What it is.** A public-facing repository of 13 detail pages (funding, legal entities, research and IP, track record, outreach and others) plus a graph and a whitepaper. Every page carries the note "as of 2026-Q2, stated by the project" and ends with an evidence table [f:asrp-ecosystem-map.claims-vs-evidence-count]. Treat it as the company's pitch, not as a register.

## How it came to be
Written as the outward story for investors and partners (dated as of 2026-Q2 by its own note): 121 evidence rows are still marked NOT VERIFIED [f:asrp-ecosystem-map.claims-vs-evidence-count]. Its patent, entity and money statements come from the same seed as the investor overview (hypothesis, weak link to [[investor-package]]).

## Claims against facts
| Map says | Facts say |
|---|---|
| the KZ entity holds the patent portfolio | applicants are individuals; no assignment [f:asrp-ecosystem-map.holder-claim] |
| a UK entity is under reinstatement | dissolved in 2019 [f:asrp-ecosystem-map.uk-reinstatement-claim] |
| patent table: drift "KZ 413554", Axionetic with "PCT 412362", Body Food as patent no. 7 | incoming number, withdrawn PCT, US copyright [f:asrp-ecosystem-map.patent-table-stale] |
| about 165 thousand USD from patrons "confirmed" | sum re-adds, payments not evidenced [f:asrp-ecosystem-map.patron-figure] |
| research grants "in pipeline" | applications exist, all negative or unresolved [f:grants-and-programs.unmatched-grant-claims] |
| DARPA BAA access as an accreditation | access only; three abstracts rejected [f:asrp-ecosystem-map.accreditation-framing] |
| three co-founders are the beneficial owners | the project's own statement, marked NOT VERIFIED [f:legal-entities.ubo-disclaimer-stated] |

## Built on
- [[asrp-llc-florida]] facts that the map states correctly (registry number, filing date, reinstatement) [f:asrp-llc-florida.sunbiz-id].
- [[patent-portfolio]], [[us-copyrights]], [[legal-entities]], [[grants-and-programs]] as the corrective registers.

## Knowledge corner (standard 1.2, `ecosystem-map`)
Since 2026-12-09 [f:asrp-ecosystem-map.k-corpus] the repository also carries a machine-readable knowledge layer
(content hub, ADR-0008): what each page says, what it rests on, and checks of the map's own statements against
outside sources. Memory holds only the top layer, all `stated` and `external: no`:
- Document records, findings, record status, basis, sources and runs: [f:asrp-ecosystem-map.k-corpus];
  evidence levels: [f:asrp-ecosystem-map.k-evidence].
- Newer count of run records (2026-12-12): [f:asrp-ecosystem-map.k-corpus-2026-12-12]. The roadmap's 'published' tick
  for the plasma study has no listed article or preprint behind it [f:asrp-ecosystem-map.roadmap-plasma-tick-and-agri-status].
- Checks of the map's statements, by result (consistent, contradicted, unconfirmed, not comparable, not checked):
  [f:asrp-ecosystem-map.k-checks]. Money and legal-entity statements are left out by the corner's own rule. After 9
  partly source checks were recorded (2026-12-13): counts [f:asrp-ecosystem-map.k-corpus-2026-12-13], evidence levels
  [f:asrp-ecosystem-map.k-evidence-2026-12-13], checks by result [f:asrp-ecosystem-map.k-checks-2026-12-13].
- Record-level links from the pages to research corners, by relation and target: [f:asrp-ecosystem-map.k-bridges].
  The document records are still awaiting their verifier pass, so memory takes no strong links from them yet.
- The corner has no hub claim registry and no hub map; it lives on an unmerged branch and the
  `sources/ecosystem-map` pin does not contain it yet.

## Leads to
- Any public text derived from the map inherits its errors; run such text through the speech rules before use.
- UOS is not in the map at all [f:universal-operating-system.absent-from-self-portrait].

## Honest status
- **Proven:** the listed mismatches (documents on both sides).
- **Stated:** the map's team, outreach and track-record claims; most are NOT VERIFIED by its own tables.
- **Open:** which map pages the owner will correct; repository edits are an owner decision.

## How to say it outside
Do not quote the map as a source of numbers. Quote [[patent-portfolio]] for patents, [[legal-entities]] for entities and [[grants-and-programs]] for funding.
