**English | [Русский](README.ru.md)**

<div align="center">

<img src="guide/assets/banner/hero-banner.en.svg" width="100%" alt="asrp.memory: six cluster nodes around one brain hub with entity-page counts, and three computed figures (generated illustration)">

# asrp.memory

**ASRP's second memory — curated navigation layer + materials aggregator**

| Repository | Status |
|---|---|
| `asrp.memory` | ACTIVE |

**Organization:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%2F%2FRU-brightgreen)]()
[![Mode](https://img.shields.io/badge/Mode-Private%20Brain-lightgrey)]()
[![Status](https://img.shields.io/badge/Status-Living%20Canon-success)]()
<!-- badges -->
![Entities](https://img.shields.io/badge/entity_pages-181-1f6feb?style=flat-square)
![Sources](https://img.shields.io/badge/source_submodules-21-8957e5?style=flat-square)
![Eval](https://img.shields.io/badge/agent_accuracy-97%25_%E2%86%92_97%25-34d399?style=flat-square)
<!-- /badges -->

</div>

Part of Advanced Scientific Research Projects (ASRP) Ecosystem

> This repository is the organization's private curated knowledge canon. **It never goes public** — a future public-facing surface would be a separate, purpose-built repository over already-public sibling repos, never a clone or mirror of this one.

<!-- legacy-anchors --><a name="asrpmemory"></a>
## At a glance

- **What it is.** The second memory of the ASRP holding: a curated navigation layer (<!--n:entities-->181<!--/n--> entity pages, <!--n:clusters-->6<!--/n--> cluster maps, <!--n:dossiers-->37<!--/n--> dossiers, <!--n:registries-->11<!--/n--> registries, <!--n:adrs-->4<!--/n--> ADRs) over <!--n:submodules-->21<!--/n--> source repositories in `sources/`. Private, and it never publishes.
- **What is in it now.** <!--n:relations-->1047<!--/n--> sourced relations from <!--n:corpora-->21<!--/n--> corpora, <!--n:articles_total-->96<!--/n--> school and media articles linked to <!--n:links_total-->193<!--/n--> courses, studies, patents and entities, <!--n:repos-->262<!--/n--> organisation repositories mapped to entities and paths.
- **How to find a fact.** Open `index.md`: its first table routes a question type to the home of the fact and to the source that confirms it. Then cluster map, then an entity page, a registry or a dossier, then the primary document in `sources/`.
- **What backs the facts.** Facts live in registries keyed by external IDs (DOI, patent number, registry number); dossiers are written from the primary documents; every cross-project article link is checked against a verbatim quote. Not everything is approved yet: <!--n:ent_draft-->36<!--/n--> entity pages and all <!--n:dossiers-->37<!--/n--> dossiers are `draft`, <!--n:ent_unverified-->7<!--/n--> pages are `external-unverified`.
- **How it is kept healthy.** A report-only lint, a weekly freshness check of external IDs, and a golden-set eval on a clean agent: correct answers <!--n:eval_before-->97<!--/n-->% → <!--n:eval_after-->97<!--/n-->%, false claims <!--n:eval_false_before-->0.0<!--/n-->% → <!--n:eval_false_after-->0.0<!--/n-->% (<!--n:eval_questions-->70<!--/n--> questions, <!--n:eval_reps-->3<!--/n--> runs each).
- **What is open.** <!--n:owner_decisions-->14<!--/n--> owner decisions (patent assignment, Kazpatent deadlines, personal-data review of files in `sources/legal/`, approval of drafts), two open governance items (governance table: 2 open · 1 ruled, materials pending · 1 resolved), the weak spots of the eval (DAAT Crystal first). See [Governance](guide/GOVERNANCE.md).

<!-- legacy-anchors --><a name="quick-navigation--быстрая-навигация"></a>
## Quick navigation

| &nbsp;&nbsp;Icon&nbsp;&nbsp; | Section | What is inside |
|:---:|---|---|
| <img src="guide/assets/icons/architecture.svg" width="44" alt="architecture icon"> | **[Architecture](guide/ARCHITECTURE.md)** | brain vs materials, two layers, trust order, the Conflict Rule |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="navigation icon"> | **[Navigation](guide/NAVIGATION.md)** | how an agent or a human finds a fact; registries, dossiers, maps |
| <img src="guide/assets/icons/sources.svg" width="44" alt="sources icon"> | **[Sources](guide/SOURCES.md)** | <!--n:submodules-->21<!--/n--> submodules in <!--n:groups-->9<!--/n--> groups, update modes, the passport standard |
| <img src="guide/assets/icons/learning.svg" width="44" alt="learning icon"> | **[Learning](guide/LEARNING.md)** | aliases, harvest records, relations ledger, repositories registry, material links |
| <img src="guide/assets/icons/quality.svg" width="44" alt="quality icon"> | **[Quality](guide/QUALITY.md)** | lint, freshness, the agent eval and its before/after numbers |
| <img src="guide/assets/icons/governance.svg" width="44" alt="governance icon"> | **[Governance](guide/GOVERNANCE.md)** | caveat flags and their state, open decisions of the owner |
| <img src="guide/assets/icons/security.svg" width="44" alt="security icon"> | **[Security](guide/SECURITY.md)** | three tiers of sensitivity, what never goes into git |
| <img src="guide/assets/icons/structure.svg" width="44" alt="structure icon"> | **[Structure](guide/STRUCTURE.md)** | the folder tree, generated files |
| <img src="guide/assets/icons/maintenance.svg" width="44" alt="maintenance icon"> | **[Maintenance](guide/MAINTENANCE.md)** | preflight/postflight write ritual, three processes, CI, regenerating this page |
| <img src="guide/assets/icons/ecosystem.svg" width="44" alt="ecosystem icon"> | **[ASRP Ecosystem](guide/ECOSYSTEM.md)** | related repositories, relation to the study hubs |
| <img src="guide/assets/icons/navigation.svg" width="44" alt="graph icon"> | **[Graph](graph/README.md)** | interactive graph of entities, dossiers and article links (local file, private) |

Full list: [guide index](guide/README.md).

**On this page:** [Architecture](#architecture) · [Navigation](#navigation) · [Materials layer](#materials-layer) · [Learning](#learning) · [Quality](#quality-and-eval) · [Governance](#governance-and-open-questions) · [Structure](#structure) · [Security](#security) · [Maintenance](#maintenance) · [ASRP Ecosystem](#asrp-ecosystem) · [Contact](#contact)

---

<!-- legacy-anchors --><a name="overview--обзор"></a><a name="english"></a><a name="русский"></a><a name="architecture--архитектура-мозг--материалы"></a>
## Architecture

<!-- excerpt ARCHITECTURE 0 -->
<div align="center">
<img src="guide/assets/diagrams/two-layers.en.svg" width="100%" alt="Two layers: the brain (index, maps, registries, decisions) on the left, the materials (sources/, 21 submodules) on the right, pointers going right and primary documents confirming facts going left; trust order from primary document to snapshots below">
</div>

The second memory of the ASRP holding (Advanced Scientific Research Projects) is a unified knowledge aggregator for the organization: research, courses, publications, patents, legal documents, website content, partnerships, and media mentions. One tree from which a human or an AI agent reads the holding's accumulated knowledge, while every source keeps its own privacy (materials are separate git repositories with their own access rights).

As of 2026-11-19: <!--n:entities-->181<!--/n--> entity pages (<!--n:ent_verified-->138<!--/n--> verified, <!--n:ent_draft-->36<!--/n--> draft, <!--n:ent_unverified-->7<!--/n--> external-unverified) across <!--n:clusters-->6<!--/n--> clusters, <!--n:dossiers-->37<!--/n--> dossiers, <!--n:registries-->11<!--/n--> `materials/` registries (<!--n:reg_curated-->8<!--/n--> curated + <!--n:reg_generated-->3<!--/n--> generated), <!--n:adrs-->4<!--/n--> ADRs, <!--n:submodules-->21<!--/n--> source submodules. Canon health, freshness, and open backlog are tracked in [`investigations/README.md`](investigations/README.md) — latest [readiness audit](investigations/2026-07-19-readiness-audit.md).

The repository is two-layered:

1. **"Brain"** (this superproject, edited continuously) — a curated navigation layer that fits entirely in an AI agent's context: cluster maps, identifier registries, glossary, memory policy, <!--n:entities-->181<!--/n--> entity pages (<!--n:seed_entities-->147<!--/n--> generated from the ontology graph, 1 hand-curated, the rest added from primary sources as drafts).
2. **"Materials"** (`sources/`, "cold storage") — <!--n:submodules-->21<!--/n--> git submodules: study repos, courses, website content, legal documents, press. Most are registered `update = none` — listed in `.gitmodules` but not cloned by default; an agent fetches a specific source on demand.
<!-- /excerpt -->

Full page: [Architecture](guide/ARCHITECTURE.md)

---

<!-- legacy-anchors --><a name="navigation--как-навигировать"></a>
## Navigation

<!-- excerpt NAVIGATION 0 -->
<div align="center">
<img src="guide/assets/diagrams/question-route.en.svg" width="100%" alt="Route of a question: question, then index.md, then a cluster MOC, then an entity page, a registry or a dossier, then the primary document in sources/. Dashed shortcut from index.md straight to a registry or a dossier">
</div>

**AI agent:** single entry point [`index.md`](index.md) (its first table routes question type → fact home → source; [`llms.txt`](llms.txt) is the short machine summary pointing to it) → cluster MOC in [`maps/clusters/`](maps/clusters/) → a specific entity page in [`maps/entities/`](maps/entities/). Facts (numbers, dates, IDs) come from the registries in [`materials/`](materials/). Overviews: [`maps/overview.md`](maps/overview.md) (what ASRP does), [`maps/publication-lineage.md`](maps/publication-lineage.md), [`maps/home.md`](maps/home.md) (secondary MOC-of-MOCs). Navigation protocol and conflict rules — in [`AGENTS.md`](AGENTS.md) / [`CLAUDE.md`](CLAUDE.md) and [`memory-policy.md`](memory-policy.md).

**Human:** same path — [`index.md`](index.md) for routing, or straight into the cluster of interest; curators/maintainers start at [`ONBOARDING.md`](ONBOARDING.md).

Facts and context live in different places. A fact (a number, a date, a DOI, a status) comes from a registry in `materials/`; relations and context come from the cluster MOC and then the entity page. An entity page is thinner than a registry: when they disagree the registry is right, and above it the primary document in `sources/`.
<!-- /excerpt -->

Full page: [Navigation](guide/NAVIGATION.md)

---

<!-- legacy-anchors --><a name="materials-layer-sources--слой-материалов-sources"></a>
## Materials layer

<!-- excerpt SOURCES 0 -->
<!--n:submodules-->21<!--/n--> entries in `.gitmodules`, grouped by topic (not by sensitivity — privacy is an attribute of the specific repository, not the folder):

| Group | Submodules | Content |
|---|---|---|
| [`ecosystem-map/`](sources/ecosystem-map) | <!--n:grp_ecosystem_map-->1<!--/n--> | Ecosystem graph (kumu), whitepaper, MONEY_FLOW, marketing map — the seed source; the only public, fully-cloned submodule (`update = checkout`) |
| [`knowledge/`](sources/knowledge) | <!--n:grp_knowledge-->6<!--/n--> | `media-documents/`, `arcanum12th-documents/` (editorial articles EN/RU), `presentations/` (decks), `brand/` (brand system), `books/` and `av-archive/` (stubs: README spec only) |
| [`courses-hub/`](sources/courses-hub) | <!--n:grp_courses_hub-->1<!--/n--> | Hub of 15 Arcanum12th school course repos (nested submodules, one pointer here) |
| [`research-hub/`](sources/research-hub) | <!--n:grp_research_hub-->1<!--/n--> | DOI publication registry, 14 study repos (`studies/`), PDF reports (`reports/`) |
| [`website-content/`](sources/website-content) | <!--n:grp_website_content-->4<!--/n--> | Extracted site content: `tech/`, `media/`, `arcanum12th/`; `science/` is a stub (content not extracted) |
| [`press/`](sources/press) | <!--n:grp_press-->1<!--/n--> | External media mentions (`press-mentions/`, `index.json`) + outreach log |
| [`partnerships-hub/`](sources/partnerships-hub) | <!--n:grp_partnerships_hub-->1<!--/n--> | B2B partnership repo-docs (Wirebee×2, Osnova — nested submodules) |
| [`commerce-hub/`](sources/commerce-hub) | <!--n:grp_commerce_hub-->1<!--/n--> | Commerce-cluster project documents (Body Food System, BFS) |
| [`legal/`](sources/legal) | <!--n:grp_legal-->5<!--/n--> | `contracts/asrp/` (🔒 contracts and deals — never copy counterparty PII), `corporate/` (corporate records), `patents-hub/` (patent portfolio), `grants/` (stub), `data-dumps/education-backup/` (🔒 DB dump with student PII — never quote) |

Total <!--n:grp_sum-->1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21<!--/n-->. Per-submodule rows (path · repository · contents · update mode · pinned SHA) — in the generated table [`index.md` § Источники](index.md).

Full list of paths/URLs — in `.gitmodules`. Two org repos are empty and not connected (`sub-contracts`, `patents-reverse-engineering`); the Kazpatent portfolio (7 repos) is a governance stub, see [Governance](guide/GOVERNANCE.md). `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — removed from `sources/` by owner decision (2026-07-09).
<!-- /excerpt -->

<!-- legacy-anchors --><a name="submodule-passport-standard--стандарт-паспорта-субмодуля"></a>
### Submodule passport standard

<!-- excerpt SOURCES 2 -->
Every submodule under `sources/` carries the same passport (checked by `scripts/lint.py` (g) when the submodule is initialized):

- **`metadata.yaml`** — common top-level keys: `id` (repo name) · `title` · `title_ru` · `organization` · `type` · `status` (`active|stub|planned|archived`) · `data_classification` (`PUBLIC|INTERNAL|RESTRICTED`) · `description` · `description_ru` · `language` · `memory_path` (mount point in asrp.memory) · `last_updated`. Repo-specific blocks may follow.
- **`README.md`** — right under the H1 a passport line (`<!-- asrp.memory:passport -->`): id · status · classification · mount path · link to `metadata.yaml`; `RESTRICTED` repos add a no-PII warning, stubs a stub banner. Target section order for full READMEs: QUICK NAVIGATION → OVERVIEW → registry/catalog → STRUCTURE → SECURITY → ASRP ECOSYSTEM → CONTACT → NAVIGATION INDEX.
- What each submodule contains is listed in [`index.md` § Источники](index.md). `asrp.contracts` ignores `*.md` by design, so its passport is `metadata.yaml` only.
<!-- /excerpt -->

Full page: [Sources](guide/SOURCES.md)

---

## Learning

<!-- excerpt LEARNING 0 -->
<div align="center">
<img src="guide/assets/diagrams/learning-loop.en.svg" width="100%" alt="Four lanes from sources/ to the brain: aliases through link-harvest into the evidence map; harvest records through apply-harvest into the relations ledger; article texts through gen-material-links into maps/articles; the GitHub API through gen-repositories into the repositories registry">
</div>

The memory learns in four lanes. Each one reads primary documents in `sources/`, passes through a script, and leaves a **generated file** that names its generator and is never edited by hand:

- **Aliases → evidence map.** [`materials/aliases.md`](materials/aliases.md) lists the names an entity goes by in the texts. `scripts/link-harvest.py` scans the sources for them and writes [`materials/evidence-map.md`](materials/evidence-map.md): entity → documents that mention it, plus candidate relations. Entity pages get a "Mentions in sources" block.
- **Harvest records → relations ledger.** Reading agents write finding records, <!--n:harvest_files-->21<!--/n--> JSON files in [`materials/harvest/`](materials/harvest/). `scripts/apply-harvest.py` turns them into [`materials/relations-ledger.md`](materials/relations-ledger.md): <!--n:relations-->1047<!--/n--> relations from <!--n:corpora-->21<!--/n--> corpora, each with `path:line`, plus <!--n:candidates-->144<!--/n--> candidates for new entities and <!--n:conflicts-->145<!--/n--> discrepancies between documents.
- **Repositories registry.** [`materials/repositories.md`](materials/repositories.md) lists all <!--n:repos-->262<!--/n--> repositories of the organisation from a GitHub API snapshot; <!--n:repos_linked-->134<!--/n--> are bound to an entity and <!--n:repos_mounted-->45<!--/n--> are mounted in `sources/`.
- **Material links.** `scripts/gen-material-links.py` writes [`maps/articles/`](maps/articles/README.md): <!--n:articles_total-->96<!--/n--> school and media articles with series and themes inside each project, and <!--n:links_total-->193<!--/n--> links from articles to courses, studies, patents and entities. Every cross-project link is checked against a verbatim quote from the article; <!--n:school_dropped-->0<!--/n--> were dropped for lack of a quote.

A relation in the ledger is what a document claims, not a verified fact: marketing texts and press speak of plans as done. Verifiable facts live in [`materials/identifiers.md`](materials/identifiers.md), the status of claims in [`materials/claims-ledger.md`](materials/claims-ledger.md). The ledger is `status: draft`.
<!-- /excerpt -->

Full page: [Learning](guide/LEARNING.md)

---

## Quality and eval

<!-- excerpt QUALITY 0 -->
<div align="center">
<img src="guide/assets/diagrams/eval-before-after.en.svg" width="100%" alt="Grouped bars of correct answers before and after: facts 99.1 to 99.1 percent, overview and projects 87.5 to 94.9, depth 95.8 to 95.8, all questions (52 before, 70 after) 96.8 to 97.1; false claims 0.0 to 0.0 percent; tool calls per question 6.70 to 6.60">
</div>

The goal of the navigability work: a new agent that is told only "go to asrp.memory" finds correct, source-backed context about ASRP on its own. It is measured on a golden set of <!--n:eval_questions-->70<!--/n--> questions, answered by a clean agent (`claude -p`, no memory and no history, read-only access to the repository).

| Group | Correct: before → after | False claims: before → after | Tool calls per question |
|---|---|---|---|
| Facts (<!--n:eval_questions_facts-->36<!--/n--> questions) | <!--n:eval_facts_before-->99.1<!--/n-->% → <!--n:eval_facts_after-->99.1<!--/n-->% | <!--n:eval_facts_false_before-->0.0<!--/n-->% → <!--n:eval_facts_false_after-->0.0<!--/n-->% | <!--n:eval_facts_calls_before-->6.85<!--/n--> → <!--n:eval_facts_calls_after-->6.58<!--/n--> |
| Overview and projects (<!--n:eval_questions_overview-->26<!--/n-->) | <!--n:eval_overview_before-->87.5<!--/n-->% → <!--n:eval_overview_after-->94.9<!--/n-->% | <!--n:eval_overview_false_before-->0.0<!--/n-->% → <!--n:eval_overview_false_after-->0.0<!--/n-->% | <!--n:eval_overview_calls_before-->5.29<!--/n--> → <!--n:eval_overview_calls_after-->6.44<!--/n--> |
| Depth: studies, patents, code (<!--n:eval_questions_depth-->8<!--/n-->) | <!--n:eval_depth_before-->95.8<!--/n-->% → <!--n:eval_depth_after-->95.8<!--/n-->% | <!--n:eval_depth_false_before-->0.0<!--/n-->% → <!--n:eval_depth_false_after-->0.0<!--/n-->% | <!--n:eval_depth_calls_before-->7.42<!--/n--> → <!--n:eval_depth_calls_after-->7.25<!--/n--> |
| **All <!--n:eval_questions-->70<!--/n--> questions** | **<!--n:eval_before_1-->96.8<!--/n-->% → <!--n:eval_after_1-->97.1<!--/n-->%** | **<!--n:eval_false_before-->0.0<!--/n-->% → <!--n:eval_false_after-->0.0<!--/n-->%** | **<!--n:eval_calls_before-->6.70<!--/n--> → <!--n:eval_calls_after-->6.60<!--/n-->** |

Main model of the measurement: Haiku, <!--n:eval_reps-->3<!--/n--> runs per question (<!--n:eval_runs-->210<!--/n--> runs); a cheap model is more sensitive to navigation.
<!-- /excerpt -->

Full page: [Quality](guide/QUALITY.md)

---

<!-- legacy-anchors --><a name="governance--open-questions--управление-и-открытые-вопросы"></a>
## Governance and open questions

<!-- excerpt GOVERNANCE 0 -->
Recorded as caveat-flags in [`materials/identifiers.md`](materials/identifiers.md) (§ CAVEAT-ФЛАГИ, items a–h) — they don't block the memory's operation. The table tracks the governance items and their current state; resolved rows are kept for history, the registry is the source of truth:

| # | Item | Detail | State |
|---|---|---|---|
| 1 | **UK entity DISSOLVED** | `Companies House 11022831` — DISSOLVED (2019); the earlier internal "reinstatement" data was refuted by a direct registry check | ✅ Resolved 2026-07-14 — caveat (a) |
| 2 | **IP under personal accounts** | 7 patent repos (`denisbanchenko`) + 3 of 4 US Copyright registrations are not on the org — single point of failure for the core IP portfolio | 🔴 Open, owner decision — caveat (b) |
| 3 | **`SUBMODULE_PAT` not configured** | Without it `bump-submodules.yml` can't update private-submodule pointers (workflow no-ops safely) | 🔴 Open — not a registry caveat; secret state is not checkable from the repo, see [`.github/workflows/README.md`](.github/workflows/README.md) |
| 4 | **Inspira-X + Body Food patents pending** | Absent from the Kazpatent cabinet — owner-ruling: they exist in another patent account, materials pending | ⚖️ Ruled 2026-07-15, ⏳ materials pending — caveat (h) |
<!-- /excerpt -->

Full page: [Governance](guide/GOVERNANCE.md) — the other caveats and the <!--n:owner_decisions-->14<!--/n--> open decisions of the owner.

---

<!-- legacy-anchors --><a name="structure--структура"></a>
## Structure

<!-- excerpt STRUCTURE 0 -->
The tree below is generated by `tools/build_facts.py` from the files git knows about and from the computed facts: a path that does not exist, or a top-level entry missing from the list, stops the build.

<!-- tree -->
```
asrp.memory/
├── README.md                     # front page (English)
├── README.ru.md                  # front page (Russian)
├── guide/                        # detail pages X.md + X.ru.md; assets/ = generated SVG
├── ONBOARDING.md                 # front door for curators/maintainers
├── AGENTS.md                     # frontmatter schema + Ingest/Query/Lint processes; navigation protocol
├── CLAUDE.md                     # navigation protocol (inherits AGENTS.md)
├── memory-policy.md              # what belongs / is forbidden, sensitivity, Conflict Rule, Trust Order
├── _taxonomy.md                  # closed vocabulary: 16 entity types
├── log.md                        # append-only change journal
├── index.md                      # GENERATED entry point (frontmatter + .gitmodules); do not edit by hand
├── llms.txt                      # GENERATED short machine summary, do not edit by hand
├── ECOSYSTEM_GRAPH_SEED.md       # ontology seed (147 entities / 256 edges), source for maps/entities/
├── decisions/                    # ADR, architectural decisions (ADR-0001..0004)
├── materials/                    # registries, the home of facts (keyed by external IDs)
│   ├── identifiers.md            # legal entities, patents, copyrights, DOIs + caveat flags (a–h)
│   ├── chronology.md             # dates and chronology
│   ├── glossary.md               # terms and named methods
│   ├── channels.md               # social channels
│   ├── partnerships-registry.md  # partners
│   ├── claims-ledger.md          # what ASRP claims vs what is verified
│   ├── open-questions.md         # open questions inside the study repos + owner decision queue
│   ├── aliases.md                # entity aliases (input for link-harvest.py)
│   ├── evidence-map.md           # GENERATED: entity → source documents (scripts/link-harvest.py)
│   ├── relations-ledger.md       # GENERATED: sourced relations (scripts/apply-harvest.py)
│   ├── repositories.md           # GENERATED: organisation repositories ↔ entities (scripts/gen-repositories.py)
│   ├── harvest/                  # harvest finding-records (BRIEF.md + 21 corpus *.json)
│   └── presentations/            # decks kept in the brain (gfs-founder-catalyst-2026/)
├── maps/                         # navigation layer
│   ├── overview.md               # what ASRP does, how the ecosystem works
│   ├── publication-lineage.md    # what each paper adds, which product it feeds
│   ├── home.md                   # secondary MOC-of-MOCs
│   ├── clusters/                 # 6 cluster maps (rnd/media/commerce/consciousness/science/education)
│   ├── entities/                 # 181 entity pages (147 seed-generated + 1 hand-curated + drafts from sources)
│   ├── studies/                  # 15 study dossiers
│   ├── stories/                  # meaning-layer stories (one per study) + README
│   ├── threads/                  # cross-project meaning threads + README
│   ├── company-overview.md       # company picture on one page
│   ├── patents/                  # 7 patent-family dossiers
│   ├── courses/                  # 15 course dossiers
│   ├── articles/                 # material links: school and media articles
│   └── hub-drafts/               # 4 ecosystem-relations drafts for study hubs + README.md
├── investigations/               # process snapshots — map→adversarial-verify, NOT canon; status of every file: investigations/README.md
├── docs/                         # historical project brief (README.md + 01..10), NOT canon
├── scripts/                      # 14 scripts (all *.py): gen-index · gen-llms · gen-entities · gen-repositories · gen-material-links · lint · verify-freshness · link-harvest · apply-harvest · bump-submodules · coverage-manifest · submodule_walk
├── .github/workflows/            # CI: regen, lint, bump-submodules, freshness (+ README.md)
├── .eval/                        # navigation eval: golden.json, run_eval.py, results/
├── graph/                        # GENERATED interactive graph of the memory (open index.html from disk; README.md); private, never deployed
├── tools/                        # showcase tooling: facts, visuals, excerpts, no-loss check, graph builder; ci/verify.yml
├── tests/                        # regression gate for the showcase (python3 -m unittest discover -s tests)
├── archive/                      # the previous README, kept verbatim
└── sources/                      # materials layer, 21 submodules, see index.md § Источники
```
<!-- /tree -->

Verified against the tree 2026-11-19.
<!-- /excerpt -->

Full page: [Structure](guide/STRUCTURE.md)

---

<!-- legacy-anchors --><a name="security--sensitivity--безопасность-и-чувствительность"></a>
## Security

<!-- excerpt SECURITY 0 -->
This repo uses its own 3-tier sensitivity model ([`memory-policy.md`](memory-policy.md)), not a generic public/internal split:

| Level | Meaning |
|---|---|
| 🟢 **Public fact** | Verified fact from a live source, external ID, or public site — no PII |
| 🟡 **`sensitivity: internal`** | Own verified-but-sensitive business facts — draft deal terms, pipeline forecasts, unconfirmed revenue claims. Never counterparty/personal PII (names, IIN, bank details) even when the deal fact itself is recorded |
| ⛔ **Forbidden** | Secrets/tokens/credentials, student PII (EEG/genetics/GSR/dream diaries), unpublished pending-IP oncology observations — never in git, ever |

Repository visibility is **Private** at the GitHub level, and — per standing decision — **this brain never publishes**, regardless of GitHub visibility settings. A future public-facing surface, if it ever appears, would be a separate, purpose-built repository over already-public sibling repos, never a clone or mirror of this one.
<!-- /excerpt -->

Full page: [Security](guide/SECURITY.md)

---

<!-- legacy-anchors --><a name="maintenance--обслуживание"></a>
## Maintenance

<!-- excerpt MAINTENANCE 0 -->
Preflight — read `index.md` and the relevant section. After meaningful work, update the smallest relevant file (entity / registry / `log.md`); don't write memory for transient changes. Full process — in `memory-policy.md` (Write Pattern, After-Work Update Prompt).

Three processes are defined in [`AGENTS.md`](AGENTS.md):

- **Ingest.** New knowledge: pick its `type` and `cluster`, write or update the smallest relevant file (an entity page or a `materials/` registry), key it by an external ID, add at least one wikilink to a MOC (no orphans), append a line to [`log.md`](log.md). Mechanics: a finding record, then its home, then a canon-ready patch approved by the owner (`investigations/2026-07-14-m1-cheap-ingest-design.md`).
- **Query.** A question goes to `index.md`, then the cluster map, then the entity page; bulk content through the source stub (see [Navigation](guide/NAVIGATION.md)).
- **Lint.** Frontmatter valid against the schema, `type` from the vocabulary, no broken wikilinks or orphans, registries keyed by external IDs, EN/RU pairs not diverged by `updated` (see [Quality](guide/QUALITY.md)).

Long-lived conclusions are committed to `log.md` or `decisions/`. Secrets and student PII — never (see [Security](guide/SECURITY.md)).
<!-- /excerpt -->

Full page: [Maintenance](guide/MAINTENANCE.md)

---

<!-- legacy-anchors --><a name="asrp-ecosystem--экосистема-asrp"></a>
## ASRP Ecosystem

<!-- excerpt ECOSYSTEM 0 -->
Part of the Advanced Scientific Research Projects (ASRP) Ecosystem. Organization: Advanced Scientific Research Projects (ASRP).

| Repository | Role |
|---|---|
| [AdvancedScientificResearchProjects](https://github.com/AdvancedScientificResearchProjects) | ASRP GitHub organization |
| [`asrp.tech`](https://asrp.tech) | Public site — portfolio, patrons, transparency |
| [`asrp.brand`](https://github.com/AdvancedScientificResearchProjects/asrp.brand) | Brand system — logo, colors, tokens (accent `#7B6AE0`) |
| [`asrp.docs-templates`](https://github.com/AdvancedScientificResearchProjects/asrp.docs-templates) | Document letterhead (LaTeX) + CV pipeline |
| [`ASRP_Track_Hub_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Track_Hub_Template) / [`ASRP_Single_Study_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Single_Study_Template) / [`ASRP_Portfolio_Template`](https://github.com/AdvancedScientificResearchProjects/ASRP_Portfolio_Template) | House README/repo standard the pages of this repository follow |
| `asrp.press` · `asrp.media-documents` · `arcanum12th-documents` · `asrp.corporate-records` · `asrp.research-hub` | Sibling repos standardized under the same house style (Phase-1, 2026-07-17) |
| [`denisbanchenko/Kazpatent_*`](https://github.com/denisbanchenko?tab=repositories&q=Kazpatent) | Patent repositories (IP basis) |

All <!--n:repos-->262<!--/n--> repositories of the organisation, with the entity each belongs to and its mount path in `sources/`, are in [`materials/repositories.md`](materials/repositories.md).
<!-- /excerpt -->

Full page: [ASRP Ecosystem](guide/ECOSYSTEM.md)

---

<!-- legacy-anchors --><a name="contact--контакты"></a>
## Contact

| Field | Value |
|---|---|
| **Organization** | Advanced Scientific Research Projects LLP (ТОО «Перспективные Научно-Исследовательские Разработки») |
| **Country** | Republic of Kazakhstan |
| **Website** | [asrp.tech](https://asrp.tech) |
| **Email** | [info@asrp.tech](mailto:info@asrp.tech) |
| **Registered legal address (KZ entity)** | Kyzylorda Oblast, Baikonur, Republic of Kazakhstan |

---

<!-- legacy-anchors --><a name="disclaimer--отказ-от-ответственности"></a>
## Disclaimer

This repository is an internal working canon, not a finished publication. It carries explicit caveat-flags, unverified claims marked as such (`external-unverified`, `founder-disclosed`), and open governance questions by design — the goal is an honest, self-correcting memory, not a polished façade. Content is provisional and subject to change as the underlying sources change (Conflict Rule: canon defers to the live source, then updates itself).

---

Last Updated: 2026-11-19

Status: Living canon, steady-state maintenance (harvest exhausted 2026-07-15; MVP pass 2026-07-19)

---

**ASRP RESEARCH STANDARD v2.1**

---

<!-- legacy-anchors --><a name="navigation-index--навигационный-индекс"></a>
## Navigation index

[Architecture](#architecture) · [Navigation](#navigation) · [Materials layer](#materials-layer) · [Learning](#learning) · [Quality](#quality-and-eval) · [Governance](#governance-and-open-questions) · [Structure](#structure) · [Security](#security) · [Maintenance](#maintenance) · [ASRP Ecosystem](#asrp-ecosystem) · [Contact](#contact)

Language: [EN](README.md) · [RU](README.ru.md)
