**English | [Русский](README.ru.md)**

[← asrp.memory](../README.md)

# Memory graph

An interactive graph of the memory: entity pages, dossiers, cluster maps and, as a separate layer, the school and media articles. Every node and every edge is derived from files in this repository; nothing is typed in by hand.

**Private, local file only.** Open `graph/index.html` in a browser from disk (the data is inlined, no server needed). This brain never publishes: the graph is not deployed anywhere and must not be.

## What is shown

| Layer | Source |
|---|---|
| nodes: entities | `maps/entities/*.md` (title, title_ru, type, cluster, status from frontmatter) |
| nodes: dossiers | `maps/studies/`, `maps/patents/`, `maps/courses/` (diamonds) |
| nodes: clusters | `maps/clusters/*.md` (hexagons, shown only with cluster-membership edges) |
| nodes: articles | `materials/harvest/material-links-*.json` (hidden by default, button **Articles**) |
| edges: curated | frontmatter `related` and body `[[wikilinks]]` of entity and dossier pages |
| edges: harvested | `materials/relations-ledger.md` section «Связи», rows where both sides are existing pages |
| edges: material | article → course / study / patent / entity, with relation and verbatim quote |

Each edge keeps its provenance (file, `path:line`, quote where there is one). Click a node: title in both languages, type, cluster, status (`draft` nodes have a dashed amber ring, `external-unverified` a dotted red one), the path of its memory page and the list of its edges with provenance. Filters: edge kind, node type, cluster, status; search; PNG export; EN/RU switch; light/dark theme.

Relations-ledger rows whose far side is free text (a role, a dollar figure) are not edges and are not drawn; they stay in the ledger.

## Rebuild

```
python3 tools/build_graph.py
```

Stdlib only; writes `graph/memory_graph.json` and `graph/index.html` from the viewer template `tools/graph_viewer.html`, and prints node and edge counts. Rebuild after any change to `maps/` or `materials/`. The libraries in `graph/libs/` (cytoscape, fcose) are vendored.
