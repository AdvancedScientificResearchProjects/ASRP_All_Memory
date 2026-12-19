# Covered Materials — Inventory

**Date:** 2026-08-24 · **Status:** DRAFT for counsel review. All `[VERIFY]` items closed
2026-08-24: statements about past events are confirmed by Mykhailo Kapustin from his own
knowledge; the Medium part-2 URL is additionally verified by a dated screenshot
(`article-checks-2026-08-24/`). Documented checks (GitHub audit log, mail archives) were not
performed and remain available on counsel's request. Prepared as the response to item 2 of
WireBee's letter received 2026-08-24 (inventory due 2026-08-27). Companion documents: detailed
factual basis `INVENTORY-DRAFT-2026-08-24.md` (internal), draft reply `DRAFT-REPLY-2026-08-24.md`.

**To:** alex@wirebee.com
**Subject:** Re: WireBee — Covered Materials inventory

---

## 1. Preliminary statement

No consolidated extended version or "engineering reference" ever existed as a separate, finished
document. Section 12 of our 10 August document described what we proposed to prepare if a narrower
version were agreed — not a document that then existed; Section 10 of the 20 August document framed
the same intention as a standing offer. Presenting an intention as existing material was our error.
Working materials created in the course of the engagement do exist; they are itemised below; we are
ready to destroy them immediately under your protocol.

## 2. Itemised locations

All identified copies reside on a single ASRP workstation and in the private GitHub repositories
listed below. Visibility of every repository was verified on 2026-08-24: all are **private**; none
has forks, stars or watchers.

**2.1 `AdvancedScientificResearchProjects/asrp.portfolio` — private GitHub + local working copy**
- Consolidated case study `projects/cloud-telephony-platform/` + 2 PDFs (EN, RU) — the versions sent
  to WireBee on 2026-08-10 (ASRP-2 / ASRP-3) and 2026-08-20.
- Three original per-subsystem case studies naming WireBee — `projects/pbx-integration/`,
  `projects/smart-queue/`, `projects/ai-voice-agent/`, 2 PDFs each.
- Three product recordings (Git LFS, with call audio): `demos/pbx_combined_final/…mp4` (44 MB),
  `demos/voice-agent-load-found/…mp4` (11 MB), `demos/voice-agent-load-not-found/…mp4` (16 MB),
  with posters and READMEs.
- Full git history, including local tags `backup/old-main`, `backup/pre-history-rewrite`.
- Disclosed: to WireBee only, by email, 2026-08-10 and 2026-08-20.

**2.2 `AdvancedScientificResearchProjects/asrp-portfolio-public` — private GitHub**
- Created 2026-07-16. Carried the three named case studies and the three recordings from
  2026-07-19 (`1f2bac4`); withdrawn 2026-08-09 (`866bdaa`), replaced by an anonymised consolidated
  case (`d0cce12`); rewritten to reduced disclosure with history collapsed by force-push on
  2026-08-20 (`3e15703`); all "available under NDA" wording removed 2026-08-22 (`c65b795`); the
  telephony case fully removed from the active branch 2026-08-24 (`10d0a83`).
- The active branch now contains no telephony material. All prior versions remain in repository
  history, including pre-rewrite commits left unreachable by the 2026-08-20 force-push.
- Disclosed: to WireBee only, by email. The repository has been private throughout its existence
  (owner-confirmed 2026-08-24).

**2.3 `AdvancedScientificResearchProjects/wirebee-contract-docs` — private GitHub + local**
- 257 files of working documentation created during the engagement (Nov 2025 – Jul 2026):
  - Per-project technical docs — `projects/netsapiens/`, `projects/smart-queue/`,
    `projects/ultravox/` (architecture, data models, call flows, correlation, known gaps and
    lifecycle, risks).
  - `projects/ultravox/prompt-versions/v01–v07` — seven dated versions of the voice-agent system
    prompt (2025-12-06 … live).
  - `archive/wirebee-data/` — 18 files (commit / PR / issue logs, engineering stack, infrastructure
    and availability, realtime logic, telephony stack, voice-AI analyses).
  - `artifacts/` — demo audio (7 MB), screenshot (300 KB), `wirebee-data.zip`.
  - `templates/prompts/` — 11 NetSapiens auditor prompt templates.
  - `records/` — signed ICA-113, monthly delivery certificates and invoices, document generator,
    draft reference letters.
- Never offered or disclosed as a whole, to WireBee or anyone else.

**2.4 `Kapustin2000/Kapustin2000` — private GitHub + local**
- `publications/technical-articles/`: parts 1–2 of the telephony article series in 5 languages —
  published externally (Medium, Habr, Hashnode); bodies removed 2026-08-10…14.
- Parts 3 and 4 (Jul 2026): held only in this private repository; never published externally and
  not previously mentioned in the correspondence with WireBee.

**2.5 `asrp.memory` — local directory, not a git repository**
- `sources/legal/wirebee-2026-08/`: WireBee's correspondence, attachment set ASRP-1…ASRP-7
  (including the corrected article EN / RU / PDF — ASRP-1), consent-request drafts, counsel briefs,
  ICA-113 text.
- `sources/knowledge/arcanum12th-documents/`: a second full copy of article parts 1–4
  (knowledge-hub copy).

**2.6 `Kapustin2000/content-workspace` — private GitHub + local**
- Drafting workspace copy of the telephony content (`content/telephony/`).

**2.7 `Kapustin2000/content-orchestrator-cursor` — private GitHub + local**
- Submodule copy of the content workspace, plus a stale worktree
  `workspace/.claude/worktrees/voice-ai-content-strategy-5201a6/` holding a third copy.

## 3. External publication status

- Case studies: no version was published to any public repository, profile, proposal, presentation
  or marketing material.
- Article parts 1–2: bodies removed from Medium, Habr and Hashnode on 2026-08-10…14:
  - `medium.com/@kapustinomm/how-a-call-works-…-4b35440af1e1` — verified 2026-08-24, dated
    screenshot on file (`article-checks-2026-08-24/medium-part2-stub-2026-08-24.png`)
  - `kapustinomm.hashnode.dev/how-a-call-works-…`
  - `habr.com/en/articles/1050446/` (the `/ru/` locale redirects to `/en/`)
- Article parts 3–4: never published outside the private repositories listed in §2.4–2.5.
- `arcanum12th.education`: the known part-1 document URL returns an application shell with a login
  link to unauthenticated visitors; confirmation of public reachability is pending.

## 4. Access

- Repositories private at verification (2026-08-24); no forks, stars or watchers on any of them.
- GitHub traffic for 2026-08-10…23 (retained 14 days; snapshotted 2026-08-24):
  `asrp-portfolio-public` — 10 views / 1 unique visitor, 1 clone; `asrp.portfolio` — 11 views /
  1 unique visitor, 2 clones, all viewed paths relating to a different (non-WireBee) project.
  Consistent with access by the account owner only.
- No traffic data exists for 2026-07-16…08-09 (GitHub retention window).

## 5. Third parties

No record has been found that any Covered Material was offered or provided to any third party.
Local files have been searched; no third-party disclosure is known to the owner (confirmed
2026-08-24). Sent-mail and messaging archives were not searched; that check remains available on
counsel's request.

## 6. Provenance of statements about past events

Statements in §2–§5 about what was published, disclosed or offered are confirmed by
Mykhailo Kapustin from his own knowledge on 2026-08-24. One item is additionally verified by
documentary evidence: the Medium part-2 URL (§3, dated screenshot on file). The GitHub
organization audit log and mail/messaging archives were not searched; both checks remain available
should counsel require documentary proof before sending.

## 7. Preservation and destruction

Nothing has been deleted since your letter, and no repository history has been rewritten since
2026-08-20. The material is preserved complete and unaltered, with metadata and access logs. We are
ready to destroy all copies other than the evidentiary set — and to transfer that set to you —
immediately upon your confirmation of the preservation protocol and transfer method, and in any
event within two business days of receiving your instructions.

Regards,

Mykhailo Kapustin
Advanced Scientific Research Projects
