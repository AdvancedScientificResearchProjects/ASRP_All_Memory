---
visibility: internal
id: patents-hub-documents
kind: project
title: "Patents hub documents - application records and texts as a knowledge corner"
status: draft
updated: 2026-12-13
---

# Patents hub documents (knowledge corner `patents-hub`)

**What it is.** Status records and texts of patent applications kept in the `asrp.patents-hub` repository. Every item is an application, not a granted patent; applicants are natural persons and are not named. It has a machine-readable layer under the knowledge standard (content hub, ADR-0008).
Memory holds only the top layer: counts, the hub claims that passed a second agent's check, and links.
Everything here is `stated` and `external: no`.

## The corpus in numbers
- Document records, findings, record status, basis, sources and runs: [f:patents-hub-documents.k-corpus].
- Evidence levels: [f:patents-hub-documents.k-evidence].
- Record-level links to research: [f:patents-hub-documents.k-bridges].
- Hub claims passed, failed and routed to the owner: [f:patents-hub-documents.k-claims].

## Known limits
- Agent-written and agent-verified; no human review yet. Failed claims are not in memory.
- All hub claims of this corner are patent matters and are with the owner (`owner/proposals/new-corners-2026-12-13.md`), not here.
- The corner lives on an unmerged branch; memory's source pin does not contain it yet.

## Built on
- [[patent-portfolio]]

## Leads to
- [[business-ip]] - the direction.
