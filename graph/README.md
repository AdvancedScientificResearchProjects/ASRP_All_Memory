# graph/: template and libraries of the public link viewer

`viewer_template.html` + `libs/` are the inputs of `docs/graph/memory-map.html`, which `tools/build_public.py` builds
from the **public JSON export only** (`docs/data/memory.json`: neurons with at least one public fact and the patent applications, curated links,
suggested links; positions from the same seeded layout as the static `docs/assets/visuals/link-map.*.svg`).
The viewer loads `libs/cytoscape.min.js` by a relative path: open it from a clone, no network and no CDN.
Colours come from the theme tokens (`tools/theme/asrp-dark.json`) as CSS variables; the template holds no colour value.

`libs/`: Cytoscape.js and the Bilkent layout extensions, MIT (see `NOTICE`). The earlier all-activity builder read
closed sibling repositories; it is kept in the closed module, not here (ADR-0009).

Rebuild and check: `python3 tools/build_public.py` · `python3 tools/build_public.py --check`.
