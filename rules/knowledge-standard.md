---
title: "ASRP knowledge standard — sources, findings, arguments in a knowledge corner"
title_ru: "Стандарт знаний ASRP — источники, выводы, аргументы в уголке знаний"
type: moc
lang: en
status: draft
version: 1.1.0
updated: 2026-12-07
related: ["[[ADR-0007-knowledge-standard-1-1]]", "[[ADR-0006-knowledge-corners]]", "[[ADR-0005-memory-v2-brain]]", "[[ADR-0003-research-method]]"]
---

# ASRP knowledge standard v1.1.0

Decided by [ADR-0006](../decisions/ADR-0006-knowledge-corners.md). This file is the single place that
states the format. Machine form: JSON Schemas in [`rules/knowledge/`](knowledge/). Checker:
`python3 tools/check_knowledge.py <corner-repo>`.

**Scope.** A *knowledge corner* is a repository that keeps its own knowledge: a study repository, the
research hub; later media and school. asrp.memory reads corners. It never writes to them (ADR-0006 D1).

## 1. Terms

| Term | Meaning |
|---|---|
| Source | A work the corner rests on: article, report, dataset, book, patent application, our own experiment. |
| Finding | One checkable statement, taken from a source with a verbatim quote. |
| Argument | The corner's thesis and the premises that hold it up, each resting on findings. |
| Run | One batch of agent work, with its inputs, outputs and models (replaces Hierarchy receipts, ADR-0006 D8). |
| Global ID | `<corner>:<local-id>`, e.g. `hyperbolic-daat-crystal:f-lai-2012-eeg`. `<corner>` is the hub slug of the repo. |

## 2. Layout in a corner

```
knowledge/
  sources.yaml        # every cited work and every work a finding rests on
  findings.yaml       # findings, both axes, evidence with quotes
  argument.yaml       # thesis → premises → findings
  runs/<run-id>.yaml  # one file per agent batch
  files/<source-id>/  # downloaded full texts (Git LFS), only where the licence allows
```

Every YAML file starts with `standard: asrp-knowledge/1.1` (1.0 is still accepted) and `corner: <corner>`.
Findings may be split by document into `knowledge/findings/<part>.yaml` (ADR-0007 D4); ids stay unique in the corner.
The hub corner may add `knowledge/claims.yaml` (§12).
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
      - {finding: "banchenko-dream-research:f-sync-366", relation: hypothesis_source}
    falsifiable_by_en: "…"
    falsifiable_by_ru: "…"
    assumptions_en: ["…"]
    assumptions_ru: ["…"]
```
`relation`: `supports` · `undermines` · `qualifies` · `hypothesis_source` (A gave the idea for B; not evidence).

## 8. Closed lists

- `source.kind`: article · preprint · book · chapter · dataset · patent-application · report · thesis ·
  web · internal-experiment · own-publication · other
- `finding.type`: observation · correlation · causal · mechanism · prediction · definition · method ·
  null-result · review-statement
- `design`: rct · cohort · case-control · case-series · case · observational · simulation ·
  literature-review · expert-opinion · theoretical · n/a

## 9. Runs — `knowledge/runs/<run-id>.yaml`

```yaml
run_id: run-0001
date: 2026-12-07
corner: hyperbolic-daat-crystal
step: extract             # sources | extract | mechanical | semantic | adversarial | spot-check
models: {main: claude-sonnet-5-5}
prompt_version: knowledge-extract/1.0
inputs:  [{path: "docs/LITERATURE.md", sha256: "…"}]
outputs: [{path: "knowledge/findings.yaml", sha256: "…"}]
counts: {sources: 0, findings: 41}
notes: "…"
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

**Claim registry (hub only)** — `knowledge/claims.yaml`:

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
