**English | [Русский](NAVIGATION.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Navigation: how to find a fact

</div>

## From a question to a fact

<div align="center">
<img src="assets/diagrams/question-route.en.svg" width="100%" alt="Route of a question: question, then index.md, then a cluster MOC, then an entity page, a registry or a dossier, then the primary document in sources/. Dashed shortcut from index.md straight to a registry or a dossier">
</div>

**AI agent:** single entry point [`index.md`](../index.md) (its first table routes question type → fact home → source; [`llms.txt`](../llms.txt) is the short machine summary pointing to it) → cluster MOC in [`maps/clusters/`](../maps/clusters/) → a specific entity page in [`maps/entities/`](../maps/entities/). Facts (numbers, dates, IDs) come from the registries in [`materials/`](../materials/). Overviews: [`maps/overview.md`](../maps/overview.md) (what ASRP does), [`maps/publication-lineage.md`](../maps/publication-lineage.md), [`maps/home.md`](../maps/home.md) (secondary MOC-of-MOCs). Navigation protocol and conflict rules — in [`AGENTS.md`](../AGENTS.md) / [`CLAUDE.md`](../CLAUDE.md) and [`memory-policy.md`](../memory-policy.md).

**Human:** same path — [`index.md`](../index.md) for routing, or straight into the cluster of interest; curators/maintainers start at [`ONBOARDING.md`](../ONBOARDING.md).

Facts and context live in different places. A fact (a number, a date, a DOI, a status) comes from a registry in `materials/`; relations and context come from the cluster MOC and then the entity page. An entity page is thinner than a registry: when they disagree the registry is right, and above it the primary document in `sources/`.

## The protocol for an AI agent

The protocol is written in [`CLAUDE.md`](../CLAUDE.md), which inherits [`AGENTS.md`](../AGENTS.md). In short:

1. For any knowledge question read [`index.md`](../index.md) first; do not grep the tree blind.
2. Take facts from the `materials/` registries and context from `maps/clusters/<cluster>.md`, then `maps/entities/<slug>.md`.
3. For bulk content read the source stub in the index. The `sources/<x>` folder may be empty: an empty folder is not an absence of content (see below).
4. Inside a source use Grep and Glob; for Russian use stem-truncated patterns plus English variants.
5. A broad question spanning several domains is split by cluster and researched by separate read-only subagents when the tool can do it, otherwise sequentially over the cluster maps.
6. In the answer name the source files; `investigations/` and `docs/` are snapshots, not canon.

## Registries, dossiers and maps

| Where | What you find | Count |
|---|---|---|
| [`materials/identifiers.md`](../materials/identifiers.md) | legal entities, patents, copyrights, DOIs, caveat flags | 1 of <!--n:registries-->10<!--/n--> registries |
| [`materials/claims-ledger.md`](../materials/claims-ledger.md) | what ASRP claims about itself, and how far each claim is backed | registry |
| [`materials/relations-ledger.md`](../materials/relations-ledger.md) | relations A → B with the document line that states them | <!--n:relations-->1046<!--/n--> relations |
| [`materials/repositories.md`](../materials/repositories.md) | repository of the organisation → entity → path in `sources/` | <!--n:repos-->262<!--/n--> repositories |
| `maps/studies/` | study dossiers from the primary documents | <!--n:studies-->15<!--/n--> |
| `maps/patents/` | patent-family dossiers from the application texts | <!--n:patents-->7<!--/n--> |
| `maps/courses/` | course dossiers | <!--n:courses-->15<!--/n--> |
| [`maps/articles/`](../maps/articles/README.md) | school and media articles by project: series, themes, links to courses, studies, patents, entities | <!--n:articles_total-->96<!--/n--> articles |

## An empty folder in `sources/` is not an empty source

Most submodules are registered with `update = none`, so a fresh clone leaves their folders empty. Check and fetch one on demand:

```
git submodule status
git submodule update --init --checkout --depth 1 sources/<x>
```

The `--checkout` flag is mandatory: without it submodules with `update = none` (almost all of `sources/`) are silently skipped with exit 0, and you get neither content nor an error. Restricted sources (contracts, the student-data dump) carry a lock mark in the index: never copy personal data out of them, see [Security](SECURITY.md).
