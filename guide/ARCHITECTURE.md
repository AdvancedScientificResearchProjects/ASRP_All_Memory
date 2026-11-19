**English | [Русский](ARCHITECTURE.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Architecture: the brain and the materials

</div>

## Two layers in one tree

<div align="center">
<img src="assets/diagrams/two-layers.en.svg" width="100%" alt="Two layers: the brain (index, maps, registries, decisions) on the left, the materials (sources/, 21 submodules) on the right, pointers going right and primary documents confirming facts going left; trust order from primary document to snapshots below">
</div>

The second memory of the ASRP holding (Advanced Scientific Research Projects) is a unified knowledge aggregator for the organization: research, courses, publications, patents, legal documents, website content, partnerships, and media mentions. One tree from which a human or an AI agent reads the holding's accumulated knowledge, while every source keeps its own privacy (materials are separate git repositories with their own access rights).

As of 2026-11-19: <!--n:entities-->181<!--/n--> entity pages (<!--n:ent_verified-->138<!--/n--> verified, <!--n:ent_draft-->36<!--/n--> draft, <!--n:ent_unverified-->7<!--/n--> external-unverified) across <!--n:clusters-->6<!--/n--> clusters, <!--n:dossiers-->37<!--/n--> dossiers, <!--n:registries-->10<!--/n--> `materials/` registries (<!--n:reg_curated-->7<!--/n--> curated + <!--n:reg_generated-->3<!--/n--> generated), <!--n:adrs-->4<!--/n--> ADRs, <!--n:submodules-->21<!--/n--> source submodules. Canon health, freshness, and open backlog are tracked in [`investigations/README.md`](../investigations/README.md) — latest [readiness audit](../investigations/2026-07-19-readiness-audit.md).

The repository is two-layered:

1. **"Brain"** (this superproject, edited continuously) — a curated navigation layer that fits entirely in an AI agent's context: cluster maps, identifier registries, glossary, memory policy, <!--n:entities-->181<!--/n--> entity pages (<!--n:seed_entities-->147<!--/n--> generated from the ontology graph, 1 hand-curated, the rest added from primary sources as drafts).
2. **"Materials"** (`sources/`, "cold storage") — <!--n:submodules-->21<!--/n--> git submodules: study repos, courses, website content, legal documents, press. Most are registered `update = none` — listed in `.gitmodules` but not cloned by default; an agent fetches a specific source on demand.

## The brain

The brain is the only part edited continuously, and the only part that has to fit in an agent's context. It holds:

| Part | What it is | Count |
|---|---|---|
| [`index.md`](../index.md) · [`llms.txt`](../llms.txt) | generated entry points (from frontmatter and `.gitmodules`); never edited by hand | 2 files |
| [`maps/clusters/`](../maps/clusters/) | one map of content (MOC) per cluster: education, science, media, rnd, consciousness, commerce | <!--n:clusters-->6<!--/n--> |
| [`maps/entities/`](../maps/entities/) | one page per entity: project, person, patent, publication, legal entity and so on (closed vocabulary of 16 types, see [`_taxonomy.md`](../_taxonomy.md)) | <!--n:entities-->181<!--/n--> |
| `maps/studies/` · `maps/patents/` · `maps/courses/` | dossiers written from the primary documents | <!--n:studies-->15<!--/n--> · <!--n:patents-->7<!--/n--> · <!--n:courses-->15<!--/n--> |
| [`materials/`](../materials/) | registries: the home of facts, keyed by external IDs (DOI, patent number, registry number) | <!--n:registries-->10<!--/n--> |
| [`decisions/`](../decisions/) | architectural decision records | <!--n:adrs-->4<!--/n--> ADRs |

The cluster maps carry the entity counts <!--n:ent_education-->7<!--/n--> (education), <!--n:ent_science-->17<!--/n--> (science), <!--n:ent_media-->24<!--/n--> (media), <!--n:ent_rnd-->53<!--/n--> (R&D / deep tech), <!--n:ent_consciousness-->16<!--/n--> (consciousness technology) and <!--n:ent_commerce-->23<!--/n--> (commerce). Some entity pages (people, legal entities, accreditations) belong to no cluster and are reached from the "by type" cut of `index.md`.

## The materials

`sources/` holds <!--n:submodules-->21<!--/n--> git submodules in <!--n:groups-->9<!--/n--> topic groups. <!--n:sub_none-->20<!--/n--> of them are registered with `update = none`: the pointer (path and pinned SHA) is in git, the bytes are not cloned until an agent asks. Only `ecosystem-map` (public, the seed source) is `update = checkout`. Privacy is an attribute of the specific repository, not of the folder. The groups and the per-source passport standard are described in [Sources](SOURCES.md).

## Trust order and the Conflict Rule

The memory is not canonical. When memory conflicts with code, contracts, the site or a registry, check the canon first, then update the memory. Trust order, highest first: a live source (repository, site, registry) > active docs > ADR > work-log and investigations > archive. For answering questions the same order reads: the primary document in `sources/` > the registry in `materials/` > the cluster MOC > the entity page > `investigations/` and `docs/` (snapshots, not canon). Registries are keyed by external IDs (DOI, patent number, UUID), not by internal READMEs, because those READMEs have been wrong before. The full rule set is in [`memory-policy.md`](../memory-policy.md) and [`AGENTS.md`](../AGENTS.md).
