# D2 gaps — research-hub top + journal/documents + 8 studies

Scope: `sources/research-hub` (top), `journal/documents`, studies asrp-drift, axionetic-art, banchenko-dream-research,
global-forecasting-system, gms, inspira-x, qtdsa, uap-reverse-engineering. Rows: 103 (all keys match registry-dirs.tsv).
Labels: **[documented]** = file proves it; **[stated]** = a file says someone claims it.
Paths are relative to `/Users/mykhailokapustin/Projects/asrp/asrp.memory/`.

## Coverage verdict
v1 already cites most of these areas (maps/studies/*.md, publication-lineage.md, threads/). Most rows are `cited`.
The real gaps are sub-folders v1 read only by README/grep, plus three ASRP.art product/legal/terminology docs with no v1 hit.

## Gaps (memory v1 does not know)

1. **[documented]** Artist Passport product + data spec (ASRP.art) — `sources/research-hub/studies/axionetic-art/docs/product/ARTIST_PASSPORT.md:7`
   "SPECIFIED (schema v2 draft, JSON Schema 2020-12; nothing implemented)". Identity model with roles incl. RESEARCH_PARTICIPANT_ID, `:16`.
   Kind: product, concept, data-model. v1: 0 hits for "Artist Passport". Suggested home: `projects/asrp-art` (product section).
2. **[documented]** Rights matrix for ASRP.art — `…/axionetic-art/docs/ip/RIGHTS_MATRIX.md:7-10`
   "design framework, not legal advice … COUNSEL REVIEW REQUIRED applies to the whole document". Actors × rights table, `:14+`.
   Kind: claim, legal-entity. v1: no hit for RIGHTS_MATRIX (only patent 2848137 counsel brief). Home: `projects/asrp-art` (IP).
3. **[documented]** Terminology refinement, ASRP.art — `…/axionetic-art/docs/SCIENTIFIC_TERMINOLOGY_REFINEMENT_EN_RU.md:6-34`
   Current definition "Objective Art Evaluation System Through Consciousness State Imprinting"; Option 1 "Material & Immaterial
   Carriers" (`:20`), Option 2 "Physical & Digital Media" (`:34`). Kind: speech-rule, concept. v1 has only CONCEPT_TERMINOLOGY_MAP.
   Home: `projects/asrp-art` (speech-rule). The file lists options; it does NOT record which was adopted → open question.
4. **[documented]** PURSUE corpus read only at hub level — `…/uap-reverse-engineering/war-gov-pursue-archive/README.md:163-170`:
   1522 per-document claims; CORROBORATED 74.6%, PARTIAL 10.6%, UNRESOLVED 7.1%, REDACTED 4.6%, ANALYTICAL FLAG 1.6%, EXPLAINED 1.5%.
   Per-doc cards: `analysis/per-document/` (222 files); `analysis/MASTER_pursue_claims.md` is 9306 lines. v1 admits it read only the
   README hub (`maps/studies/uap-reverse-engineering.md:209`) and notes the 6362 vs 9306 line mismatch (`:181`).
   Kind: event, claim, era. Home: `timeline` + `facts/uap-pursue-corpus`. Largest single gap by file count (532 text files).
5. **[documented]** Gershtein corpus provenance — `…/uap-reverse-engineering/gershtein-archive/SUMMARY.md:1-12`: 55 links collected
   on 2026-05-07 from one search-tool session (17 YouTube, 19 article_text, 3 pdf, 9 book_catalog). Track 10 (`README`) is built on
   this list; v1 read README + synthesis only (`maps/studies/uap-reverse-engineering.md:209`). Home: `facts/uap-gershtein-corpus`.
6. **[documented]** Chernobrov archive, analysis/topical + catalog read by grep only — `…/chernobrov-archive/analysis/topical/`
   (v1 `:210`). 133 files, v1 cites 9. Kind: claim, work. Home: `projects/uap-reverse-engineering` (Track 3).
7. **[documented]** Bob Lazar archive, 79 files, v1 cites 2; transcripts and REVIEW files not read (`maps/studies/uap-reverse-engineering.md:210`).
   Kind: event, claim. Home: `projects/uap-reverse-engineering` (Track 2).
8. **[documented]** Dubna element-115 and corporate-economic-analysis tracks (Tracks 7 and 8): 41 and 63 files, v1 cites 2 each.
   Kind: money, legal-entity, claim, event. Homes: `facts/uap-corporate-economic-analysis`, `facts/uap-dubna-element-115`.
9. **[documented]** UAP scientific publications (Track 9), 49 files, v1 cites 2 → `publications/uap-scientific`. Kind: work, claim.

## Lineage links noticed

10. **[documented]** ASRP.art publication chain — `…/axionetic-art/docs/history/PROJECT_HISTORY.md:22-35` (Phase 2):
    2023 Moscow Economic Journal No. 8 (Banchenko; lucid dreams + blockchain funding) → 2024 Russian Gallery XXI No. 6
    "Art Through Lucid Dreams" → 2025 J. Invest. Bank. Finance (GMS/GFS) → 2026 BCI review. This is the bridge from
    banchenko-dream-research into axionetic-art. v1 mentions the Russian Gallery article (4 files), but not as a chain link. Already largely known.
11. **[documented]** Same withdraw-and-refile pattern in two families. ASRP.art: first filing KZ 2024/0998.1 (2024-11-18),
    withdrawn 2025-03-14, re-filed KZ 2025/0592.1 (2025-06-20) — `…/axionetic-art/docs/history/PROJECT_HISTORY.md:36-40`.
    GFS: KZ 329742 withdrawn 2025-04-01, re-filed as KZ 412106 with priority from the withdrawn one
    (`…/global-forecasting-system/methodology-papers/catalog/identifiers.md:33`). Kind: patent. Home: `timeline` (patent pattern), no v1 note of the parallel.
12. **[documented]** Shared method across tracks: Kapustin Markers Algorithm is named in asrp-drift, GFS and banchenko-dream-research
    (v1 has it; 20 files). Shared people: Ovseannicova/Savelyev/Kapustin/Banchenko appear across inspira-x, asrp-drift, gms (`metadata.yaml` team blocks).

## Owner decisions needed

13. **[documented]** Rights-matrix counsel review — `axionetic-art/docs/ip/RIGHTS_MATRIX.md:10`. No evidence in the repo that counsel reviewed it.
14. **[documented]** Artist Passport identity model includes RESEARCH_PARTICIPANT_ID (`ARTIST_PASSPORT.md:16`) — decide whether the
    person-level spec enters the brain (PII-adjacent; currently proposed as metadata-level only).
15. **[documented]** ECP protocol v2.0 is marked RESTRICTED (`uap-reverse-engineering/experiments/protocol_ecp.md:14`). Classified
    metadata-only in this inventory; owner decides whether protocol content can be summarized in the brain.
16. **[documented]** Terminology option choice for ASRP.art (see gap 3) — which option is canonical.
17. **[documented]** Russian spellings of team names flagged TODO in `gms/metadata.yaml` (Zmiienko, Gromyko, Ovseannicova: "TODO(worker): confirm RU spelling").
    Affects person-entity slugs in v2.
18. **[documented]** People-analysis dir (UAP, 31 files) is person-level; classified metadata-only. Owner decides whether any of it is public-figure content for the brain.

## Registry quirks (for the registry owner)

19. **[documented]** `coverage/registry-dirs.tsv`: in the `sources/research-hub` rows the `status` column holds numbers (0, 2, 16)
    and the `auto`/`todo` value sits in the last column (`home_or_reason`). E.g. `sources/research-hub . 5 5 0 0 0 0 0 auto`.
    The mapping was keyed on source+dir and checked against all 103 rows; the status field itself was ignored.
20. **[documented]** Empty dirs in registry: `uap-reverse-engineering/docs` and `/hardware` list as having files, but are empty on disk.
    Marked skip. Verify whether the sparse clone is incomplete.

## Not gaps (checked, already in v1)

- Global Forecasting System Tracks 1–4, GMS whitepaper, QTDSA concept stage, Inspira-X clinical validation, asrp-drift patent KZ 413554.
- Journal articles (reincarnation, inspira-x, chrono-regulatory) — publication-lineage.md rows 8–10.
- Bernadotte portfolio in axionetic data registries — v1 has it in media cluster.
