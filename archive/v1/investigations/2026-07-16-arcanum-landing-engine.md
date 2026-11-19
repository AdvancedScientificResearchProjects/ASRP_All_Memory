---
title: "Arcanum Landing Engine — full-stack AI landing system (case-study source)"
title_ru: "Arcanum Landing Engine — full-stack AI-система лендингов (материал для кейс-стади)"
type: moc
lang: en
cluster: education
related: ["[[arcanum12th-education]]", "[[arcanum12th-bot]]", "[[asrp-tech]]"]
status: verified
updated: 2026-07-16
---

# Arcanum Landing Engine — investigation snapshot

Process snapshot (direct read-only code inspection of local clones), NOT canon. Source material for
an ASRP portfolio case study titled **"Arcanum Landing Engine"**. Full dossier lives outside this repo
at `/Users/mykhailokapustin/Projects/asrp/ARCANUM_INVESTIGATION.md`. Live product:
[arcanum12th.education](https://arcanum12th.education) (14 courses, authoring panel at `/author`).
All repos under GitHub org `AdvancedScientificResearchProjects`.

## 0. What it is

A **full-cycle, AI-assisted landing-page system** for a multilingual education platform. Backend GraphQL
API assembles a "build context" from real course data → calls a headless **AI agent** (FastAPI + OpenAI)
that plans layout, writes copy, validates against a block catalog, and self-repairs → emits a JSON
payload `{ sections: [{ id, type, props }], themeStyles }` → human authors refine it in a **Nuxt admin
editor** → API persists per (course, language) as JSONB → a **public Nuxt renderer** maps each section
`type` to a Vue component and paints the live page. Stitched together as a submodule monorepo
(`arcanum12th-core`), deployed as Docker containers to GHCR behind Nginx/TLS.

## 1. Components (4 repos + 1 consumer)

| Repo | Role | Stack | Commits · span |
|---|---|---|---|
| `agent-landing-builder` | AI landing generator (headless, JSON only) | FastAPI ≥0.115, pydantic ≥2.8, **OpenAI `gpt-4o-mini`** (env-driven), py3.13 | 54 · 2026-06-06→06-12 |
| `arcanum12th-api` | backend; context assembly + agent orchestration + persistence | **Node.js Apollo Server 4 + Express + Sequelize/Postgres** (NOT Python) | 572 (main) / 657 (asrp-core submodule) · 2024-01→2026-05 |
| `arcanum12th-author-web` | authoring/admin frontend (visual Landing Builder) | **Nuxt 4 + Vue 3 + shadcn-vue + Tailwind v4 + TipTap + Apollo**, 14 locales | 619 · 2026-02→2026-07 |
| `arcanum12th-website` | public renderer (consumer end of the contract) | **Nuxt 3 + Vue 3 + Tailwind v4 + Apollo** | v1.0.6 |
| `arcanum12th-telegram-bot` | Telegram consumer (dream diary + course browse); **NOT part of landing pipeline** | Telegraf 4.15 + pg-boss + Redis + OpenAI | 279 · 2024-01→2026-05 |

## 2. The agent pipeline (planner → composer → validator → repair)

`agent-landing-builder`, `agent/core/orchestrator.py` `build_landing()`:
1. **Planner** — `plan_layout_with_llm()` (`@landing-planner`) → deterministic fallback `plan_sections()`.
2. **Composer** — `build_with_llm()` (`@landing-copywriter`) → fallback `compose_payload()`.
3. **Validator** — `validate_payload()` + `evaluate_landing_quality()` + LLM `@landing-evaluator`.
4. **Repair** — `repair_with_llm()` (`@landing-reflector`) + deterministic `repair_payload()`; kept only
   if it lowers the issue count (`if len(repaired_issues) <= len(issues)`).

Every LLM stage degrades gracefully to a deterministic path without an `OPENAI_API_KEY`. API surface:
`POST /build-page`, `/refine-page` (needs `previous_draft`), `/validate-page`, `GET /health`
(`agent/api/routes.py`, v0.1.0).

**Iterative-quality evidence** — `artifacts/latest_landing_payload_v1..v7.json` (2026-06-08→09): section
count steady at 12, but populated prop-keys climb 139→**179** and empty props fall to 3–9 mid-series,
with variant upgrades (`features-v2`, `faq-v1`) — direct proof the repair/eval loop tightens output.

## 3. The "landing contract" — replicated, not shared

The payload is `{ sections: [{ id, type, props }], themeStyles }`. There is **no shared package**; the
contract (`{id,type,props}` + the valid `type` vocabulary) is replicated by convention in three places
(wire type is opaque `GraphQLJSON`, so nothing machine-checks it end-to-end):
1. **Agent** — `agent/catalog/defaults/**` + `LandingBuilderService.js` constraints
   (`must_include: [header,hero,about,contact,footer]`, `max_sections: 14`, `preferred_order`, layout
   hints `mode: llm_content|deterministic_props`).
2. **Editor** — author-web `landingSectionComponents.ts` + `landingDefaultProps.ts` +
   `useLandingSections.ts` (~60 block types, ⌘K palette).
3. **Renderer** — website `src/widgets/lending/landing-sections/SectionRenderer.vue` (`sectionMap`).

Commit `4aa104f "Sync catalog with frontend landing contracts"` (agent, 2026-06-09, −1,162 lines) is the
moment the agent's catalog was pinned to the frontend's real block/prop shapes. Canonical schema doc:
`author-web/docs/landing-json-structure (1).md`. **Known drift risk:** author-web's `sectionComponentMap`
supports types (`hero-v2`, `blog-post-v2/v3`, `pricing-v1..v3`, `article-v1..v3`, `features-v4`) absent
from the website's `sectionMap` → such a section silently renders nothing on the public site.

Storage: `CourseLandingContent { courseId, languageId, sections: JSONB }`, one row per (course, language);
public read is eager-loaded via the `course` query (no separate public "get landing" resolver).

## 4. Two findings worth flagging

- **⚠️ API clone discrepancy.** The standalone clone `arcanum12th/arcanum12th-api` (572 commits, HEAD
  `8006cd8`) is **strictly behind** the `asrp-core/arcanum12th-core/api` submodule (657 commits; main's
  HEAD is an ancestor, +85 commits, no divergence). **The AI `LandingBuilderService` + `LandingBuilder`
  resolvers + `landing_builder_calls` audit table exist ONLY in the asrp-core submodule copy** — the
  standalone clone predates the AI feature and supports only manual author CRUD of `sections` JSON. For
  the case study, the canonical backend is `asrp-core/arcanum12th-core/api`.
- **Telegram bot is a separate product line**, not part of the landing engine. Its only landing
  touchpoint is reading a `landingUrl` scalar returned by course/research GraphQL queries (i.e. it can
  surface a link) — it never generates, edits, or renders landing payloads.

## 5. IP timeline — Arcanum PREDATES Osnova (confirmed from commit dates)

| Repo | Org | First commit | Last | Commits |
|---|---|---|---|---|
| `agent-landing-builder` (Arcanum) | AdvancedScientificResearchProjects | **2026-06-06** | 2026-06-12 | 54 |
| `agent-landing-builder` ("Landing Architect") | osnova-gmbh | **2026-07-07** | 2026-07-08 | 44 |

The ASRP Arcanum agent predates the Osnova rebuild by **~one month**. `osnova-gmbh/agent-landing-builder`
("Landing Architect", built on Osnova's cogit runtime + SDK) is a later re-platforming of the same idea —
a descendant of, and distinct from, this Arcanum original. Supporting evidence: the API's landing feature
landed May 2026 (`CourseLandingContent` entity 2026-05-13) and author-web's Landing Builder epic ran
May–Jul 2026 — all preceding the July Osnova work. **For the case study: Arcanum Landing Engine is the
primary, original ASRP product; Osnova's Landing Architect is the later fork/rebuild.**

## 6. Deployment / maturity

Production, actively deployed (live site). Docker Compose (`api/docker-compose.dev.yml`) behind
Nginx + certbot; Postgres 17 + Redis + Mongo; PM2 cluster inside app containers; agent runs as an
internal-only service the author-API `depends_on`. Images → GHCR (`ghcr.io/advancedscientificresearchprojects/*`).
CI: author-web `ci-docker.yml` + `deploy.yml` (SSH deploy on green CI); agent `ci-docker.yml`; API
`.gitlab-ci.yml` + GitHub Actions. Agent is a v0.1.0 well-structured MVP (no auth/rate-limit on endpoints
yet); the frontends + API are production-grade.

## 7. Screenshot-worthy surfaces (for the case study)

Live course landings on arcanum12th.education (14 courses × multiple locales) · the author-web Landing
Builder (⌘K palette, section cards, inline `Editable*` editors, light/dark oklch theme customizer,
per-language switcher, import/export JSON, "generate with AI") · the v1→v7 agent artifacts (quality
before/after) · the planner→composer→validator→repair diagram + three-way catalog contract · the
`landing_builder_calls` audit trail.
