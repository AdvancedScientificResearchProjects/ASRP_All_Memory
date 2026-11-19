**English | [Русский](MAINTENANCE.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Maintenance: how the memory is kept healthy

</div>

## The write ritual

Preflight — read `index.md` and the relevant section. After meaningful work, update the smallest relevant file (entity / registry / `log.md`); don't write memory for transient changes. Full process — in `memory-policy.md` (Write Pattern, After-Work Update Prompt).

Three processes are defined in [`AGENTS.md`](../AGENTS.md):

- **Ingest.** New knowledge: pick its `type` and `cluster`, write or update the smallest relevant file (an entity page or a `materials/` registry), key it by an external ID, add at least one wikilink to a MOC (no orphans), append a line to [`log.md`](../log.md). Mechanics: a finding record, then its home, then a canon-ready patch approved by the owner (`investigations/2026-07-14-m1-cheap-ingest-design.md`).
- **Query.** A question goes to `index.md`, then the cluster map, then the entity page; bulk content through the source stub (see [Navigation](NAVIGATION.md)).
- **Lint.** Frontmatter valid against the schema, `type` from the vocabulary, no broken wikilinks or orphans, registries keyed by external IDs, EN/RU pairs not diverged by `updated` (see [Quality](QUALITY.md)).

Long-lived conclusions are committed to `log.md` or `decisions/`. Secrets and student PII — never (see [Security](SECURITY.md)).

## CI workflows

Four workflows in [`.github/workflows/`](../.github/workflows/README.md), all reusing the scripts of `scripts/`:

| Workflow | What it does | Trigger |
|---|---|---|
| `regen.yml` | regenerates `index.md` and `llms.txt` | push to `main` on curated paths |
| `lint.yml` | runs `scripts/lint.py`, non-blocking | pull request, push to `main` |
| `bump-submodules.yml` | moves the pinned submodule pointers; needs `SUBMODULE_PAT` | manual, weekly Monday 06:00 UTC |
| `freshness.yml` | checks external IDs against live registries, read-only | manual, weekly Monday 07:00 UTC |

## Regenerating this showcase

The front page and the guide are built from data, not typed. From the repository root:

```
python3 tools/build_facts.py          # computed numbers into README*.md and guide/*.md, folder tree
python3 tools/build_visuals.py        # SVG banner, diagrams and icons into guide/assets/
python3 tools/build_readme_excerpts.py  # front-page excerpts from the guide pages
python3 tools/build_legacy_map.py     # legacy heading anchors above the README sections
python3 tools/verify_no_loss.py       # nothing of the archived README is lost
python3 -m unittest discover -s tests
```

`tools/ci/verify.yml` is a ready workflow that runs the tests and checks that the generated files are committed as built; it lives in `tools/ci/` and is not enabled until it is copied to `.github/workflows/` (a token with the `workflow` scope is needed to push it). The previous README is kept verbatim in [`archive/`](../archive/README_2026-11-19_pre-marketing-update.md); `tools/verify_no_loss.py` checks every heading anchor, link, URL, table row, number, date, code span and text segment of it against the new pages, and each deliberate deviation is a recorded waiver with a reason in `tools/waivers.json`.
