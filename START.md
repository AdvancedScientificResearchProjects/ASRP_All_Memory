---
title: "START — the ASRP company brain"
title_ru: "START — мозг компании ASRP"
type: moc
lang: en
status: verified
updated: 2026-12-21
---

# START — the ASRP company brain

This repo is the memory of **ASRP (Advanced Scientific Research Projects)**: research, school,
media, journal, patents and business, as **neurons** (things), **facts** (checkable statements with sources) and
**synapses** (links), from 2017 (the LLC filing, see `pages/company.md`) to 2026. Read this page, then answer in ≤ 3–4 reads.

## How to answer a question (do this)
1. **Whole-company / "how does X relate to Y" / "what is built on what"** → read [`pages/company.md`](pages/company.md), then the
   direction page it points to (`pages/directions/`). Or run `python3 tools/recall.py "<question>"` — it ranks the neurons,
   pages and facts to read and shows the link path between them.
2. **A specific number, date, ID, status** → `brain/facts/<neuron-id>.yaml` (find the id in `brain/entities.yaml` by name/alias,
   or `grep -ril "<term>" brain/facts/`). Each fact has `status`, `source` (path:line), `as_of`, `external`, `say_en/say_ru`.
3. **Exact wording / deep detail** → open the fact's `source` (`sources/...` = submodule — if the folder is empty:
   `git submodule update --init --checkout --depth 1 sources/<x>`; `ext/<repo>/...` = NOT a folder here: the GitHub repo github.com/AdvancedScientificResearchProjects/<repo> (`gh`/clone to read),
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
README, `llms.txt`, index pages, `docs/` and the nav regions of pages are generated: `python3 tools/build_public.py` (ADR-0011).

| path | what |
|---|---|
| `pages/company.md` | the whole picture: 3 idea cores, entities, people, eras 2017→2026, money, directions |
| `pages/directions/` | direction pages + generated index (`README.md`) |
| [Research agenda](pages/research-agenda.md) · [RU](pages/research-agenda.ru.md) | Proposed thresholds, aggregate checks and [registration drafts](docs/preregistration/README.md) |
| `pages/ideas/` `pages/projects/` `pages/flows/` `pages/people/` | story pages: what it is, built on, leads to, honest status, how to say it outside |
| `brain/entities.yaml` | all neurons: id, name, aliases, kind, direction, status, ids, home page |
| `brain/facts/<id>.yaml` | all checkable facts, one home each |
| `brain/links/strong.yaml` | curated links (closed types: built_on, part_of, grew_out_of, filed_by, …) |
| `brain/links/weak.yaml` | **hypotheses** of links (weight, why, evidence) — hints where to look, never facts |
| `rules/speech.yaml` | what must not be said outside, and the honest wording |
| `decisions/` | owner decisions (ADRs) |
| `private/` | closed module (submodule): internal/closed facts, `owner/` questions and proposals |
| `rules/schema.md` | the format of everything above |

## Truth rules (non-negotiable)
- Fact `status`: **proven** (shown outside as *documented*: a document says so, not that it is true) · **stated** (someone says so) · **open** · **refuted**.
  Say "stated"/"not documented" when that is the status. Weak links are never evidence.
- Patents: **application ≠ granted**; applicants are **individuals**, not an ASRP entity; never "company patent".
  ASRP.science is ASRP's **own imprint**: the journal states it is peer-reviewed; no review records are documented. No clinical validation exists.
- Consistency is by design: each number/date lives in ONE fact; pages cite it. `python3 tools/check.py --schema` checks
  schema, fact refs and PII; `--cites` checks source lines; text mode applies `rules/speech.yaml` (granted, 'valid'
  application, company patent, peer-reviewed, LLP holds, clinically validated, landing counters).
- Before writing text for outside (site, article, deck, grant): `python3 tools/check.py <file>`; use `say_en/say_ru`
  of facts with `external: ok|caveat` only.
- Never store or repeat personal data (students, participants, biodata, counterparties' details). See `rules/memory-policy.md`.

## After your task (this is how the brain learns)
Give the answer first. Then, **only if you are allowed to write files**, append one line to `brain/usage/log.jsonl`
(read-only sessions skip this silently — never end with a note about it):
`{"ts":"YYYY-MM-DD","task":"<short>","nodes":[<neuron ids you used>],"helpful":[<ids that actually answered it>]}`.
Found a new fact or link? Write it as `status: stated` with source + `origin: agent:<date>`; patents/money/legal/
people → `private/owner/proposals/` (see schema §8). Check: `python3 tools/check.py --schema`.
