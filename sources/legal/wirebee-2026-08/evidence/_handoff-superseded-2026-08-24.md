# WireBee — handoff brief

**Prepared** 2026-08-24 · **Deliberately kept outside both git repositories** (`portfolio/` is not a
repo), because both repos are the subject of a preservation demand.

**This is not legal advice, and nothing here should be sent to WireBee without a lawyer.** Their
letter cites contract clauses, requires a certification signed personally by Mykhailo Kapustin, and
reserves all rights and remedies. The single hard rule below is the certification: it must be
factually correct.

---

## 1. Who and what

- **Client:** WireBee (wirebee.com) — AI call automation for freight brokerages. Letter from
  **Alexandru Boruz, CTO**.
- **Engagement:** telephony, Nov 2025 – Jul 2026, contract, status *pilot*. Delivered by the Kazakh
  entity (`org: asrp` = Advanced Scientific Research Projects LLP). The other portfolio case
  (`ai-agent-platform`, client Osnova) is the **US entity** and a **separate matter** — do not
  conflate them.
- **Contract clauses they invoke:** Schedule A 8.8 (prior-consent right), Section 7 and
  Schedule A §4.4 (their authority to direct). **The agreement itself has not been reviewed in this
  work — everything below is their reading of it.**

## 2. What their letter says

**Consent refused** for: the corrected article; the Aug 10 case study, named *or* anonymized; the
Aug 20 replacement; **any further shortened, anonymized, translated or otherwise modified version of
those materials**; any extended or private version; and all related architecture diagrams, data
models, implementation descriptions, production-failure materials, self-testing materials,
screenshots, recordings and walkthroughs. They will not sign ASRP-4. They will not edit ASRP's
drafts into something publishable. The only door left open: **express written consent naming the
exact final document and permitted use.**

Practical consequence: the "reduce it until acceptable" approach is foreclosed by the fourth item.
Further editing of this case is wasted effort.

**Anonymization rejected as insufficient.** They argue the Aug 20 version still identifies them via
"Cloud Telephony Platform", the domain line "cloud telephony for inbound call operations", and the
specific *combination* of external-PBX integration + in-house ring-all routing + voice-AI layer —
plus project-specific mechanisms: authority split between external system and platform DB with
direct mutations / event healing / periodic reconciliation; distributed-lock claim serialization,
first-answer-wins, layered enablement checks, deduplicated fallback; bounded event buffering, replay,
per-item error isolation, re-queuing; the four-channel split between telephony layer, voice model and
backend; stack, test scenarios, reliability mechanisms, delivered subsystems.

**Retention objection.** They quote §12 (Aug 10) and §10 (Aug 20) of ASRP's own case studies, which
said an extended version / private engineering reference exists and is available under NDA. Their
position: this represents that ASRP holds and offers access to an engineering reference about their
product, which was never authorized.

**Their demands.** Cease use/disclosure immediately · **full inventory by 2026-08-27** (every item,
where stored, on whose devices/accounts, everyone who received/accessed/was offered it, dates and
methods, every URL/repo/proposal/presentation/profile) · preserve one unaltered evidentiary set with
metadata and access logs · destroy all other copies *after* they confirm the preservation protocol ·
quarantine immutable backups · direct personnel/contractors to destroy · **signed certification
within two business days of destruction**, personally by Mykhailo Kapustin plus an authorized
representative if ASRP is a distinct entity. If the extended reference never existed, the
certification must say so expressly *and explain the contrary representations in those documents*.

## 3. Established facts (verified in the repos, re-verifiable)

Local paths: `~/Projects/asrp/portfolio/asrp.portfolio` (private, `master` @ `a9ff263`) and
`~/Projects/asrp/portfolio/asrp-portfolio-public` (`main` @ `10d0a83`).

**GitHub visibility right now:** both repos are **PRIVATE**. Confirmed:
`gh repo view AdvancedScientificResearchProjects/asrp-portfolio-public --json visibility,isPrivate,forkCount`
→ `PRIVATE`, `isPrivate: true`, `forkCount: 0`, `stargazerCount: 0`, created 2026-07-16.

**What was in the repo named `asrp-portfolio-public`, and when.** Reconstructed from the local backup
tags `backup/old-main` and `backup/pre-history-rewrite`:

| Date | Commit | Content |
| --- | --- | --- |
| 2026-07-19 | `1f2bac4` | Three telephony case studies — `pbx-integration`, `smart-queue`, `ai-voice-agent` — **naming WireBee** in `index.md` and `meta.yaml`. Plus **three product recordings** (`pbx_combined_final.mp4`, `voice-agent-load-found.mp4`, `voice-agent-load-not-found.mp4`) with posters and READMEs, one of which also names WireBee. |
| 2026-08-09 | `866bdaa` | Those three cases and their recordings removed. |
| 2026-08-09 | `d0cce12` | Consolidated **anonymized** `cloud-telephony-platform` case added. |
| 2026-08-10 | `f9ab5da` | Revised. |
| 2026-08-20 | `ec1ce5b`, `f38ebcd` → squashed to `3e15703` | Rewritten to a reduced disclosure level. History collapsed to a single root commit and **force-pushed**. |
| 2026-08-22 | `c65b795` | All "available under NDA" offers removed (see §4). |
| 2026-08-24 | `10d0a83` | Telephony case **withdrawn from the branch entirely**. |

**THE PIVOTAL UNRESOLVED QUESTION — resolve this first.** Was `asrp-portfolio-public` ever set to
public visibility on GitHub during 2026-07-16 … 2026-08-24? `gh` reports only current state.
Definitive source: **GitHub Organization → Settings → Audit log**, filter `repo.access` events.
Everything about how to answer WireBee turns on this:

- **Private throughout** → nothing was published. "Not published" is then a true statement.
- **Public at any point** → the client was named publicly and product recordings were publicly
  downloadable for roughly three weeks, and any statement that nothing was published is false.

Note also: after the 2026-08-20 force-push, pre-rewrite commits are unreachable from the branch but
may persist on GitHub by SHA until garbage collection. Relevant to both "cease disclosure" and
"preserve".

**Identifiers they name are NOT in either repo.** `/jambonz/dial-end-webhook`, `addDialVerbs()`,
`routeToResource`, `routeToResourceType` — zero hits in working trees and in all history of both
repos (`git log --all -S'<id>'`). Their complaint about "pages 5 and 14" concerns **the corrected
article**, a separate artifact. **Its location has not been identified and needs to be found** — it
belongs in the inventory.

**Materials currently held (all in the private repo, all still intact):**

| Item | Path |
| --- | --- |
| Extended master of the consolidated case | `projects/cloud-telephony-platform/` (+ 2 PDFs) |
| Three original per-subsystem cases, **naming WireBee** | `projects/pbx-integration/`, `projects/smart-queue/`, `projects/ai-voice-agent/` (+ 6 PDFs) |
| **Three product recordings**, Git LFS, ~73 MB total | `demos/pbx_combined_final/` (44M), `demos/voice-agent-load-found/` (12M), `demos/voice-agent-load-not-found/` (17M) |
| Files still naming WireBee (7) | the 6 meta/index files above + `demos/pbx_combined_final/README.md` |
| Every published revision | git history of both repos; local tags `backup/old-main`, `backup/pre-history-rewrite` |

## 4. What was already done (2026-08-22 and 08-24)

- **All 32 "available under NDA" offers removed** from both case studies and the catalogue: the
  Deeper detail section deleted in full, the recordings FAQ entry deleted, the offer stripped from
  the disclosure banner, footer, `meta.yaml` summaries, projects index, catalogue generator, and one
  closing line in Hard problems that advertised an extended version without the word "NDA". Nothing
  replaced it. `scripts/lint.py` now **fails the build** on any such wording (it previously *warned
  when the offer was absent* — i.e. it required the breach).
- **Telephony case withdrawn from publication** (`10d0a83`). Files removed from the branch;
  **history deliberately not rewritten again**, because rewriting after a preservation demand would
  look like destroying evidence.
- **Nothing has been deleted.** Extended masters, the three named cases, the recordings and all
  history are untouched and must stay that way until the preservation protocol is agreed.

## 5. Immediate agenda for the next session

1. **Resolve the visibility question** from the org audit log. Nothing else can be drafted first.
2. **Lawyer, today.** Deadline is 2026-08-27. Do not answer on the merits, sign, certify, or delete
   anything before that.
3. **Check GitHub Insights → Traffic** (clones and views, July–August) — the only source for "who
   accessed it", and it retains only 14 days.
4. **Locate "the corrected article"** containing `addDialVerbs()` etc. — not in these repos.
5. **Build the factual inventory** for their item 2. Most of the content is in §3 above.

## 6. Hard constraints

- **Do not delete anything** until the preservation protocol is confirmed by them or counsel.
- **Do not rewrite git history again** in either repo.
- **The certification must be true.** They wrote: *"WireBee is not presently asserting that any third
  party has already received these materials; you are required to confirm that below."* That is
  phrased by someone who allows for the answer being no. They quote section numbers and PDF page
  numbers, so they read the documents closely and likely retained copies. A denial that turns out to
  be wrong converts a contractual dispute about consent into a dispute about a false signed
  statement, which is far worse than the underlying publication.
- **A denial does not end the correspondence — it invites verification.** What ends it: a short reply
  that does not argue, confirms publication has ceased and will not resume without their written
  consent, states that the inventory is being prepared, and routes everything else through counsel.
- Do not offer, or describe ASRP as holding, any client material under an NDA with a third party. An
  NDA between ASRP and someone else cannot authorize disclosing WireBee's information. This is
  recorded as a standing rule in `asrp.portfolio/PUBLISHING.md`.

## 7. Also unresolved, separate from WireBee

`ai-agent-platform` (client **Osnova**) is still published in the private-visibility repo and has
**no written consent either**. Osnova has objected three times — most recently that documents of this
kind "usually end after What was built", which was not clarified. A drafted reply to them exists in
the prior session but was not sent.

---

# UPDATE — 2026-08-24 (session 2)

Everything above stands except where corrected here. Two companion files, same directory, both
outside any git repo:

- `evidence/INVENTORY-DRAFT-2026-08-24.md` — the factual inventory for their item 2
- `evidence/CONTRACT-CLAUSES-2026-08-24.md` — the actual text of the three clauses they invoke
- `evidence/traffic-snapshot-2026-08-24/` — GitHub traffic JSON, captured before its 14-day expiry

## Resolved

- **§5.3 traffic — captured.** Both portfolio repos, 2026-08-10…23: 1 unique viewer each, 2–3
  clones, referrer `github.com` only. Consistent with the account owner. The 2026-07-16…08-09 window
  is permanently gone.
- **§5.4 "the corrected article" — found.** It is `ASRP-1-article-corrected-{EN,RU}.md` + the EN-RU
  PDF in `asrp.memory/sources/legal/wirebee-2026-08/attachments/`. **Their identifier complaint is
  correct**: `addDialVerbs()`, `/jambonz/dial-end-webhook`, `routeToResource`,
  `routeToResourceType` are all still in it, and in its source article. §3 above recorded them as
  absent — true of the two portfolio repos, which is the only place that search looked. The Aug 10
  letter's line 83 ("every one of them is gone") was inaccurate.
- **§1 "the agreement has not been reviewed" — it is on disk**, at
  `wirebee-contract-docs/records/contracts/Mykhailo_Kapustin_Contract.pdf` (ICA-113, 22pp), and is
  now summarised. Headline: on **8.8 they are right** (prior written consent required, no
  anonymisation carve-out); **Section 7 obliges delivery, not destruction**; **§4.4's destruction
  duty is conditioned on termination, and the Term appears to still be running** (effective
  2025-11-04, auto-renewing, no termination notice found). The Consultant is
  "KAPUSTIN MYKHAILO **dba** Advanced Scientific Research Projects Ltd." — an individual, not a
  distinct entity.

## The material correction — scope

**§3's "materials currently held" table is substantially incomplete.** WireBee-related material sits
in **seven** locations, not two:

1. `asrp.portfolio` · 2. `asrp-portfolio-public` · 3. **`~/Projects/wirebee-contract-docs`** (257
files, self-titled "WireBee Documentation Repository": per-project `architecture.md`,
`data-model.md`, `call-flow.md`, the contract, evidence, a screenshot, a demo `.mp3`,
`wirebee-data.zip`) · 4. **`Kapustin2000`** (5 language versions of parts 1–2, plus parts 3 and 4) ·
5. **`asrp.memory`** (the legal folder *and* a second full copy of parts 1–4 in
`sources/knowledge/arcanum12th-documents/`, `active: true`) · 6. **`content-workspace`** ·
7. **`content-orchestrator-cursor`**, including a stale worktree
`workspace/.claude/worktrees/voice-ai-content-strategy-5201a6/` holding a third copy.

**All seven are private on GitHub. No forks, stars or watchers anywhere.** (`asrp.memory` is not a
git repo at all — local only.)

**Parts 3 and 4 are the real exposure, and no correspondence has ever mentioned them.**
"Why Production Telephony Breaks Not on the API, But on State Reconciliation" and "The Voice AI
Agent That Doesn't Own the Phone Call" (both Jul 2026, `status: published`, `platforms:
[Kapustin2000]` — so *not* on Medium/Habr/Hashnode). Between them they describe, in prose and Mermaid
diagrams, almost the exact list in WireBee's letter: the reaper reconciliation on a fifteen-minute
cycle, Redis buffering with replay and per-item error isolation and re-queuing, the correlation-key
race, ring-all with exactly-one-winner, the four-way authority split between gateway/model/backend,
and the self-testing framework. The clause-by-clause mapping is in the inventory file, §C. They also
carry public `github.com/Kapustin2000/…` links, i.e. they were written for a public reader.

Any certification drawn from the old two-repo picture would be materially incomplete. Their letter
defines Covered Materials by category, not by document name, so these fall inside it.

## Still open — nothing can be signed until these are answered

1. **Was `asrp-portfolio-public` ever public?** Still unresolved, and still the pivot. The audit-log
   API is unavailable here: it needs GitHub Enterprise Cloud and an `admin:org` scope the current
   token lacks (`admin:public_key, gist, read:org, repo`). **Browser only: Org → Settings → Audit
   log, filter `repo.access`.**
2. **Are the three article bodies still down?** Medium, Hashnode and Habr all return **403** to
   automated fetching — bot blocking, not evidence. Check logged-out in a browser, screenshot dated,
   both Habr locale paths (`/ru/` and `/en/`), and all five language versions. Also establish what
   `arcanum12th.education` serves publicly — its part-1 URL returned only an app shell.
3. **Has anything gone to a third party?** Nothing on disk suggests it, but **email, Slack/Telegram,
   Upwork/LinkedIn messages, proposals and CV attachments have not been searched.** Their line "you
   are required to confirm that below" is the single highest-risk item in the letter — it invites a
   signed negative. Search before answering it.
4. **Lawyer, and the 2026-08-27 deadline.** Unchanged from §5.2 and still the first move.

## Constraints — unchanged and now more load-bearing

Nothing was deleted, moved or rewritten in this session; only new files were written, all of them
outside the repos. §6 still holds: **do not delete, do not rewrite history, and the certification
must be true.** The scope correction above is precisely why the last of those matters — the honest
answer to their inventory demand is larger than the previous picture, and a narrow certification
signed in good faith off §3 alone would have been wrong.
