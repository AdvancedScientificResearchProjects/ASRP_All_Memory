---
title: "Session report (Fable) — research round + first canonization + hub-distribution"
title_ru: "Отчёт о сессии (Fable) — research-раунд + первая канонизация + распихывание по хабам"
type: moc
lang: en
status: verified
related: ["[[2026-07-14-handoff]]", "[[2026-07-14-research-backlog]]", "[[2026-07-14-session-reflection-orchestrator]]"]
updated: 2026-07-14
---

# Executive Report — asrp.memory session of 2026-07-14

_Author: **Fable** (independent reporting agent). Grounded in git history, 10 investigation snapshots,
canon diffs, and hub contents as they stand in `main`. Verbatim original (English)._

**For:** owner of the ASRP knowledge base · **Grounded in:** git history, 10 investigation snapshots,
canon diffs, and hub contents as they stand in `main`.

---

## 1. What was accomplished

The session moved the memory from "frozen skeleton that produces research but never absorbs it" to a
system with a **working circulation loop**. Three phases, all landed in git:

**Phase 1 — Research round (map → adversarial-verify).** A mixed fleet (GLM-5.2 + 2×GLM-4.7 for offline
harvest, Sonnet for web verification, Haiku for mechanical scans, Opus as verifier/canonizer) ran waves
T1–T8 over previously untapped pools: real B2B contracts, the public website (4 domains),
courses/partnerships hubs, DOI registries, and — via the fixed `kazpatent` org tool with your EDS login —
the authenticated Kazpatent cabinet. Output: **10 investigation snapshots dated 2026-07-14** in
`investigations/` plus the cabinet snapshot in patents-hub. Critically, every fact was verified by a
*different* agent than the one that harvested it, and the discipline caught real defects at every level
(details in §4).

**Phase 2 — First real canonization.** ADR-0002 had already diagnosed the system's core disease: "zero
ingest events — a rational response to the cost of writing." This session bridged that gap for the first
time: **two INGEST entries in `log.md`**, touching 4 canon files (`materials/identifiers.md`,
`maps/clusters/commerce.md`, `maps/clusters/rnd.md`, `memory-policy.md`) with zero new lint errors. The M3
`sensitivity: internal` policy category was ratified, which is what unlocked writing real contract data
into canon at all.

**Phase 3 — Structuring + hub distribution.** `investigations/README.md` was created as an index of all 18
snapshots with an **Ingest status column** (✅/🟡/⏳/📋/🗄️) — the circulation gap is now *visible* instead
of latent. The ecosystem-relations harvest was distributed into 6 study hubs in research-hub; the Kazpatent
cabinet snapshot + 19 non-PII technical documents across 5 applications went into patents-hub.

**By the numbers (all verified):** 19 commits since 2026-07-14 00:00 · 10 new investigation snapshots
(20 files in `investigations/` total) · 4 canon files updated · 2 submodule bumps (patents-hub `@23c2cb6`,
research-hub `@3f5a202`) · 19 documents in `patents-hub/patents/kazpatent/documents/` · 147 entity pages,
6 clusters, 5 materials registries in canon · 1 upstream tool repaired (kazpatent CLI, PR
`fix/clean-install-and-sync`).

---

## 2. How you can use this

**Questions the memory can now answer that it couldn't a week ago:**

- *"Where exactly are our patents in the pipeline?"* — `identifiers.md` + the cabinet snapshot give
  ground-truth: FBHFS 2025/1095.1, GFS 2025/1096.1, Biophotonic 2025/1097.1 all in **substantive
  examination**; two applications carry *new* numbers the canon didn't know (2026/000010, 2026/0347.1);
  and the "not found in public registry" scare is resolved as publication lag (Nov-2025 filings, ~18-month
  publication delay), not non-existence.
- *"What does ASRP actually sell, and for how much?"* — `commerce.md` now holds the HFAS product definition
  and 4 real B2B deal drafts (PAPA'S GROUP, Organic Protect, ECO WALNUTS, one UA hair pilot) with tariffs,
  the Δ≥5% performance-fee model, and the honest pipeline range (€120k floor → €7M ceiling, **all DRAFT,
  none closed** — the memory refuses to call this revenue).
- *"Which of our identifiers are alive?"* — all 4 US copyrights LIVE-verified via a newly discovered
  `api.publicrecords.copyright.gov` PDF endpoint; dead DOI `trbq5` flagged with its live replacement; UK
  entity definitively DISSOLVED; two external DOIs Crossref-confirmed in rnd.md.

**Reusable machinery you now own:**

- **The kazpatent tool** (`~/Projects/asrp/kazpatent`, fixed end-to-end): you run `sync` with your
  EDS/NCALayer once; agents then read `applications.json` non-PII on the saved session. This is a
  *repeatable* patent-monitoring channel, not a one-off.
- **The model-routing playbook** (backlog §2, §8): which engine for which work, ≤3 GLM parallel, GLM
  returns inline, verifier ≠ harvester. Ready-to-run prompts for T1/T2/T3/T7/T9/T13/T23 sit in §4 — the
  next research wave is a copy-paste away.
- **The ingest tracker**: `investigations/README.md` is now the single place to see what's
  verified-but-not-yet-canon. The 🟢 quick-win queue (team ORCIDs, 2 new patent entities, HFAS glossary
  entry, counterparty IDNOs) is ready to drain in one short session.

---

## 3. Hub by hub — what grew

**patents-hub** (`sources/legal/patents-hub` → `23c2cb6`). Before: ~4 files (atlant stub + kazpatent stub).
Now: `cabinet-status-2026-07-14.md` (5 applications, 17 stage records, reconciliation section against canon)
+ `data/` + `documents/` with **19 files across 5 application folders** (2025_1095.1, 2025_1096.1,
2025_1097.1, 2026_000010, 2026_0347.1) — figures and technical docs, explicitly PII-scrubbed (numbers/
titles/stages only; no IIN, no contacts). Source: authenticated cabinet, the highest tier in your Trust Order.

**research-hub** (→ `3f5a202`). The ecosystem-relations harvest (waves 6–9 from 07-11/07-13) was
distributed as `analysis/ecosystem-relations.md` into **6 study hubs**: asrp-drift, banchenko-dream-research,
global-forecasting-system, gms, hyperbolic-platform, inspira-x. Knowledge that lived only in investigation
snapshots now lives where the studies live.

**materials/identifiers.md** (canon fact layer). Before: copyrights marked "НЕ ПРОВЕРЕНО (2026-07-09)", no
cabinet data, dead DOI unflagged, UK status ambiguous. Now: 4 copyrights live-verified (including the
finding that GFS's official title is "Fore**sight**", not "Forecasting", and that VAu001586295's claimant
address is **Chișinău, Moldova**); Kazpatent table annotated per-row with cabinet status; caveats (g) Moldova
and (h) canon↔cabinet number divergence added; caveat (a) UK closed as DISSOLVED.

**maps/clusters/commerce.md + rnd.md + memory-policy.md** (canon narrative/policy layers). commerce.md:
HFAS section with the 4-deal table under `sensitivity: internal`, plus the Cortical Labs downgrade to
`external-unverified` (present in 5 ASRP-authored surfaces, zero third-party corroboration). rnd.md: 2 DOIs
Crossref-verified 2026-07-14 (`10.1142/...` 3DT, `10.3390/bios13060595` hyperbolic-dispersion-cancer).
memory-policy.md: the ratified third sensitivity category that makes contract-grade facts storable at all.

---

## 4. Fable's independent read

**What's genuinely strong.** The adversarial-verify discipline is not theater — it caught concrete defects
at every layer this session: a dead DOI (`trbq5`, 404 on both doi.org and DataCite), a false PII alarm, the
Cortical Labs over-claim (self-asserted on 5 surfaces including the public site, zero counterparty
evidence), a **patent-number divergence** between the public website and the authenticated cabinet
(0592.1→2026/000010, 413554→2026/0347.1), a Haiku agent mislabeling an already-canonical trademark as
"new," and a false coverage alarm (media "166 vs 29" was metadata, not missing docs). Equally strong: the
honesty encoding. The commerce section refuses to launder draft pipeline into revenue; identifiers.md stores
the official typo "couse" verbatim rather than silently fixing it. That is exactly the right instinct for a
memory meant to outlive its authors. The three-truths separation (fact / narrative / ASRP-claim) in backlog
§7 is the best conceptual work in the repo.

**The biggest remaining risks.**
1. **Ingest is still artisanal (M1).** This session proved circulation is *possible*, not that it's
   *cheap*. Two ingest events required an Opus-class session; the README tracker makes debt visible but
   doesn't reduce write cost. Until the canon-ready-patch workflow exists, every research wave re-creates
   the backlog it's meant to drain.
2. **The website↔cabinet divergence is a live external liability, not just a data note.** Your public site
   cites patent numbers the patent office no longer uses, and two canonical applications (Inspira-X 0914.1,
   Body Food) are simply absent from the cabinet — presumably a second EDS account, but presumption isn't
   verification. The claims-ledger (M4) that would track this doesn't exist yet.
3. **Freshness is manual (M2).** The copyrights sat "unverified" for five days before this session;
   `trbq5` died silently. The verifier-feasibility matrix (backlog §10.2) is mapped — including the newly
   discovered copyright.gov API — but nothing runs on cron. Verified facts start rotting the day after this
   report.
4. Governance concentration (caveat b) remains: 3 of 4 copyrights and all 7 patent-doc repos sit under a
   personal account.

**Highest-leverage next moves (in order):**
1. **Answer the 3 blocking decisions** — second patent EDS account (Inspira-X/Body Food), the ~7-name
   PII-author ruling, and Moldova (real 4th jurisdiction vs claimant address — now corroborated by *two*
   independent sources). Each costs you minutes and unblocks a queued canon tail.
2. **Drain the 🟢 queue + create `materials/claims-ledger.md`** — everything is verified with known
   destinations; the ledger immediately gets three real tenants (patent divergence, seeded metrics, Cortical).
   One short session.
3. **Build M1 cheap-ingest, then M2 freshness cron** — in that order. The backlog's own analysis is correct:
   adding more producers (research waves T13–T24) before fixing the consumer just deepens the pile.

**Confidence labeling:** cabinet statuses, copyright verifications, UK dissolution, both rnd.md DOIs — high
confidence, live-source verified with methods recorded. HFAS pipeline figures — accurately stored as
projections, not facts. Public-registry "not found = lag" — plausible and cabinet-corroborated, but the SPA
scrape wasn't independently reproduced. The Inspira-X/Body Food absence — an open question, honestly marked
as such, awaiting you.
