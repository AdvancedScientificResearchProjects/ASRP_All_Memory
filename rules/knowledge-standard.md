---
title: "ASRP knowledge standard — sources, findings, arguments in a knowledge corner"
title_ru: "Стандарт знаний ASRP — источники, выводы, аргументы в уголке знаний"
type: moc
lang: en
status: draft
version: 1.5.0
updated: 2026-12-24
related: ["[[ADR-0019-trust-and-time]]", "[[ADR-0018-grounds-graph]]", "[[ADR-0008-knowledge-standard-1-2]]", "[[ADR-0007-knowledge-standard-1-1]]", "[[ADR-0006-knowledge-corners]]", "[[ADR-0005-memory-v2-brain]]", "[[ADR-0003-research-method]]"]
---

# ASRP knowledge standard v1.5.0

Decided by [ADR-0006](../decisions/ADR-0006-knowledge-corners.md). This file is the single place that
states the format. Machine form: JSON Schemas in [`rules/knowledge/`](knowledge/). Checker:
`python3 tools/check_knowledge.py <corner-repo>`.

**Scope.** A *knowledge corner* is a repository that keeps its own knowledge: a study repository, the
research hub, and content hubs — school and media (§13, ADR-0008). asrp.memory reads corners. It never writes to them (ADR-0006 D1); it may
propose the generated files `GROUNDS.md` and `GROUNDS.ru.md` by PR (ADR-0018 D12).

## 1. Terms

| Term | Meaning |
|---|---|
| Source | A work the corner rests on: article, report, dataset, book, patent application, our own experiment. |
| Finding | One checkable statement, taken from a source with a verbatim quote. |
| Argument | The corner's thesis and the premises that hold it up, each resting on findings. |
| Run | One batch of agent work, with its inputs, outputs and models (replaces Hierarchy receipts, ADR-0006 D8). |
| Global ID | `<corner>:<local-id>`, e.g. `demo-study:f-lai-2012-eeg`. `<corner>` is the hub slug of the repo. |

## 2. Layout in a corner

```
knowledge/
  sources.yaml        # every cited work and every work a finding rests on   (or sources/<part>.yaml, 1.2)
  findings.yaml       # findings, both axes, evidence with quotes             (or findings/<part>.yaml, 1.1)
  argument.yaml       # thesis → premises → findings                          (study, research hub)
  documents.yaml      # content hub only: one record per document             (or documents/<slug>.yaml, 1.2)
  claims.yaml         # hub claim registry (research hub, 1.1; content hub, 1.2)
  runs/<run-id>.yaml  # one file per agent batch
  manifest.yaml       # content hub, optional (1.2 A8): type, counts, source aliases, not-extracted documents
  grounds.yaml        # marks and grounds the records cannot hold             (1.4, §15)
  files/<source-id>/  # downloaded full texts (Git LFS), only where the licence allows
```

Every YAML file starts with `standard: asrp-knowledge/<version>`; `grounds.yaml` needs 1.4, the other files may keep
1.0–1.2 even when they carry a `pin`. The next line is `corner: <corner>`.
Findings may be split by document into `knowledge/findings/<part>.yaml` (ADR-0007 D4); ids stay unique in the corner.
Sources may be split the same way into `knowledge/sources/<part>.yaml` (1.2). The hub corner may add
`knowledge/claims.yaml` (§12); a content hub may too (§13). A content hub has no `argument.yaml`; it has document records.
`.gitattributes` in the corner tracks `knowledge/files/**` with Git LFS.

## 3. Sources — `knowledge/sources.yaml`

```yaml
standard: asrp-knowledge/1.0
corner: hyperbolic-daat-crystal
sources:
  - id: lai-2012-crystal-eeg            # kebab-case, unique in the corner
    kind: article                       # closed list, §8
    title: "…"
    authors: ["Lai, …"]
    year: 2012
    venue: "…"
    ids: {doi: "10.…", osf: null, pmid: null, url: null}
    peer_review: yes                    # yes | no | unknown | documented-external
    publisher_affiliation: independent  # independent | asrp-affiliated | author-affiliated | unknown
    retracted: no                       # yes | no | unknown
    access: open                        # open | closed | unknown
    license: CC-BY-4.0                  # SPDX-like id or "unknown"
    file: knowledge/files/lai-2012-crystal-eeg/paper.pdf   # null when not stored
    sha256: "…"                         # of `file`; null when file is null
    cited_in: ["docs/LITERATURE.md:212"]
    as_of: 2026-12-07
    checked: 2026-12-07
    origin: "agent:2026-12-07:run-0001"
```

Rules:
- Store the full text **only** when `access: open` and the licence allows redistribution. Otherwise
  `file: null`; the record keeps metadata, IDs and the quotes in findings (ADR-0006 D5).
- `publisher_affiliation: asrp-affiliated` for ASRP Science (`10.66082`) and any ASRP imprint (D14).

## 4. Findings — `knowledge/findings.yaml`

```yaml
findings:
  - id: f-lai-2012-eeg-alpha
    claim_en: "…"
    claim_ru: "…"
    type: correlation          # §8
    polarity: positive         # positive | negative | null   (negative results are recorded, D7)
    scope_en: "12 adults, one lab, single session"
    scope_ru: "…"
    tier: core                 # core | raw (default raw) — ADR-0007 D1, §12
    basis: source-text         # source-text | study-text | own-data — ADR-0007 D2
    record_status: proven      # axis 1 — is the record right about what the source says
    evidence_level: E1         # axis 2 — how strong the claim itself is (E0–E4, §5)
    design: case-series        # §8
    evidence:
      - source: lai-2012-crystal-eeg          # local id or global id
        locator: "knowledge/files/lai-2012-crystal-eeg/paper.txt:88"   # path:line, or "p. 4"
        quote: "verbatim text from the source"
        relation: supports     # supports | undermines | qualifies
    independence:
      independent_sources: 1
      shared_authors: no
      asrp_affiliated: no
      circular: no             # rests on an ASRP work that rests on this corner
    effect: {size: null, ci: null, n: 12, p: null}
    falsifiable_by_en: null    # required for critical findings (§6)
    falsifiable_by_ru: null
    alternatives_en: []
    alternatives_ru: []
    assumptions_en: []
    assumptions_ru: []
    verification:
      mechanical: pass         # pass | fail | pending — quote found at locator, IDs resolve
      semantic: pass           # pass | fail | pending — quote supports the claim (another agent)
      verified_by: "agent:sonnet:run-0002"
      verified_at: 2026-12-07
      signed_by: []            # kapustin, banchenko — required for E3/E4 and external: ok
      spot_checked: no
    external: no               # ok | caveat | no — may it be said outside
    as_of: 2026-12-07
    checked: 2026-12-07
    origin: "agent:2026-12-07:run-0001"
```

## 5. The two axes (ADR-0006 D4)

**Axis 1 — `record_status`**, values of memory schema §2:
`proven` (the document shows the source says it) · `stated` · `open` · `refuted`.

**Axis 2 — `evidence_level`:**

| Level | Meaning |
|---|---|
| `E0` | Claimed only. No document shows data. |
| `E1` | A document exists; data not shown or not reproducible. |
| `E2` | Shown on our or the source's data; analysis reproducible. |
| `E3` | Shown with pre-registration made before the data. |
| `E4` | Independent replication, or documented external peer review of the result. |

ASRP Science has no automatic cap; its affiliation is always recorded (`independence.asrp_affiliated`,
ADR-0006 D14).

## 6. Required fields by tier (ADR-0006 D9)

- **Always:** `claim_en`, `claim_ru`, `type`, `polarity`, `record_status`, `evidence_level`, ≥ 1 `evidence`
  with `quote`, `independence`, `as_of`, `checked`, `origin`.
- **Critical** — the finding holds up a premise with `critical: true`: also `design`,
  `falsifiable_by_en/ru`, ≥ 1 `alternatives_en`, `assumptions_en`, and `verification.mechanical: pass`.
- **External** — `external: ok`, or `evidence_level` E3/E4: also `signed_by` with both `kapustin` and
  `banchenko` (D8 step 4).

## 7. Argument — `knowledge/argument.yaml`

```yaml
thesis:
  id: t-main
  claim_en: "…"
  claim_ru: "…"
premises:
  - id: p-1
    claim_en: "…"
    claim_ru: "…"
    role: premise              # premise | support | analogy | context | motivation
    critical: true             # the thesis falls without it
    rests_on:
      - {finding: f-lai-2012-eeg-alpha, relation: supports}
      - {finding: "demo-study:f-count-366", relation: hypothesis_source}
    falsifiable_by_en: "…"
    falsifiable_by_ru: "…"
    assumptions_en: ["…"]
    assumptions_ru: ["…"]
```
`relation`: `supports` · `undermines` · `qualifies` · `hypothesis_source` (A gave the idea for B; not evidence).

## 8. Closed lists

- `source.kind`: article · preprint · book · chapter · dataset · patent-application · report · thesis ·
  web · internal-experiment · own-publication · other · *(1.2)* tradition · personal-experience · oral-teaching ·
  course · media-article · video · interview · asrp-study · unspecified
- `finding.type`: observation · correlation · causal · mechanism · prediction · definition · method ·
  null-result · review-statement · *(1.2)* teaching · opinion · personal-account · hypothesis ·
  *(1.2 A2)* epistemic-stance · internal-inconsistency · claim-check
- `finding.voice` *(1.2 A1)*: author · speaker · editor (null = author)
- `finding.basis`: source-text · study-text · own-data · *(1.2)* own-text
- `source.attribution` *(1.2)*: explicit · named · implicit · none · *(A1)* speaker; `source.resolution`: resolved · probable · unresolved
- `document.genre` *(1.2)*: explainer · research-report · hypothesis-essay · interview · memoir · practice-guide ·
  news · review · course-fragment · reference · opinion
- `links_internal.relation` *(1.2)*: continues · part_of_series · cites · repeats_idea · contradicts · expands ·
  *(A6)* related; `links_research.relation`: explains · hypothesis_source · supports · undermines · qualifies ·
  same_topic · *(A6)* disputed_by; `links_research.strength`: direct · thematic · *(A14)* unknown (private target only); `links_code.relation` *(A6)*: confirmed_by · contradicted_by · undecided
- `check.result` *(1.2 A11)*: consistent · contradicted · unconfirmed · not_checked · not_comparable · *(A13)* partly;
  `check.difference` *(A13, required with partly)*: strength · scope · number · population · missing-caveat · wrong-work
- `design`: rct · cohort · case-control · case-series · case · observational · simulation ·
  literature-review · expert-opinion · theoretical · n/a

## 9. Runs — `knowledge/runs/<run-id>.yaml`

```yaml
run_id: run-0001
date: 2026-12-07
corner: hyperbolic-daat-crystal
step: extract             # sources | extract | mechanical | semantic | adversarial | spot-check | argument
models: {main: claude-sonnet-5-5}
prompt_version: knowledge-extract/1.0
inputs:  [{path: "docs/LITERATURE.md", sha256: "…"}]
outputs: [{path: "knowledge/findings.yaml", sha256: "…"}]
counts: {sources: 0, findings: 41}
notes: "…"
documents:                # 1.2 A12, optional: per-document results of a verify run
  - {path: documents/<slug>, findings_checked: 40, passed: 37, failed: 3, failed_ids: [f-…], promoted_core: 8}
```

## 10. Rules for AI-produced records (ADR-0006 D8)

1. A record made by an agent alone (`origin: agent:*`) whose `verification.semantic` is not `pass`
   stays at `record_status` ≤ `stated` and `evidence_level` ≤ `E1`.
2. The semantic verifier is never the writer (`verified_by` ≠ the run in `origin`).
3. Contested semantic checks go to an adversarial pass (Opus) before `pass`.
4. Spot checks (20–30 core findings per corner before it goes public) are done by agents, then reviewed by a strong
   model (Opus class) as an independent reviewer — neither the writer nor the verifier; the error rate goes in the
   run file (`spot_check`). This replaces the 10 % human check (ADR-0007 D6).
5. Patents, money, legal status, people, and first `external: ok` → `owner/proposals/` (memory schema §8).
6. *(1.2 A10)* `proven` on `own-text` is set by the semantic verifier, never by the writer: `verified_by` names a run
   other than the one in `origin` (K20). It says only that the document really says this.

## 11. What memory does with a corner (later, ADR-0006 D12)

Memory imports a corner through its `sources/` pin: a finding becomes a neuron of kind `finding`, a
source a neuron of kind `work`, premise relations become strong links of the new types. The record keeps
its global ID; memory never edits it.

## 12. Version 1.1 — core, basis, claim registry, index (ADR-0007)

**Core and raw.** `tier: core` marks the 20–50 findings a corner's argument and outside speech rest on. Core needs
`basis`, specific `falsifiable_by_en/ru`, `alternatives_en/ru`, `assumptions_en/ru`, `verification.mechanical: pass`
and a **strict** `semantic: pass` (default-reject verifier, no rescue rewording). Hub views and memory show core;
raw is for search and audit. Checker rule K12 (more than 50 core findings → warning).

**Basis of the quote.** `source-text` — the quote is from the source's own text; `study-text` — from the study
retelling a source; `own-data` — the study's own data and analysis. `record_status: proven` is not allowed with
`study-text` (K13).

**Claim registry (hub; since 1.2 also a content hub, §13)** — `knowledge/claims.yaml`:

```yaml
standard: asrp-knowledge/1.1
corner: research-hub
claims:
  - id: c-field-changes-growth
    claim_en: "Exposure to the hyperbolic field changes the growth of living cells."
    claim_ru: "Воздействие гиперболического поля меняет рост живых клеток."
    members:
      - {finding: "hyperbolic-saccharomyces:f-…", relation: supports}
      - {finding: "hyperbolic-blood-plasma:f-…", relation: undermines}
    as_of: 2026-12-07
    origin: "agent:2026-12-07:run-research-hub-0701"
```
`relation`: `same` · `supports` · `undermines` · `qualifies` · `replicates`. Members resolve with
`--corners` and come from at least two corners (K14).

**Index.** The hub builds a SQLite index from all corners (`tools/build_knowledge_index.py` in the hub); it is
generated, not committed. YAML in the corners stays the canon.

**Source appraisal (level 1, ADR-0007 D7)** — on a source used by a core finding:

```yaml
    appraisal:
      basis: full-text            # full-text | abstract | metadata
      design: rct                 # finding design list + meta-analysis
      n: 48
      control: yes                # yes | no | unknown | n/a
      blinding: double            # none | single | double | unknown | n/a
      preregistered: no
      coi: unknown                # conflict of interest
      effect: {size: "d = 0.41", ci: "0.02–0.80", p: 0.04}
      level: E2                   # strength of the SOURCE itself
      citation_fidelity: overstated   # matches | overstated | misreported | not-checked
      notes_en: "…"
      notes_ru: "…"
      appraised_by: "agent:sonnet:run-…"
      appraised_at: 2026-12-07
```

**Follow-up (level 2, D8)** — on a source under a critical premise: `followup: {status, items: [{title, doi, year,
relation}], notes_en/ru, checked_by, checked_at}`; `status`: replicated · failed-replication · contested · retracted ·
not-tested · unknown; item `relation`: replicates · fails-to-replicate · critiques · meta-analysis · supports ·
retraction-notice.

**Thesis context (D8)** — `thesis.context: {for: [...], against: [...], summary_en/ru, checked_by, checked_at}`:
independent literature for and against the thesis.

## 13. Version 1.2 — content hubs: school and media (ADR-0008)

**Corner types** (D1, inferred by the checker): `study` (one argument, `argument.yaml`) · `research-hub`
(`argument.yaml` + `claims.yaml`) · `content-hub` (many documents; `documents.yaml` or `documents/<slug>.yaml`, no
`argument.yaml`). Content hubs: school (`arcanum12th-documents`) and media (`media-documents`). 1.0/1.1 corners are
unchanged and still pass.

**Document record** (D2) — one per document, in `knowledge/documents/<slug>.yaml` (key `document:`) or as a list in
`knowledge/documents.yaml` (key `documents:`). Schema: `rules/knowledge/documents.schema.json`.

```yaml
standard: asrp-knowledge/1.2
corner: arcanum12th-documents
document:
  id: d-time-as-medicine                  # d-<slug, at most 60 chars>
  path: documents/time-as-medicine-prospective-asrp-research-in-biomedicine
  title_en: "…"
  title_ru: "…"
  genre: hypothesis-essay                 # §8
  topic: asrp-research                    # topics/<file> without .md
  thesis_en: "The one main idea, one or two sentences."
  thesis_ru: "…"
  rests_on:                               # what the thesis stands on, strongest first (core candidates)
    - {finding: f-time-med-…, relation: supports}   # supports | undermines | qualifies | hypothesis_source
  source_base_en: "What carries the article: own experience, tradition, named science, ASRP studies; what is unsupported."
  source_base_ru: "…"
  links_internal:                         # documents of the same corner
    - {document: documents/<other-slug>, relation: continues, note_en: "…", note_ru: "…", evidence: "content.en.md:42"}
      # continues | part_of_series | cites | repeats_idea | contradicts | expands
      # evidence: <file>:<line> in this document's folder where it names the other one, or "thematic"
  links_research:                         # research corners, by global id
    - {target: "research-hub:c-…", relation: explains, strength: direct, finding: f-time-med-…, note_en: "…", note_ru: "…"}
      # relation: explains | hypothesis_source | supports | undermines | qualifies | same_topic
      # strength: direct (the article names the study, device or result; `finding` quotes that) | thematic
    - {target: "<study-slug>:(closed ASRP materials)", relation: same_topic}   # A14: a private study, fact of the link only
  links_other_hubs:                       # courses, media, products: global id if a corner, else "<kind>: <name>"
    - {target: "course: Lucid Dreams", relation: promotes, note_en: "…", note_ru: "…"}
      # promotes | mentions | part_of | cites | same_topic
  open_questions_en: ["…"]
  open_questions_ru: ["…"]
  verification: {semantic: pending, verified_by: null, verified_at: null}
  as_of: 2026-12-09
  origin: "agent:2026-12-09:run-…"
```

**Sources** (D3) gain `attribution: explicit | named | implicit | none` (how the document points to it),
`resolution: resolved | probable | unresolved` (did we identify the exact work), `resolution_note_en/ru` and
`asrp_ref` (research corner slug or global id when the source is ASRP research; else null). `attribution` and
`resolution` are required in a content hub. An `unresolved` source carries no DOI, PMID or arXiv id — never guess one.
`kind: asrp-study` needs `asrp_ref`. Evidence `source: self` means "the document under the locator is its own source";
it is used only with `own-text` and `own-data`. The same work cited by several documents is **one** source record
(ids unique in the corner; merge `cited_in`).

**Findings** (D4) gain `basis: own-text`, types `teaching · opinion · personal-account · hypothesis`, and optional
`speaker` (who says it inside the document, e.g. the interviewee; null = the author). Which basis:
- `own-text` — the document says it in its own voice and leans on no recorded source → `evidence.source: self`,
  `independence.independent_sources: 0`;
- `study-text` — the document retells something: a paper, a book, a tradition, a teacher, an ASRP study, **or an idea
  it leans on without naming it** (then its source has `attribution: implicit`);
- `source-text` — a later run opened the source itself and quotes it; `own-data` — the author's own collected data.

**What `proven` means here.** Axis 1 is about the record, axis 2 about the claim. `proven` is allowed with
`source-text`, `own-data` and `own-text` (the quote is the source's own text), never with `study-text` (K13). With
`own-text`, `proven` says only "the document really says this" and needs mechanical **and** semantic pass (K20).
`teaching`, `opinion` and `hypothesis` stay `E0`; `personal-account` and any `own-text` stay ≤ `E1` (K21). An E0
teaching is not a defect: E-levels measure empirical support, and a teaching makes no empirical claim. Views always
show both axes together.

**Chain of support** (D5): external source → research finding → school/media statement. A content-hub statement that
retells ASRP research is `study-text`, its source has `asrp_ref`, the finding has `independence.asrp_affiliated: yes`,
and it enters `links_research` and `claims.yaml` as `explains` — never as `supports`, `same` or `replicates` (K22).
That source is appraised in the research corner, not again here (K15 skips `asrp_ref`).

**Claim registry of a content hub** (D6): `knowledge/claims.yaml` as in §12. Members are global ids from this hub's
documents and from research corners; relations add `explains` (retells a research result; not evidence) and
`hypothesis_source`; optional `same_as: <global id of the same claim in another registry>`. Members come from at least
two documents or two corners (K14). Cross-hub views are generated by the hub index (§12); memory only reads.
A claim shared by school **and** media is stored in the shared registry of `ASRP_All_Memory`, not in either hub;
the hubs point to it with `same_as` (owner, 2026-12-19).

**Visibility** (D8): the combined school + media + research view, the hub index and content-hub registries follow
`hub_public` and the closed module (ADR-0007 D9); links to private studies show only as the fact of a link.

**Quoting a teaching outside.** A school teaching may be quoted outside only labelled as the school's teaching, never
as a research result (label, don't assert): `proven · E0`, `external: caveat`. Course repositories are not content
hubs (owner, 2026-12-19).

**Core in a content hub.** 5–12 core findings per document (K12 warns above 12). Writers list core candidates in
the document's `rests_on` and leave `tier: raw`; the strict verifier promotes them to `core` (K12 needs semantic pass).
For a teaching or opinion, `falsifiable_by_en/ru` says what would show the **record** wrong, or "none — normative".

**Verification of links** (D7; process as ADR-0007 D6 — agents, then an independent strong-model review): for `strength: direct` the verifier checks that the quote of `finding` really names
the target (study, author, device, channel, number) and that the relation is right (`explains` vs `hypothesis_source`
by date order); for `links_internal` that the evidence line names the other document; for `attribution: named` that
the name stands at the locator; for `resolution: resolved` that the identified work matches (author, title, year).

**Checker rules 1.2:** K17 documents (path, `rests_on`) · K18 `links_internal` · K19 `links_research` and `same_as`
(resolved with `--corners`; `direct` needs a local `finding`) · K20 `own-text` and `self` · K21 levels of
non-empirical types · K22 chain (ASRP research enters as `explains`) · K23 attribution and resolution · K24 manifest ·
K25 `partly` check (A13).

### 13.1 Amendments after first use (2026-12-09, ADR-0008 §Amendments)

The first full use on school, media, press and the ecosystem map showed gaps between the agent brief and the schema.
They are closed here; numbering follows the ADR.

- **A1 voice and speaker.** A finding may carry `voice: author | speaker | editor` (who says it in the document) and
  `speaker: <source id>` (an interview source); K3 resolves `speaker`. `source.attribution: speaker` — the work is
  the interviewee's own speech.
- **A2 finding types.** `epistemic-stance` (how sure the text says it is), `internal-inconsistency` (the text
  contradicts itself; the quote shows both places), `claim-check` (a statement of a corner set against an outside
  source). All three are non-empirical for K12.
- **A3 K12 in a content hub.** `falsifiable_by`, `alternatives`, `assumptions` are required on core findings only for
  empirical-claim types (causal, mechanism, correlation, prediction, hypothesis). Other core findings still need basis
  and mechanical + semantic pass.
- **A4 file documents.** A document may be a file (`pages/x.md`, `docs/X.md`); its language twin (`docs/X.ru.md`)
  is the same document. `links_internal.document` may be a folder, a document-record path or a document id. Evidence
  is `thematic…`, `<file>:<line>` in the document's folder, or a corner-relative `<path>:<line>` inside this or the
  linked document; the line must exist (K18).
- **A5 names.** `author_en` is a name as printed; it needs no `author_ru` twin (K9 skips it).
- **A6 document fields of the brief.** Optional: `author_en/ru`, `series: {id, part, of}`, `shielding_en/ru` (what the
  text says to shield itself), `outlet`, `published` (`YYYY`, `YYYY-MM` or a date), `url`, `byline_asrp`,
  `asrp_role_en/ru` (press), `links_code` (`<repo-corner>:<id>`, confirmed_by · contradicted_by · undecided);
  `links_research.relation: disputed_by`; `links_internal.relation: related` (topic only, no claim of support).
- **A7 K15 is a warning in a content hub.** A content hub retells; appraisal of the works it names is research-corner
  work. Unappraised sources under core findings are listed, not failed.
- **A8 manifest.** `knowledge/manifest.yaml` (schema `manifest.schema.json`): `type`, `counts` (documents,
  findings, core, sources, runs), `source_aliases` (old id → canonical id after merging duplicates),
  `not_extracted` (path + reason), `assembled: {at, by, tool}`. It is a summary, never a second truth: K24 fails when
  the type or a count differs from the files.
- **A9 identification.** `source.identification: {by: manual | script, via, note, checked, record}` records how a
  source was identified (DOI, PMID, catalogue) and where the run record is. The same work is one record; merges are
  kept in `source_aliases`. Two different DOIs are never merged.
- **A10 `self` and `proven`.** `evidence.source: self` is allowed beside a recorded source in a `study-text` finding
  (the document's own sentence plus the work it retells). `proven` on `own-text` needs a verifier who is not the
  writer (§10 rule 6).
- **A11 repository checks (ecosystem map).** `repo_check: {status, how_en/ru, checked_on}` — what a repository was
  checked for; `quantity: {value, unit, period, basis_as_printed, text}` (one or a list) — a number as printed;
  `check: {repo_statement_en/ru, external_value, ratio, result}` — a repository statement against an outside value.
  Finding `as_of` may be `YYYY`, `YYYY-MM`, `YYYY-Qn` or a date (the precision of the source).
- **A12 debate tag and run documents.** A record changed after a recorded debate carries `debate: {id, at, note}`
  (finding, document, or one `links_internal` entry). A verify run may list per-document results in `documents`.

### 13.2 Amendment after source checks (2026-12-12, ADR-0008 A13)

- **A13 `partly`.** `check.result: partly` — the source was read and says something weaker, narrower or with a
  different number than the text. It needs `check.difference`, a non-empty list of strength (more cautious: associated,
  not causes) · scope (narrower or broader) · number (another number, period or unit) · population (another sample) ·
  missing-caveat (the text drops the source's caveat) · wrong-work (said, but in another work than the one named); the
  words on what differs stay in `verification.notes` or `scope_en/ru`. `difference` with any other result is an error.
  Only `consistent` counts as confirmation: a `partly` check is never `proven` (K25) and never raises the checked finding
  to `proven`; the checked finding's scope or notes name the verdict and the check id (verifier's duty). Old records
  (`unconfirmed` with "partly" in a note) still pass; `tools/migrate_partly.py` converts them in a separate step, dry
  run by default, writing only kinds a verifier confirmed (`--kinds`).

### 13.3 Amendment: link to a private study (2026-12-19, ADR-0008 A14)

- **A14 private-study link.** When the hub is public (`hub_public`, ADR-0007 D9, ADR-0008 D8) and a document is
  linked to a study that is not public, `links_research` carries only the fact of the link:
  `target: "<study-slug>:(closed ASRP materials)"` — the study slug, never a finding, premise or claim id. `relation` is
  required as usual (K22 still applies: a retelling of ASRP research is `explains`). `strength` may be left out or set
  to `unknown`; `direct` and `thematic` are not allowed, because nobody outside the closed module can check them.
  `note_en/note_ru` must be absent or null (no text of the private claim). `unknown` with any other target is an error.
  Since 2026-12-24 (owner) the form is `(closed ASRP materials)`, the wording of ADR-0009 D9; the earlier
  `(private finding)` is still accepted. It is also the form for a hub claim that is only in the closed registry
  (`research-hub:(closed ASRP materials)`). Names of closed studies stay public.
  The local `finding` may be given (it is the document's own public text). The target is not resolved with
  `--corners`; the full link, with its id and strength, lives in the closed module. Checks: schema (K1: target
  pattern, `strength` required for every other target, no note) and K19 (slug is another corner; `unknown` only here);
  selftest: `content-good`/`content-bad`. Corners that moved such links to `links_other_hubs` or to claim notes still
  pass; moving them back is optional.

## 14. Version 1.3 — visibility (2026-12-19, ADR-0009)

- Memory schema 2.1 adds `visibility: public | internal | closed` to neurons, facts and pages (`rules/schema.md` §9).
  For a corner, `visibility` of a finding, source or document follows the corner's `hub_public` setting
  (ADR-0007 D9, ADR-0008 D8): a corner that is not public is `internal` by default, and memory imports its top layer
  into `private/`.
- ADR-0008 A14 (link to a private study) is the corner-side case of ADR-0009 D4: the public side shows only the fact
  that a link exists.
- Nothing else in 1.2 changes; corners that pass 1.2 pass 1.3.
- Since 1.4 the form `<study-slug>:(private finding)` and the form `<corner>:(closed ASRP materials)` (§13.3) are replaced by
  `target: closed` with a key (§15.5); they are accepted with a warning.

## 15. Version 1.4 — grounds: what a statement rests on (2026-12-24, ADR-0018)

A corner declares what its statements rest on. Memory reads the declarations of all corners and computes one graph.
Not implemented yet: the generated blocks and `replicates` as a ground. `grounds-check`, the schemas and the accepted state
(`tools/grounds_state.py`: snapshot, `refresh`, `sync`, recheck after a fall of `evidence_level`) are. `NOT CHECKED` (exit code 2) is not a passing result.
1.4 adds one file (`knowledge/grounds.yaml`), one optional field (`pin`) and marks in texts. It renames and removes
nothing: a corner that passes 1.0–1.3 passes 1.4, except for K31 once it is an error (§15.5). A repository without a corner may hold `grounds.yaml` alone.

### 15.1 One link, one home
A link that a record can express stays in the record: premise and document `rests_on`, `links_research`, claim
`members`. `grounds.yaml` holds only what the records cannot express. The same link in two places is an error (K28).

### 15.2 Link types
The **dependent** writes the link and points to its ground.

| Type | Meaning | Supports | When the target changes |
|---|---|---|---|
| `relies_on` | the statement stands on the target | yes | recheck, issue, passes on |
| `derived_from` | produced from the target (data ← protocol, paper ← result) | origin | recheck, issue, passes on |
| `qualifies` | the target limits the statement | no | recheck, issue, stops |
| `announces` | tells the target to an audience | no | recheck, issue, public mark, stops |
| `replicates` | an independent repeat of the target | only through its own data | recheck, issue, stops |
| `contradicts` | says the opposite | no | recheck, issue, stops |
| `cites` | mentions the target | no | shown in the graph only |
| `corrects`, `supersedes` | corrects or replaces the target | no | is itself an event of the target |

Issues go to direct dependents only. "Is a source for" is not a type. It is the reverse reading of `relies_on` and `derived_from`; the tool computes it, and
it never supports the statement it starts from.

Existing relations are read by field:

| Field | Relation → type |
|---|---|
| premise and document `rests_on` | supports → `relies_on` · qualifies → `qualifies` · undermines → `contradicts` · hypothesis_source → `derived_from` |
| claim `members` | supports, same → `relies_on` · qualifies → `qualifies` · undermines → `contradicts` · explains → `announces` · hypothesis_source → `derived_from` · replicates → `replicates` |
| `links_research` | supports → `relies_on` · explains → `announces` · qualifies → `qualifies` · undermines, disputed_by → `contradicts` · hypothesis_source → `derived_from` · same_topic → `cites` |
| `links_internal`, `links_other_hubs` | contradicts → `contradicts` · promotes → `announces` · all others → `cites` |
| `links_code` | confirmed_by → `relies_on` · contradicted_by → `contradicts` · undecided → `cites` |
| `same_as` | no link: two ids of one claim |
| memory fact `source`, `also`, `derived_from` | origin of the fact, not a link (§15.7) |

The subject of a `links_research` entry is its `finding`; without one, the document. `links_other_hubs` holds an address
only when no space follows the colon (`press: some name` is a label). An unknown relation is an error.

### 15.3 Address
`asrp:<repo>/<path>#<id>`. Identity is the pair (corner, id); path, line and repository name are locators filled in by
the tool. The address splits at the first `#`; in a web address a `#` inside an id is `%23`. Short forms:
`<corner>:<id>`; for a memory fact `memory:<fact-id>` or `asrp:fact/<fact-id>`, for its thesis the same with `#t<n>`.
`memory`, `fact` and `closed` are reserved corner names. An id is never renamed and never reused: a deleted statement goes to
`retired` as `{id, at, replaced_by, reason}`, and `replaced_by` forms no cycle. The same claim in new words keeps its
id; a different claim gets a new one.

### 15.4 `knowledge/grounds.yaml`

```yaml
standard: asrp-knowledge/1.4
corner: hyperbolic-blood-plasma
enforce: warn                            # warn | error; the owner switches it per repository
marks:                                   # sentences that already have a record
- id: f-blinded-llm-and-cv-ml-blind-mapping-fixed
  at: guide/METHODS.md                   # the .ru.md twin carries the same mark
  sha: {en: 'h1:…', ru: 'h1:…'}          # the sentence as it was when compared with its record
statements:                              # sentences without a record, and fields of data files
- id: s-clot-time-never-measured
  at: guide/STUDY.md                     # a data file adds `field: a.b` or `field: [a_en, a_ru]` and needs no mark
  kind: claim                            # claim | teaching | opinion | announcement | number
  basis: grounded                        # grounded | own | missing
  grounds:
  - rel: relies_on
    target: 'hyperbolic-blood-plasma:f-design-protocol-prereg-null-no-coagulation-measurement'
    pin: {commit: <40 hex>, sha: {en: 'h1:…', ru: 'h1:…'}}
    checked: {by: 'agent:<role>', at: 2026-12-24, verdict: holds}   # proposed | holds; accepts: <event id>
edges: []                                # {id, stage?, grounds}: grounds of existing records that the record cannot hold
retired: []
```

- `basis: grounded` — a link passes §15.7. `own` — the repository's own teaching, opinion or statement about itself;
  not allowed for a measured effect, health or the result of a study. `missing` — a ground is needed and not found.
- `field` is a path in a YAML file: `format.lessons.value`. A list element is chosen by its `id` or `slug`:
  `studies[hyperbolic-agricultural].summary_en`. Two paths are the English and the Russian text.
  An element of a list of strings is chosen by its number: `planned_en[0]`.
- Optional `text: {en, ru}` narrows the statement to a verbatim part of the field. The checker requires that the part
  stands in the field, and the hash covers the part only. In a Markdown file that must not carry marks (a protected
  original), `text` without `field` stands instead of a mark: the part must stand in the file or in its language twin.
- `basis: missing` with links is allowed: it records what the statement leans on although nothing there counts.
- `stage` (on a material in `edges`): hypothesis · protocol · data · result · publication · announcement.
- Health, patents and money: an agent proposes the end of a recheck, a person approves it (§10 rule 5).

### 15.5 Closed grounds
A public repository writes `target: closed` with a random `key` used by one link only. The address and the pin live
under that key in the closed module; no hash is published. In `grounds.yaml`: `{rel, target: closed, key: g-<12 hex>}`,
without `pin`. In `links_research`: `{target: closed, key, relation}` with `strength` absent or `unknown` and no
`note_en/ru`. The closed module keeps `{corner, subject, address}` under the key; `address` is a list when one published
link stands for several closed ones. The A14 forms of §13.3 (`(private finding)`, `(closed ASRP materials)`) are
deprecated: accepted with a warning. The name of a closed study may stay in a public text (owner,
2026-12-24); the id of a closed claim and the form `(private finding)` may not (K31). A link that does not resolve is
reported in public as `broken`, without its target.

### 15.6 Marks, hash, pin
- `<!-- claim:<id> -->` stands before the sentence and `<!-- /claim:<id> -->` after it. **If the sentence opens a
  paragraph, list item or quote, only the closing mark is written**; the fragment then starts at the block. In a
  quote every line that begins with `>` starts a block of its own. One sentence with several records:
  `claim:id1,id2`. `sha: {en: null, ru: …}` says that the text exists in one language only. The mark of an existing
  record uses its id; `s-…` ids are for sentences without a record.
- Marks go into the source of a text, never into a generated copy. They may stand in our copies of published articles;
  the PDF and the DOI record stay untouched.
- Hash `h1:` = H(text), H from `rules/schema.md` §10, after normalisation: Unicode NFC, HTML comments and images removed,
  `*` and backticks removed, whitespace collapsed, link addresses kept.

| Target | Hashed text |
|---|---|
| Corner record | `claim_en`, `claim_ru` |
| Material (document, study) | its thesis, `thesis_en` and `thesis_ru` |
| Memory fact, thesis | `claim`, `text_en` |
| Marked sentence, data field | its text |
| Source record | its record in `sources.yaml`: title, ids, `retracted`; a bare DOI is not a target |

- `pin.commit` is the commit of the target's `main` that was read. In a record, `pin` stands next to `target` or
  `finding`. A line number is computed, never stored.

State of the text: `ok` · `recheck` (the English text changed, the target was retired with a replacement, or
its `evidence_level` fell since the pin) ·
`translation` (only the Russian text changed) · `broken` · `unpinned` · `closed`. Standing of the target **now**: `sound`
· `unsettled` (open, disputed, or something it rests on is weak) · `weak` (refuted, retracted, withdrawn, superseded,
corrected, failed to replicate). A `relies_on` or `derived_from` to a `weak` target is never shown as fine. State and
standing are computed, never written by hand.

A hub claim or a thesis has no level of its own: it is `unsettled` when a member it rests on is weak, and `weak` when all
of them are. `record_status: refuted` in a corner says that the record misreports its source, not that the claim is
disproved; a public mark says which of the two happened.

### 15.7 What counts as a ground
1. **Direction follows origin, not similarity.** A memory fact taken from a repository is not a ground for that
   repository; the repository is a source for the fact. Origin is read from `source`, `also` and `derived_from` of a fact,
   `evidence` of a finding and the DOI of an article; matching text never creates a link. The same text in two places is not support.
2. **A ground must reach a root** without passing through the statement, its record or the file it stands in. Roots are
   an outside source (not made by ASRP or its people and not a retelling of ASRP material), or a data series, protocol,
   registration or original document declared in `brain/evidence.yaml`. ASRP's own publication is a root only if declared
   there: an article in an outside journal, a deposit with a DOI. ASRP Science (10.66082) is our own imprint and is never
   a root. The DOI, URL, registry record and file of one work are one node. A source of unknown origin does not count, so
   `publisher_affiliation` must be `independent`. A memory fact, a hub claim, a README, a press text, a blog and a profile
   (`never_roots`) are never roots. Otherwise the ground is circular and does not count: an error for
   `basis: grounded`, a warning for the other values of `basis`. A root with `pin_required` (a specification, a plan) needs a
   pin on every supporting link of a statement that reaches it.
3. **Roots are counted, not links.** Three retellings of one series are one root.
4. **Only `relies_on` and `derived_from` can ground a statement,** and `replicates` through its own data. A `derived_from`
   read from `hypothesis_source` shows where the idea came from and never grounds. `same` in a hub claim counts only
   through the member's own path to a root.

### 15.8 Checker rules

| Rule | Checks |
|---|---|
| K26 | marks: declared, closed, in both languages, not first in a block, not in generated text; a `field` exists |
| K27 | ids unique in the corner; retired ids not reused |
| K28 | no link in two places |
| K29 | pin format; with `enforce: error` every link has a pin, except a closed one |
| K30 | `basis` agrees with the grounds and with §15.7 |
| K31 | no id of a closed claim and no `(private finding)` in a public repository; a warning until the cleanup is finished |
| K32 | the marked sentence equals the text that was compared with its record |
| K33 | a date or a stage rests on the owner hub of that property (ADR-0013 D1) |

**Before a merge.** In a repository without CI, the merging agent runs `grounds-check` on the last commit of the branch
and records the result (ADR-0018 D9). Without a passing result (no errors) on the last commit there is no merge:
`python3 <ASRP_All_Memory>/tools/grounds.py check <repository>`; the script may also lie in the repository itself.

**What blocks.** Errors: a wrong form, K26–K29, K32, K33, and `basis: grounded` when no ground reaches a root (K30). A link to
a weak or a closed ground is a **finding**, marked for recheck: it is recorded, does not count and does not block.

## 16. Version 1.5 — features of a series and predictions (2026-12-24, ADR-0019)

Two optional things. Nothing is renamed or removed: a corner that passes 1.4 passes 1.5. Files that use neither may keep
their version; `grounds.yaml` stays at 1.4.

### 16.1 `knowledge/features.yaml`
Features of the study's **own** series. The key is `<series>/<outcome>`. A study describes its series; it does not rate
itself. Memory rates the strength of evidence (`strength`, ADR-0019 D2) in its own journal.

```yaml
standard: asrp-knowledge/1.5
corner: demo-corner
features:
  main/growth:
    outcome: {en: Growth after 7 days against control, ru: Рост за 7 дней против контроля}
    claims: [f-alpha]            # findings of this corner that state the effect
    design: {value: nonrandomised-experiment, source: "guide/METHODS.md:12"}
    control: {value: "yes", source: "guide/METHODS.md:14"}
    randomised: {value: not_reported, source: "guide/METHODS.md:14"}
    blinding: {value: none, source: "guide/METHODS.md:20"}
    sample: {value: 19, unit: donors, planned: "no", source: "data/table1.csv:1"}
    registration: {value: none, source: "guide/METHODS.md:5"}
    primary_outcome: {value: not_registered, source: "guide/METHODS.md:5"}
    interests: {value: authors_test_own_system, source: "README.md:30"}
```

| Feature | Values |
|---|---|
| `design` | the list of § 8 plus `nonrandomised-experiment` |
| `control`, `randomised` | yes · no |
| `blinding` | none · participants · assessors · both · broken |
| `sample` | a whole number, its `unit` (donors, not photographs) and `planned`: yes · no |
| `registration` | before_data · after_start · after_data, each with `url` and `data_collection_start` · none |
| `primary_outcome` | as_registered · changed · not_measured · not_registered |
| `interests` | independent · authors_test_own_system · funded_by_interested |

`not_reported` is allowed everywhere: it is a finding about the report, not a gap to be guessed. Its `source` names where
the value would stand. `replication` is never entered: memory reads it from its journal.

### 16.2 `prediction` on a premise
In `argument.yaml` (`standard: asrp-knowledge/1.5`) a premise may carry `prediction`:
- `posed`: before_data · after_data. `before_data` needs `registration: {url, date, data_collection_start}` with an outside
  service, dated before the start of data collection. GitHub does not count: the author can set a commit date.
- `criterion`: `came_true`, `failed` and `undetermined`, each `{en, ru}`. Together they cover every result.
- `resolves_when`: `{en, ru}`, the condition that allows a decision. Never a date.

A prediction that came true does not make a finding `proven`: it can have another cause.

| Rule | Checks |
|---|---|
| K34 | `features`: closed lists, a source for each value, a unit for `sample`; `claims` are findings of the corner |
| K35 | `prediction`: all three outcome rules are present; `posed: before_data` has an outside registration |
