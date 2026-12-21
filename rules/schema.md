---
title: "Memory v2 schema — neurons, facts, synapses"
title_ru: "Схема памяти v2 — нейроны, факты, синапсы"
type: moc
lang: en
status: draft
updated: 2026-12-07
related: ["[[ADR-0005-memory-v2-brain]]", "[[ADR-0006-knowledge-corners]]"]
---

# Memory v2 schema (ADR-0005 D1–D2; phase 2 — finalised after the coverage inventory)

Machine-checked by `tools/check.py --schema`. YAML everywhere; EN canon; RU only in `*_ru` / `say_ru` fields.

## 1. Neurons — `brain/entities.yaml`
One list, one row per thing you can think about. `id` is stable, kebab-case, never reused.

```yaml
- id: fbhfs                       # stable key; old v1 slug if there was one
  name: Fractal Biomedical Hyperbolic Field System
  name_ru: Фрактальная биомедицинская система гиперболических полей
  aliases: [FBHFS, ФБСГП]
  kind: patent-application        # closed list below
  direction: hyperbolic-field     # id of a `direction` neuron (or null)
  status: active                  # active | planned | dormant | closed | refuted | unknown
  ids: {kz_patent: "2025/1095.1"} # closed key list = v1 AGENTS.md ids
  since: 2025                     # first documented year (YYYY or YYYY-MM-DD), null if unknown
  home: pages/projects/fbhfs.md         # story page, only if one exists
```

**`kind` (closed):** `company` · `legal-entity` · `direction` · `idea` · `concept` · `method` · `project` ·
`product` · `study` · `work` (article, course, book, talk, video, whitepaper) · `patent-application` · `ip-record`
(copyright, trademark, licence) · `person` · `organization` (institution, partner, funder, publisher) ·
`grant-application` · `event` · `era` · `channel` (site, social, media outlet) · `flow`.
· `finding` (one checkable statement owned by a knowledge corner; `id` = its global ID
`<corner>:<local-id>`, `home` = the corner's `knowledge/findings.yaml`; memory never edits it — ADR-0006 D1, D3,
[knowledge standard](knowledge-standard.md) §11). A source stays kind `work`.

Retired ids: a neuron folded into another keeps its id in the parent's `folded` list and in `rules/id-aliases.yaml`
(`id`, `folded_into`, `name`, `kind`); the id is never reused (ADR-0010 D3; `tools/check.py` verifies).

## 2. Facts — `brain/facts/<entity-id>.yaml`
Everything checkable about one neuron. A fact has exactly one home (ADR-0002).

```yaml
entity: fbhfs
facts:
  - id: fbhfs.applicants                 # <entity>.<short-key>, unique
    claim: "Applicants are individuals; the KZ LLP is only correspondence address and fee payer."
    status: proven                       # proven (document shows it) | stated (someone says so) |
                                         # open (unclear/contested) | refuted (documents contradict)
    source: sources/<submodule>/<file>.md:41
    also: [ext/<repo>/README.md:57]
    as_of: 2026-06-06                    # date the claim is true for
    checked: 2026-11-19                  # last check against the source
    external: caveat                     # ok | caveat | no   — may it be said outside
    say_en: "Patent applications are filed by the inventors as individuals."
    say_ru: "Заявки поданы изобретателями как физическими лицами."
    supersedes: null                     # id@date of the replaced version (history kept)
    origin: v1:materials/identifiers.md  # where the fact came from (migration audit)
    value: 2                             # optional (ADR-0012): headline number of the claim
    unit: applications                   # optional (ADR-0012): unit of value (USD, count, families, …)
```
Optional provenance fields ([ADR-0015](../decisions/ADR-0015-evidence-provenance.md), proposed) appear together on selected public facts.
`derived_from` is a non-empty list of distinct fact IDs or terminal references (`series:`, `doc:`, `doi:`).
`independent_sources` is the number of distinct study series reachable through those references, including negative results.
A document alone adds zero series. Absence means unassessed. External replication requires separate review.
`tools/gen_views.py` checks the graph against `brain/evidence.yaml` and generates the bilingual map and brief.

Rules: `proven` requires `source` with path:line of a primary document; `stated` names who states it;
`refuted` keeps the false wording in `claim` and the correction in `say_*`. Students' data, biodata, counterparty
personal data — never (rules/memory-policy.md).

## 3. Strong synapses — `brain/links/strong.yaml` (canon, curated)
```yaml
- {from: fbhfs, type: built_on, to: hyperbolic-field-theory, source: "path:line", status: proven}
```
**`type` (closed, 30):**

| type | meaning | typical from → to |
|---|---|---|
| `part_of` | belongs to | project → direction, study → project |
| `built_on` | depends on idea/result | project → idea, idea → idea |
| `grew_out_of` | historically emerged from | project → earlier project/era |
| `applies` | applies a method/concept | study → method |
| `tests` | is an experiment of | study → idea |
| `produces` | output | project → work/product |
| `describes` | text about | work → project/idea |
| `cites` | cites | work → work |
| `published_in` | venue | work → organization/channel |
| `authored_by` | author | work → person |
| `role` | person's role (role in `note`) | person → company/project |
| `member_of` | belongs to organisation | person → organization |
| `protects` | IP covers | patent-application → project/idea |
| `filed_by` | applicant/claimant | patent-application/ip-record → person/legal-entity |
| `holds` | holds asset/right/licence | legal-entity → ip-record |
| `operates` | runs | legal-entity → product/channel |
| `funded_by` | money came from | project/company → organization/person |
| `applied_to` | application to funder | grant-application → organization |
| `promotes` | channel/work advertises | channel/work → product/project |
| `teaches` | course teaches | work → concept/method |
| `flows_to` | knowledge/people/money move | direction → direction (flow id in `via`) |
| `supersedes` | replaces | anything → older same-kind |
| `same_as` | identity across names | entity → entity (merge candidate) |
| `contradicts` | documents disagree | fact/work → fact/work |
| `during` | happened in era | event/project → era |
| `supports` | evidence for | finding/work → finding/idea/study (ADR-0006 D3) |
| `undermines` | evidence against | finding/work → finding/idea/study |
| `qualifies` | narrows the conditions of | finding → finding/idea |
| `hypothesis_source` | gave the idea for — **not evidence** | finding/study → study/idea |
| `replicates` | independent repetition of the result | study/finding → finding |

`contradicts` stays for two documents that disagree with each other; `undermines` is directed evidence
against a claim. Labels used by imported study graphs map to this list through
[`rules/link-label-map.yaml`](link-label-map.yaml) (generated by `tools/build_label_map.py`; a label no rule
matches becomes weak `semantic`, never strong).

## 4. Weak synapses — `brain/links/weak.yaml` (hypotheses, never facts)
```yaml
- from: daat-2020
  to: hyperbolic-daat-crystal
  kind: lineage            # lineage | shared-person | shared-term | shared-date | co-mention | semantic | usage
  weight: 0.42             # 0..1, changed only by tools/learn.py
  confidence: medium       # low | medium | high — how sure the finder is
  why: "Same name and crystal concept in 2020 school materials and the 2026 study protocol."
  evidence: ["sources/...:12", "ext/...:30"]
  found_by: sleep:sonnet   # script:<name> | sleep:<model> | usage
  found_at: 2026-11-20
```

## 5. Usage — `brain/usage/log.jsonl`
One JSON line per finished agent task: `{"ts", "task", "nodes": [...ids], "files": [...], "helpful": [...ids]}`.
`tools/learn.py` turns co-usefulness into weights on weak synapses (decay half-life 60 days); proposes
weak → strong when a weak link was helpful ≥ 3 times (acceptance by verifier, owner for sensitive kinds).

## 6. Story pages — `pages/company.md`, `pages/directions/`, `pages/ideas/`, `pages/projects/`, `pages/flows/`, `pages/people/`
One page = one neuron that has a story (why it exists, what it is built on, where it leads). EN. Frontmatter:
```yaml
---
id: hyperbolic-field          # = brain/entities.yaml id (page path is that neuron's `home`)
kind: direction               # company | direction | idea | project | flow | person | era
title: "Hyperbolic field"
status: draft                 # draft | verified
updated: 2026-11-20
---
```
Rules: pages explain and connect; **every number, date, status or ID in a page cites a fact id** in the form
`[f:fbhfs-patent.applicants]` (check.py verifies the id exists and flags numbers without a nearby fact ref).
Every page has a `## Built on` and `## Leads to` section (strong links, plus weak ones marked "(hypothesis)").
Flows also have `## Evidence status`: `file` (a document shows the flow) / `self-report` / `claim only`.
No placeholders, no TODO. Unknown → say "not documented" and add an open fact.

## 7. Speech rules — `rules/speech.yaml`
`{id, pattern, unless, say, source}`; `tools/check.py FILE` flags sentences that break them (sites, articles,
decks before publishing). New rule = new row + source.

## 8. Sensitive writes — `owner/proposals/`
New facts about patents, money, legal status, people, or anything set `external: ok` for the first time, are
written with `external: no` and listed in `owner/proposals/<topic>.md` (fact id + one line why) until the owner says yes.

## 9. Visibility (schema 2.1, ADR-0009)
`visibility: public | internal | closed` — may this be **shown** (`external` is whether it may be **said**).
- Neuron: field of its row in `brain/entities.yaml`. Facts: top-level `visibility:` of `brain/facts/<id>.yaml` (default
  for all its facts) and/or per fact; a fact is never laxer than its file. Page: frontmatter. Link: derived = the
  stricter of its two ends.
- Placement: the public tree holds only `public`. `internal` and `closed` live in `private/` (submodule
  `ASRP_All_Memory_Sensitive`, `update = none`) with the same layout (`private/brain/…`, `private/pages/…`,
  `private/owner/…`, `private/rules/deny-terms.yaml`). Tools merge both trees when `private/` is checked out;
  public `views/`, `graph/`, `llms.txt` are built from the public tree only.
- A public page or fact points to a non-public fact only as `[f:private]` (no id, text or number; ADR-0008 A14 form).
- Defaults for new writes (ADR-0009 D6): public source + non-sensitive topic + no text leak + not a `person` → `public`;
  otherwise `internal`; money, contracts, company identifiers, grants, private persons → `closed`, written in `private/` only.
- A public record never names a closed source (ADR-0009 D9): a path or link outside `rules/public-sources.yaml` /
  `rules/public-repos.yaml` is written `closed ASRP materials`; the exact one is in `private/brain/closed-sources.yaml`
  (`tools/mask_closed_sources.py`). If the claim itself reveals closed material, the fact moves to `private/`.
- Facts other repos cite (ADR-0012): each public fact has a stable page anchor
  `docs/facts/<neuron>.md#<fact-id>` and the same record in `docs/data/memory.json` (fields in its `meta.fact_fields`).
  The id never changes; a new version names the old one in `supersedes`.
- A public amount needs `amount_public: true` on its fact; on a page, the line carries `<!-- vis:ok <fact-id> -->`.
- Check: `python3 tools/check_visibility.py` (V1 field = public in the public tree · V2 page refs public · V3 link and
  usage ends public · V4 leak patterns: identifiers, IBAN, cards, phones, e-mails except `info@asrp.tech`, contract
  numbers, amounts · V5 HMAC deny-list of closed terms, key `MEMORY_DENY_KEY` (no key: V5 skipped, owner decision 2026-12-21) · V7 no closed source path or link in a public fact, neuron or link) · `--selftest`. Blocking once
  `rules/visibility.yaml: enforce: true`.
