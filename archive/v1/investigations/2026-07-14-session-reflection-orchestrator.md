---
title: "Session reflection (orchestrator) — method, model-routing, and what I'd change"
title_ru: "Рефлексия о сессии (оркестратор) — метод, роутинг моделей, что бы изменил"
type: moc
lang: en
status: verified
related: ["[[2026-07-14-session-report-fable]]", "[[2026-07-14-handoff]]", "[[2026-07-14-research-backlog]]", "[[ADR-0002-canonical-writable-layer]]"]
updated: 2026-07-14
---

# Session reflection — orchestrator's view

_Author: the orchestrating agent (Opus) that ran the fleet and did the canon writes. This is a
process/method reflection, deliberately distinct from Fable's executive report (`2026-07-14-session-report-fable`),
which covers outcomes. Here I record what it was actually like to run this, and what should change._

## 1. The one thing I learned by doing, not by reading
ADR-0002 said ingest was the bottleneck. I believed it abstractly at the start of the session; I *know* it
now. Harvesting scaled almost for free — I fanned out ~10 agents across pools and got verified findings back
in minutes. But turning even a handful of those findings into canon took a careful, serialized,
human-in-the-loop pass at the end (identifiers.md alone was 6 edits + lint + a log entry + a rebase). The
asymmetry is stark: **production is O(agents), ingestion is O(my attention).** Every research wave I ran
widened the gap until Phase 2 drained part of it. The felt lesson: do not run another big harvest wave before
M1 (cheap-ingest) exists, or I will just be manufacturing backlog with a nicer index on it.

## 2. What the model-routing actually taught me
The routing in backlog §2 mostly held, with concrete corrections earned in flight:
- **GLM (z.ai) sandbox blocks file writes.** First two GLM agents tried to write their report to disk and
  failed; they recovered by returning the report inline. Lesson baked into every subsequent GLM prompt:
  "return the full report as your final stdout message." Non-obvious, would have silently lost work otherwise.
- **GLM has a 5-hour usage cap.** It 429'd mid-session after ~3 tasks. The Sonnet-fallback kept research
  moving. Routing must assume GLM is *intermittent*, not a steady lane.
- **Cheaper engines skip the canon cross-check.** Haiku (T8) flagged an already-canonical trademark as
  "new." Not a failure of the model — a failure of my prompt: mechanical harvesters need an explicit
  "check against canon before calling anything new" step, or an `IN_CANON?` column in the interface. Fixed
  in the design (§10.4), not yet in the tooling.
- **GLM-4.7 over-counted** (65 docs vs 45 real). Fine for a scout, but it means GLM-4.7 output needs a
  numeric spot-check before any count reaches canon.

The division that worked best: **GLM for offline bulk, Sonnet for anything needing the live web, me for the
verification of load-bearing claims and all canon writes.** I never let a harvester verify its own finding.

## 3. Adversarial-verify earned its cost
I went in mildly skeptical that re-verifying everything by hand was worth the tokens. It was. The catches
were not hypothetical: a genuinely dead DOI in our own registry (`trbq5`, which I reproduced 404 twice
myself), the Cortical Labs revenue claim that dissolved under a second look, the OSF preprint-vs-registration
distinction that overturned my *own* earlier "prefix drift" writeup, and the website↔cabinet patent-number
divergence that only appeared because two agents hit two different sources. The rule that paid off most:
**I personally re-derived anything that would change canon** — curl'd the copyright PDFs, hit Crossref,
fetched Companies House. That is the difference between "an agent told me" and "I checked."

## 4. PII discipline in practice
The contract and cabinet harvests were the real test — these pools carry counterparty IIN, signatures, bank
details, payment receipts. What worked: telling harvesters to extract structure/tariffs but emit
"PII encountered, not extracted"; then, before publishing anything to patents-hub, running my own PII scan
(12-digit / email / phone) and *reading the context of every hit*. Every flagged "IIN" turned out to be a
ScienceDirect article ID or a PDF timestamp — but I only knew that because I checked each one instead of
trusting either the flag or the all-clear. Net: 13 PII-bearing files excluded from the hub by name pattern,
19 technical docs published clean. The M3 policy we ratified is what let me store the *fact* of the deals
without the *people* in them.

## 5. Where I deliberately stopped
I want the record to show restraint as much as action:
- I did **not** overwrite canon patent numbers with the cabinet's — I annotated the divergence, because
  "which is correct" is genuinely unresolved (renumber vs separate filing vs second account).
- I did **not** canonize the Banchenko biography (single-source, REPORTED) or Moldova-as-jurisdiction
  (an address, not a verified entity) — both are flagged `pending`, not asserted.
- I did **not** push the qtdsa README deletion when told "commit everything" — a study losing its README
  reads as accidental, so I restored it and flagged it. Reversible-safe over literal-compliant.
- I did **not** write the M3 policy unilaterally — governance is the owner's call; I drafted and waited for
  ratification.
These are the boundary between "verified fact → I canonize" and "judgment/sensitive/governance → owner decides."

## 6. What I'd change next time
1. **Build M1 before the next wave.** I felt the ingest cost directly; the fix is a "canon-ready patch"
   format the owner approves in a batch, not prose I hand-write per finding.
2. **Bake the interface contract into GLM prompts from the start** — ID BLOCK with `IN_CANON?`, inline-return,
   file:line-or-drop. I converged on these mid-session; they should be the template.
3. **Reproduce SPA scrapes I rely on.** The Kazpatent public-registry "not found = lag" conclusion is
   cabinet-corroborated and I trust it, but I never re-drove the DevExpress SPA myself. It's the one
   load-bearing claim this session I accepted on a single agent's word.
4. **Stand up M2 freshness early.** Verified facts have a half-life; without the cron, this whole session's
   verification decays and the next session re-verifies the same things.

## 7. Honest bottom line
The memory is meaningfully more alive than at session start — it now answers real questions about patents,
commerce, and identifiers with live-verified, provenance-tagged facts, and for the first time findings flowed
*into* canon instead of piling up beside it. But "alive" is not "self-sustaining." What I built is a proven
loop run by hand. The next session's job is not more harvesting — it's making the loop cheap (M1) and
self-refreshing (M2) so it keeps turning when no one is watching.
