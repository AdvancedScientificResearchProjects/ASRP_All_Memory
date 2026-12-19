# Covered Materials — factual inventory (working draft)

**Prepared** 2026-08-24 · **Not for sending.** This is the factual basis for counsel to work from,
in response to item 2 of WireBee's letter. Every row below was verified on this machine on
2026-08-24 and is re-verifiable by the command noted.

**Scope warning.** The prior handoff assumed the material was confined to the two portfolio repos.
That is wrong. Seven distinct locations hold WireBee-related material. Do not certify anything
against the old two-repo picture.

## A. Locations holding WireBee-related material

| # | Location | Remote | GitHub visibility (verified 2026-08-24) | What it holds |
| --- | --- | --- | --- | --- |
| 1 | `~/Projects/asrp/portfolio/asrp.portfolio` | `AdvancedScientificResearchProjects/asrp.portfolio` | **PRIVATE** | Extended master of the consolidated case; 3 original per-subsystem cases naming WireBee; 3 product recordings (~73 MB, Git LFS); 8 PDFs; full history + backup tags |
| 2 | `~/Projects/asrp/portfolio/asrp-portfolio-public` | `…/asrp-portfolio-public` | **PRIVATE** | Published revisions of the case study in history; telephony case withdrawn from branch at `10d0a83` |
| 3 | `~/Projects/wirebee-contract-docs` | `…/wirebee-contract-docs` | **PRIVATE** | **257 files.** Self-described "WireBee Documentation Repository". Per-project deep technical docs (Ultravox, Smart Queue, NetSapiens) incl. `architecture.md`, `data-model.md`, `call-flow.md`, `known-gaps-and-lifecycle.md`; the signed contract; evidence records; screenshot; demo `.mp3`; `wirebee-data.zip`; 11 NetSapiens auditor prompt templates |
| 4 | `~/Projects/Kapustin/Kapustin2000` | `Kapustin2000/Kapustin2000` | **PRIVATE** | 5 language versions of the published article (parts 1–2) **and unpublished-externally parts 3 and 4** — see §C |
| 5 | `~/Projects/asrp/asrp-core/asrp.memory` | *not a git repo* | n/a (local only) | `sources/legal/wirebee-2026-08/` — the Aug 10 letter, attachments ASRP-1…ASRP-7, counsel brief, ICA-113 text. **`sources/knowledge/arcanum12th-documents/`** — a second full copy of parts 1–4 as a knowledge hub, `active: true` |
| 6 | `~/Projects/Kapustin/content-workspace` | `Kapustin2000/content-workspace` | **PRIVATE** | Drafting workspace copy of the telephony content |
| 7 | `~/Projects/Kapustin/content-orchestrator-cursor` | `…/content-orchestrator-cursor` | **PRIVATE** | Submodule + **a stale worktree** `workspace/.claude/worktrees/voice-ai-content-strategy-5201a6/` holding a third copy |

Verify: `gh repo view <repo> --json visibility,isPrivate`

**No repository is public. No forks, no stars, no watchers on any of them.**

## B. "The corrected article" — located

WireBee's complaint about identifiers "on pages 5 and 14" refers to:

- `asrp.memory/sources/legal/wirebee-2026-08/attachments/ASRP-1-article-corrected-EN.md`
- `…/ASRP-1-article-corrected-RU.md`
- `…/ASRP-1-article-corrected-EN-RU.pdf` (the paginated document they cite)

**Their factual claim is correct.** `/jambonz/dial-end-webhook`, `addDialVerbs()`, `routeToResource`
and `routeToResourceType` are present in the corrected article and in its upstream source
(`Kapustin2000/publications/technical-articles/anatomy-of-a-phone-call/article.en.md`, lines
161–166, 175, 298–299) and in the arcanum12th copy (`content.en.md`, same lines). The Aug 10 letter
stated at line 83 that "every one of them is gone." That statement was inaccurate.

The prior handoff recorded these identifiers as absent — that was true of the two *portfolio* repos
only, which is where it looked.

## C. Parts 3 and 4 — the closest match to their complaint, and previously unlisted

Two further articles exist that the correspondence has never mentioned:

| Article | Location | `status` | `platforms` |
| --- | --- | --- | --- |
| Part 3 — "Why Production Telephony Breaks Not on the API, But on State Reconciliation" | `Kapustin2000/publications/technical-articles/telephony-state-reconciliation/` + arcanum12th copy | `published` | `[Kapustin2000]` only |
| Part 4 — "The Voice AI Agent That Doesn't Own the Phone Call: Four Channels, Honest Constraints, and an Agent That Calls Itself" | `…/voice-ai-agent-call-control/` + arcanum12th copy | `published` | `[Kapustin2000]` only |

`platforms: [Kapustin2000]` means they were published only into the private `Kapustin2000` repo —
**not** to Medium, Habr or Hashnode. Both are dated Jul 2026.

These matter because they describe, in prose, nearly every mechanism WireBee's letter enumerates —
more closely than either case study does:

| WireBee's letter says the material discloses | Part 3 / Part 4 text |
| --- | --- |
| authority split between external telephony system and platform DB | "the PBX stays authoritative only for the live external state", platform keeps a "local mirror" |
| direct mutations, event-driven healing, periodic reconciliation | the three named paths: "**direct mutations**", inbound webhooks that "**heal**" the DB, "**a scheduled reaper**… every fifteen minutes" |
| bounded event buffering, replay, per-item error isolation, re-queuing | "**buffered in Redis** … for about an hour", "**replays** everything that piled up", "processes each delayed event separately — so an error in one doesn't block the rest", "puts it back on the queue" |
| the correlation mechanism | the media-gateway/PBX race over "the correlation key", diagnosed and fixed |
| in-house ring-all routing, first-answer-wins, claim serialization | "**ring every agent who's currently active in the queue at the same time**… guarantee exactly one winner, even if two people answer within milliseconds" |
| allocation of authority between telephony layer, voice model and backend; separate channels | "the telephony gateway owns the call, the model owns the dialogue, the backend owns state and policy, and all the channels between them are split by purpose" |
| self-testing materials | "rigorous self-testing… the digits didn't survive the phone line" |
| architecture diagrams | inline Mermaid diagrams of the PBX/backend/DB/reaper topology |
| production failure modes and their fixes | three named production cases with diagnosis and fix |

Part 3 and Part 4 also contain **public-facing `github.com/Kapustin2000/Kapustin2000/blob/master/…`
links** to parts 1 and 2 — written for a public reader. Those URLs currently 404 to anyone outside
the org because the repo is private.

**Consequence for the certification.** A certification built only from the portfolio repos would omit
parts 3 and 4, the arcanum12th hub, the contract-docs repo, the content workspace and the stale
worktree. Their letter defines Covered Materials by *category* ("all WireBee-related architecture
diagrams, correlation descriptions, data models, production-failure materials and fixes,
self-testing frameworks… extracts, adaptations, and copies"), not by document name — so these fall
inside it on their definition.

## D. External publication status — the one thing that could not be verified here

Bodies of parts 1–2 were removed from Medium, Habr and Hashnode around 2026-08-10…14 per
`letter-2026-08-10.md` (lines 68–72) and `brief.md` (line 24). Their letter asks for confirmation
that they "remain removed."

**This could not be confirmed from this machine.** All three URLs return **HTTP 403** to `curl` and to
automated fetching — bot blocking, which is not evidence either way:

- `https://medium.com/@kapustinomm/how-a-call-works-in-programmable-telephony-inbound-outbound-leg-a-and-leg-b-4b35440af1e1`
- `https://kapustinomm.hashnode.dev/how-a-call-works-in-programmable-telephony-inbound-outbound-leg-a-and-leg-b`
- `https://habr.com/en/articles/1050446/`

**Someone must open all three in a logged-out browser and screenshot them, dated,** before any
confirmation is signed. Note the Aug 10 letter cited the Habr URL as `/ru/articles/1050446/` and the
README as `/en/articles/1050446/` — check both locale paths, and check all five language versions.

Also unverified: whether `arcanum12th.education` serves any of parts 1–4 publicly. The one known
document URL (`/ru/documents/b84ee790-…`, the part-1 "original") returned only an app shell with a
login link — inconclusive. **The person who runs that platform must confirm what is publicly
reachable.**

## E. Access evidence — captured today, expires

GitHub traffic data retains **14 days only**. Snapshotted to
`evidence/traffic-snapshot-2026-08-24/` (8 JSON files, both portfolio repos: clones, views,
popular paths, referrers). For 2026-08-10 … 2026-08-23:

- `asrp-portfolio-public`: 10 views / **1 unique**; 1 clone / 1 unique (2026-08-20). Paths viewed
  include `/tree/main/projects/cloud-telephony-platform`. Referrer: `github.com` only.
- `asrp.portfolio`: 11 views / **1 unique**; 2 clones / 2 uniques (2026-08-20). Paths viewed are all
  `ai-org-platform` (**not** WireBee material).

One unique visitor on a private repo is consistent with the account owner. **No traffic data exists
for the five other locations, and none exists for 2026-07-16 … 2026-08-09 — that window is gone.**

## F. Still open — must be resolved before anything is signed

1. **Was `asrp-portfolio-public` ever public between 2026-07-16 and 2026-08-24?** Unresolved. The
   audit-log API returned 404: it requires GitHub Enterprise Cloud and an `admin:org` scope the
   current token lacks (scopes: `admin:public_key, gist, read:org, repo`). **Must be read in the
   browser: Organization → Settings → Audit log, filter `repo.access`.** During 2026-07-19 …
   2026-08-09 the branch named WireBee and carried three downloadable product recordings, so this
   single fact decides whether "nothing was published" is true.
2. **The three article URLs + five language versions + arcanum12th** — logged-out browser check (§D).
3. **The stale worktree** at `content-orchestrator-cursor/workspace/.claude/worktrees/voice-ai-content-strategy-5201a6/`
   — an easily-missed copy. It must appear in the inventory.
4. **Any third-party recipient.** Nothing found on disk indicates the extended reference was ever
   sent to anyone. That is an absence of evidence in local files, **not** a verified negative — email,
   Slack/Telegram, Upwork/LinkedIn messages, proposals and CV attachments have not been searched.
   Their sentence "you are required to confirm that below" is the highest-risk item in the letter:
   it invites a signed negative. **Search sent-mail and messaging archives before answering it.**
