# graph/: one graph of all ASRP activity

Open `asrp-activity.html` by double-click. It is one file with the data and the Cytoscape libraries inlined, so it
needs no web server and no internet.

## Rebuild

```
python3 graph/build_activity_graph.py          # writes asrp-activity_kumu.json and asrp-activity.html
python3 graph/build_activity_graph.py --check  # same, exit 1 if an edge is dangling or a node has no style
```

Standard library only. The builder finds the sibling repositories by walking up to the folder that holds
`asrp.memory` and `ASRP_Crowdfunding_Research` (set `ASRP_PROJECTS` to override). A rerun picks up whatever is there:
new neurons, links, facts and pages in this memory, new nodes in the study graphs, new campaign folders. Mapping rules,
topics, campaign links and the personal-data list are constants at the top of the builder.

Files: `build_activity_graph.py` (builder), `viewer_template.html` (viewer; the builder inlines `libs/*.js` and
the data into it), `libs/` (cytoscape 3, layout-base, cose-base, fcose, cose-bilkent; MIT, copied from
`Banchenko_Dream_Research_Study/graph/libs/`), `asrp-activity_kumu.json` (Kumu blueprint: `elements`,
`connections`, plus `meta` with counts, clusters, invariants).

## What is in it

| Input | Read from | Becomes |
|---|---|---|
| Neurons | `brain/entities.yaml` | one node each; fact count and fact statuses from `brain/facts/<id>.yaml`; story page from `pages/` |
| Strong / weak links | `brain/links/strong.yaml`, `weak.yaml` | edges; weak ones are dashed and labelled "hypothesis" |
| Study graphs | `<study repo>/graph/*_kumu.json` for DAAT, dreams, yeast, GFS, Inspira-X, UAP (base + uncommitted `uap_references_kumu.json`); other `sources/research-hub/studies/*/graph/*_kumu.json` (asrp-drift, hyperbolic-platform) | nodes and edges; ids mapped onto neurons by `memory_id`, by a fixed alias table, by same id, then by name or alias from `entities.yaml` (unique match only) |
| Campaigns | `ASRP_Crowdfunding_Research/campaigns/*/README.md` | one node per folder; status from `owner/SUBMISSION-BOARD.ru.md` (20 Nov 2026) |

Each node has a `layer` (memory, study, source, claim, campaign, media, school, device, person-role) and a `topic`
(UAP, dreams, crystals and field, forecasting, breathing, art, business, school and media, other). Colour = topic,
shape = layer. Claims are filled by verdict (matches / overstated / misreported / unsupported / unchecked); sources
with a verdict get a ring in that colour. The viewer opens in overview: topic hubs, directions, eras, studies and
campaigns, with every other node folded into a group per (study or topic) × layer that shows its count. Click a
group to open it; filters by layer and topic; search over all nodes (click a hit to reveal it); EN/RU toggle; side
panel with description, source path, memory page, fact count, status, verdict and connections. `#all` at the end
of the file URL opens everything (thousands of nodes, takes a few seconds).

### Counts (build of 21 Nov 2026)

2238 nodes, 5650 edges, 60 groups; 1511 memory facts counted. Dangling edges 0; orphans 63; nodes without style 0.

| layer \ topic | UAP | dreams | crystals and field | forecasting | breathing | art | business | school and media | other | total |
|---|---|---|---|---|---|---|---|---|---|---|
| memory | 213 | 20 | 48 | 34 | 10 | 9 | 57 | 25 | 19 | 435 |
| study | 15 | 7 | 27 | 8 | 4 | 0 | 0 | 0 | 1 | 62 |
| source | 175 | 123 | 775 | 94 | 74 | 0 | 3 | 5 | 7 | 1256 |
| claim | 138 | 32 | 49 | 31 | 36 | 0 | 0 | 0 | 0 | 286 |
| campaign | 1 | 4 | 3 | 1 | 1 | 2 | 0 | 5 | 1 | 18 |
| media | 2 | 4 | 1 | 0 | 0 | 3 | 2 | 30 | 1 | 43 |
| school | 1 | 6 | 0 | 1 | 1 | 0 | 0 | 21 | 0 | 30 |
| device | 1 | 0 | 3 | 0 | 4 | 0 | 0 | 0 | 1 | 9 |
| person-role | 62 | 11 | 13 | 6 | 2 | 0 | 0 | 0 | 5 | 99 |
| total | 608 | 207 | 919 | 175 | 132 | 14 | 62 | 86 | 35 | 2238 |

Edges by origin: study graphs 4689, memory weak 594, memory strong 280, derived 63 (topic hubs, study roots, id-prefix
parents), campaign 24. Edges by layer of the start node: source 2422, memory 1129, study 1064, person-role 416, claim
378, school 102, campaign 75, media 36, device 28. By topic of the start node: crystals and field 2770, UAP 1209,
forecasting 459, dreams 442, breathing 281, business 165, school and media 151, other 116, art 57.

Verdicts: on sources 71 matches, 23 overstated, 36 misreported, 98 unchecked; on claim nodes 6 matches, 1 misreported,
4 unsupported, 25 unchecked, 250 without a verdict (study facts and hypotheses; shown grey).

## Personal data

Private individuals are replaced by role nodes and their names are scrubbed (with Russian case endings) from labels,
descriptions, edge notes, source paths and urls of the same study graph; ids that spell a withheld name are renamed
`<prefix>-withheld-<hash>`. The builder stores only hashes of the original ids (`WITHHELD`), never names. Withheld
this build: 13 nodes of `ASRP_UAP_Reverse_Engineering_Study/graph/uap_kumu.json` (3 ECP session participants, 1 test
subject of a 2001 trial, 8 press cases of missing or dead private employees, 1 navy-site engineer) and 1 neuron of
`brain/entities.yaml` (a private contact named by first name). The list of paths and hashes is in
`meta.personal_data_withheld`. Published authors, team members and public figures stay.

## Known gaps

- Memory facts are counts on nodes, not nodes. The claims in the graph are the study graphs' facts, claims and
  hypotheses; the 60 overstated / misreported cases of the 20 Nov digests appear as verdict rings on source nodes.
- 63 memory neurons have no link at all (orphans), mostly media channels, press items, outreach and some references;
  they sit in their topic group. The media interview works are tied to `asrp-media` only by id prefix (derived edge).
- Studies without a graph (plasma, agriculture, plants, fish caviar, chocolate N-of-1) are only memory neurons.
- Not read: films (`generation/films/films.json`), the corpus digests and dream dossiers of 20 Nov, courses-hub,
  press and website mirrors; they enter only as far as their facts are already neurons in this memory. Dossiers and
  media facts added on other branches on 21 Nov enter after they are merged and the builder is rerun.
- Topic tags come from keyword rules, the neuron's direction, the study a node comes from, then neighbours; some are
  arguable. Campaign → neuron links are a hand table (`CAMPAIGNS`). Name matching merges only unique exact names, so
  some duplicates remain (for example a study's method node and the memory idea of the same method).
- Campaign status quotes the board's Russian blocker text as is. The UAP references layer is read from the study
  repository's working tree (uncommitted branch `agent/references-graph-2026-11-20`).
