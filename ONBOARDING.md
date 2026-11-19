---
title: "ONBOARDING — ASRP second-memory (asrp.memory)"
type: moc
lang: en
status: verified
updated: 2026-11-19
---

# ONBOARDING — ASRP second-memory (`asrp.memory`)

**You are taking over the structuring of ASRP's "second memory":** curating the company knowledge
base, filling the public study hubs, and growing ASRP's institutional memory.

> **Answering a question about ASRP?** Do not start here — open [`index.md`](index.md): its first table routes
> question type → fact home → source. This page is the onboarding for **curators/maintainers** of the memory.
> Live status of investigations and backlog: [`investigations/README.md`](investigations/README.md) (the 2026-07-15 handoff below is a dated snapshot).

**Start in one move:** open a Claude Code session in this repo and say:

> Read `investigations/2026-07-15-handoff.md` and continue.

That handoff is the **full context transfer** — architecture, method, everything that was built, the
current state, and the backlog. This page is just the front door.

---

## What this is (30-second version)

ASRP's second memory is two surfaces:

- **`asrp.memory`** (this repo) — a **private** curator's brain: a master ledger of facts, claims, and
  caveats, with a hard PII/sensitivity boundary. Never public.
- **6 study hubs** (public GitHub repos) — **public projections**, one per research study, containing
  only verified, publish-safe material.

Flow is one-directional: **research & collect in memory → verify → (PII + sensitivity + verify gate) →
publish a structured projection into a hub.** A hub is never a raw copy of a canon fact.

## Where things stand (snapshot of 2026-07-15)

> **Dated snapshot, not live status.** The live tracker of investigations, ingest status and open backlog is
> [`investigations/README.md`](investigations/README.md); decisions taken after this date are in
> [`decisions/`](decisions/) and [`log.md`](log.md). The bullets below are kept as written on 2026-07-15.

- The knowledge base went from a frozen skeleton to a living, self-maintaining system: one writable home
  per fact (ADR-0002), a cheap ingest write-path, a weekly freshness verifier, a documented research
  method (ADR-0003).
- The **6 public study hubs were audited, remediated, merged, and history-flattened** — they are clean
  and **still PRIVATE**, ready for the owner to flip public (order + checklist in the handoff §9).
- Build phase is **closed**. Active frontier: hub publication (owner-gated) + a small execution backlog
  (Ф3 kumu-migration, Inspira-X patent materials, a few PII entities).

## The rules that must not be broken

1. **PII is absolute** — never read the student DB or canonize counterparty PII; `sensitivity:internal`
   is never public.
2. **One writable home per fact** (ADR-0002) — facts live in `materials/*`; the entity/graph layer is a
   read-only derived projection. Never duplicate a fact, never copy canon into a hub.
3. **verifier ≠ harvester** — re-derive every load-bearing claim yourself before trusting it.
4. **Submodules:** `git submodule update --init --checkout --depth 1 sources/<x>` — the `--checkout`
   flag is mandatory (empty folder ≠ no content).

## First reads (in order)

1. `investigations/2026-07-15-handoff.md` ← **the full handoff (start here)**
2. `AGENTS.md` + `CLAUDE.md` — the cross-tool contract
3. `decisions/ADR-0002-canonical-writable-layer.md` (writable layer) + `decisions/ADR-0003-research-method.md` (research method)
4. `investigations/README.md` — the live snapshot/ingest tracker
5. `materials/identifiers.md` + `materials/claims-ledger.md` — the canon core

Owner-gated actions (publishing repos, account settings) are **not** yours to do autonomously — surface
them to the owner. Everything else in the backlog (handoff §11) is fair game.
