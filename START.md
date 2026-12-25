---
title: "START — the ASRP company brain"
title_ru: "START — мозг компании ASRP"
type: moc
lang: en
status: verified
updated: 2026-12-21
---

# START — the ASRP company brain

This repo is the memory of **ASRP (Advanced Scientific Research Projects)** (shown publicly as the [ASRP memory map](README.md)): research, school,
media, journal, patents and business, as **neurons** (things), **facts** (checkable statements with sources) and
**synapses** (links), from 2017 (by the owner's statement; no registration document for that year is cited, see `pages/company.md`) to 2026. Read this page, then answer in ≤ 3–4 reads.

<a id="route"></a>
## How to answer a question (do this)
**Date an answer by the fact's `as_of`** (the date or period the statement describes), not by `checked` / the review date on
the card and not by the date of this repository's build.

One route: **question → page → fact**. Open the page for the kind of question, follow the fact link next to the
number or statement (`[f:<id>]` on pages, the linked fact id in generated views), and quote the fact (its status, source and `say_en`/`say_ru`), not the page.

| Question | Open | Then |
|---|---|---|
| What is this thing or term? | [`pages/definitions.md`](pages/definitions.md) ([RU](pages/definitions.ru.md)) · [`pages/glossary.md`](pages/glossary.md) | the `[f:<id>]` after the sentence |
| What does a direction state, and how far up the evidence ladder is it? | [`pages/directions/`](pages/directions/README.md) (section "Evidence ladder") · [`views/evidence-map.md`](views/evidence-map.md) | the fact in the ladder row |
| How was one study done: design, sample, registration, raw data, repeats? | [`pages/projects/`](pages/projects/README.md) (section "Study card" on study pages) | the fact in the card row |
| What does published research outside ASRP report on the topic? | [`pages/context/`](pages/context/README.md) ([RU](pages/context/README.ru.md)) | the DOI in the row; the ASRP side has its `[f:<id>]` |
| What is happening with project or channel X now? | [`views/current-state.md`](views/current-state.md) ([RU](views/ru/current-state.md)) | the row answers: state, date, one sentence; the last cell opens the fact |
| When did it happen, and what is the documentary record of a statement? | [`pages/chronology.md`](pages/chronology.md) · [`views/evolution.md`](views/evolution.md) | the fact in the event row |
| What is planned, and what result would count? | [`pages/research-agenda.md`](pages/research-agenda.md) ([RU](pages/research-agenda.ru.md)) · [`views/hypotheses.md`](views/hypotheses.md) | the registration draft it links |
| What is open or refuted? | [`views/open-questions.md`](views/open-questions.md) (open) · [`views/claims.md`](views/claims.md) (rows with status `refuted`) · [`views/corrections.md`](views/corrections.md) (per release) | open: the fact link in the row; refuted: the row gives source path:line — find the fact in `brain/facts/` |

A fact link opens `docs/facts/<neuron>.md#<id>` (generated card: status, source, date, wording allowed outside); the record
itself is `brain/facts/<neuron>.yaml`. For one audience there is a ready brief of facts marked for outside
use (`external: ok|caveat`; keep the caveats): `views/briefs/<audience>.md`, for example media, partner, grant, patents, student,
factcheck, data (the investor brief awaits legal review). The full list is the table under "Start here" in [`README.md`](README.md).
If no page covers the question, use the three steps below.

1. **Whole-company / "how does X relate to Y" / "what is built on what"** → read [`pages/company.md`](pages/company.md), then the
   direction page it points to (`pages/directions/`). Or run `python3 tools/recall.py "<question>"` (the tools need PyYAML: `pip install pyyaml`) — it ranks the neurons,
   pages and facts to read and shows the link path between them.
2. **A specific number, date, ID, status** → `brain/facts/<neuron-id>.yaml` (find the id in `brain/entities.yaml` by name/alias,
   or `grep -ril "<term>" brain/facts/`). Each fact has `status`, `source` (path:line), `as_of`, `external`, `say_en/say_ru`.
   `as_of` dates the answer (see the top of this section); `checked` is when the source was last opened (`docs/data/memory.json` calls the same date `last_verified_at`).
3. **Exact wording / deep detail** → open the fact's `source` (`sources/...` = submodule — if the folder is empty:
   `git submodule update --init --checkout --depth 1 sources/<x>` (some submodules are private and need access; `rules/public-sources.yaml` lists the public ones). Study repositories are submodules inside the Research Hub: for `sources/research-hub/studies/<study>/...` run the command for `sources/research-hub` first, then `git -C sources/research-hub submodule update --init --checkout --depth 1 studies/<study>`; `ext/<repo>/...` = NOT a folder here: the GitHub repo github.com/AdvancedScientificResearchProjects/<repo> (`gh`/clone to read),
   the patent registry is public: [ASRP_Patents_Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub),
   submodule `sources/legal/patents-hub` — patent applications (not patents) filed by researchers as individuals; counts
   and stages: `brain/facts/kazpatent.yaml`; closed material is kept in a separate private repository and is not linked).

**Search tips.** Search the brain, not the whole tree: `grep -ril "<term>" brain/facts/ pages/company.md pages/directions/ pages/ideas/
pages/projects/ pages/flows/ pages/people/ brain/entities.yaml`. `sources/` is large — grep them only on a known path.
Read the page/fact files recall points to; recall's output is a pointer, not the answer.

## Map
Top level: `pages/` (story pages, read these) · `brain/` (neurons, facts, links, usage log) · `views/` (generated EN/RU:
[catalog](views/catalog.md), [claims](views/claims.md), [open questions](views/open-questions.md), [briefs](views/briefs/)) ·
`rules/` · `tools/` · `decisions/` · `sources/` (primary documents). **This is the public tree** (ADR-0009): only `public`
records. Internal and closed records (and `owner/`) live in `private/`, the closed submodule — absent for most readers.
README, `llms.txt`, index pages, `docs/` (except `docs/agents/`, `docs/VERIFY*.md` and `docs/preregistration/power.py`, written by hand) and the nav regions of pages are generated: `python3 tools/build_public.py` (ADR-0011); it also refreshes `brain/vnext/`, the generated v-next copy of `brain/facts/` (ADR-0014, do not edit).

| path | what |
|---|---|
| `pages/company.md` | the whole picture: 3 idea cores, entities, people, eras 2017→2026, money, directions |
| `pages/directions/` | direction pages + generated index (`README.md`) |
| [Research agenda](pages/research-agenda.md) · [RU](pages/research-agenda.ru.md) | Proposed thresholds, aggregate checks and [registration drafts](docs/preregistration/README.md) |
| [`pages/context/`](pages/context/README.md) | research context per topic: what ASRP states, what published research with a DOI reports, the gap (EN + RU) |
| [`pages/definitions.md`](pages/definitions.md) · [`pages/glossary.md`](pages/glossary.md) · [`pages/chronology.md`](pages/chronology.md) | reference pages: entities, terms, dated events — each line with its fact |
| [`views/evidence-map.md`](views/evidence-map.md) · [`views/evolution.md`](views/evolution.md) | generated: which facts rest on which evidence; documentary history of statements |
| `pages/ideas/` `pages/projects/` `pages/flows/` `pages/people/` | story pages: what it is, built on, leads to, honest status, how to say it outside |
| `brain/entities.yaml` | all neurons: id, name, aliases, kind, direction, status, ids, home page |
| `brain/facts/<id>.yaml` | all checkable facts, one home each |
| [`docs/data/memory.json`](docs/data/memory.json) · [`docs/data/memory.jsonld`](docs/data/memory.jsonld) | generated: all public neurons, facts and links as one file (JSON; JSON-LD). Large; skipped by searches that honour `.ignore`, open by path |
| `brain/links/strong.yaml` | curated links (closed types: built_on, part_of, grew_out_of, filed_by, …) |
| `brain/links/weak.yaml` | **suggested links** (weight, why, evidence) — hints where to look, never facts |
| `rules/speech.yaml` | what must not be said outside, and the honest wording |
| `decisions/` | owner decisions (ADRs) |
| `private/` | closed module (submodule): internal/closed facts, `owner/` questions and proposals |
| `rules/schema.md` | the format of everything above |

## Truth rules (non-negotiable)
- Fact `status`: **documented** (stored as `proven`: a document says so, not that it is true) · **stated** (someone says so) · **open** · **refuted**.
  Never write "proven" / "доказано" about a documented fact. *Source support* on a card says whether the cited sources carry the claim; "not checked" is part of the answer.
  Say "stated"/"not documented" when that is the status. Weak links are never evidence.
- Patents: **application ≠ granted**; applicants are **individuals**, not an ASRP entity; never "company patent".
  ASRP.science is ASRP's **own imprint**: the journal states it is peer-reviewed; no review records are documented. No clinical validation exists.
- Consistency is by design: each number/date lives in ONE fact; pages cite it. `python3 tools/check.py --schema` checks
  schema, fact refs and PII; `--cites` checks source lines; text mode applies `rules/speech.yaml` (granted, 'valid'
  application, company patent, peer-reviewed, LLP holds, clinically validated, landing counters).
- Before writing text for outside (site, article, deck, grant): `python3 tools/check.py <file>`; use `say_en/say_ru`
  of facts with `external: ok|caveat` only. A fact card or export line that starts with **"Not for outside use"** is a fact
  with `external: no`: read it to understand, do not quote it or its numbers outside. A card that starts with
  **"Original claim refuted. Correction —"** marks the original claim as refuted and then shows the correction; the disputed
  original wording stays in the fact's YAML record (`claim`). The correction with its marker may be quoted outside only if
  that fact is `external: ok|caveat`. ASRP's own list of changes (`views/corrections.md` and, from release 2026.12.1 on, `docs/data/changes/`) also shows
  facts with `external: no`, in the restricted wording: you may link to such an entry, not quote it.
- Never store or repeat personal data (students, participants, biodata, counterparties' details). See `rules/memory-policy.md`.

## After your task (this is how the brain learns)
Give the answer first. Then, **only if you are allowed to write files**, append one line to `brain/usage/log.jsonl`
(read-only sessions skip this silently — never end with a note about it):
`{"ts":"YYYY-MM-DD","task":"<short>","nodes":[<neuron ids you used>],"helpful":[<ids that actually answered it>]}`.
Found a new fact or link? Write it with the `status` its source supports, the source (path:line) and `origin: agent:<date>`; a public `stated` fact also needs `provenance: {author, publisher, archive}` (schema §2); patents/money/legal/
people → `private/owner/proposals/` (see schema §8). Check: `python3 tools/check.py --schema`.
