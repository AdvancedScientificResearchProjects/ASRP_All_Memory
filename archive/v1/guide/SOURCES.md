**English | [Русский](SOURCES.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Sources: the materials layer (`sources/`)

</div>

## The materials layer

<!--n:submodules-->21<!--/n--> entries in `.gitmodules`, grouped by topic (not by sensitivity — privacy is an attribute of the specific repository, not the folder):

| Group | Submodules | Content |
|---|---|---|
| [`ecosystem-map/`](../sources/ecosystem-map) | <!--n:grp_ecosystem_map-->1<!--/n--> | Ecosystem graph (kumu), whitepaper, MONEY_FLOW, marketing map — the seed source; the only public, fully-cloned submodule (`update = checkout`) |
| [`knowledge/`](../sources/knowledge) | <!--n:grp_knowledge-->6<!--/n--> | `media-documents/`, `arcanum12th-documents/` (editorial articles EN/RU), `presentations/` (decks), `brand/` (brand system), `books/` and `av-archive/` (stubs: README spec only) |
| [`courses-hub/`](../sources/courses-hub) | <!--n:grp_courses_hub-->1<!--/n--> | Hub of 15 Arcanum12th school course repos (nested submodules, one pointer here) |
| [`research-hub/`](../sources/research-hub) | <!--n:grp_research_hub-->1<!--/n--> | DOI publication registry, 14 study repos (`studies/`), PDF reports (`reports/`) |
| [`website-content/`](../sources/website-content) | <!--n:grp_website_content-->4<!--/n--> | Extracted site content: `tech/`, `media/`, `arcanum12th/`; `science/` is a stub (content not extracted) |
| [`press/`](../sources/press) | <!--n:grp_press-->1<!--/n--> | External media mentions (`press-mentions/`, `index.json`) + outreach log |
| [`partnerships-hub/`](../sources/partnerships-hub) | <!--n:grp_partnerships_hub-->1<!--/n--> | B2B partnership repo-docs (Wirebee×2, Osnova — nested submodules) |
| [`commerce-hub/`](../sources/commerce-hub) | <!--n:grp_commerce_hub-->1<!--/n--> | Commerce-cluster project documents (Body Food System, BFS) |
| [`legal/`](../sources/legal) | <!--n:grp_legal-->5<!--/n--> | `contracts/asrp/` (🔒 contracts and deals — never copy counterparty PII), `corporate/` (corporate records), `patents-hub/` (patent portfolio), `grants/` (stub), `data-dumps/education-backup/` (🔒 DB dump with student PII — never quote) |

Total <!--n:grp_sum-->1 + 6 + 1 + 1 + 4 + 1 + 1 + 1 + 5 = 21<!--/n-->. Per-submodule rows (path · repository · contents · update mode · pinned SHA) — in the generated table [`index.md` § Источники](../index.md).

Full list of paths/URLs — in `.gitmodules`. Two org repos are empty and not connected (`sub-contracts`, `patents-reverse-engineering`); the Kazpatent portfolio (7 repos) is a governance stub, see [Governance](GOVERNANCE.md). `banchenko-workspace` (Obsidian vault), `courses/tarot-reference`+`_catalog` — removed from `sources/` by owner decision (2026-07-09).

## Update modes

Of the <!--n:submodules-->21<!--/n--> submodules, <!--n:sub_none-->20<!--/n--> are registered with `update = none` (listed, pinned, not cloned) and <!--n:sub_checkout-->1<!--/n--> with `update = checkout` (`ecosystem-map/`). To work with one source, initialise it: `git submodule update --init --checkout --depth 1 sources/<x>`. Without `--checkout` the `update = none` submodules are skipped silently. The weekly workflow `bump-submodules.yml` moves the pinned pointers; it needs the `SUBMODULE_PAT` secret and does nothing safely without it (see [Governance](GOVERNANCE.md)).

## Submodule passport standard

Every submodule under `sources/` carries the same passport (checked by `scripts/lint.py` (g) when the submodule is initialized):

- **`metadata.yaml`** — common top-level keys: `id` (repo name) · `title` · `title_ru` · `organization` · `type` · `status` (`active|stub|planned|archived`) · `data_classification` (`PUBLIC|INTERNAL|RESTRICTED`) · `description` · `description_ru` · `language` · `memory_path` (mount point in asrp.memory) · `last_updated`. Repo-specific blocks may follow.
- **`README.md`** — right under the H1 a passport line (`<!-- asrp.memory:passport -->`): id · status · classification · mount path · link to `metadata.yaml`; `RESTRICTED` repos add a no-PII warning, stubs a stub banner. Target section order for full READMEs: QUICK NAVIGATION → OVERVIEW → registry/catalog → STRUCTURE → SECURITY → ASRP ECOSYSTEM → CONTACT → NAVIGATION INDEX.
- What each submodule contains is listed in [`index.md` § Источники](../index.md). `asrp.contracts` ignores `*.md` by design, so its passport is `metadata.yaml` only.
