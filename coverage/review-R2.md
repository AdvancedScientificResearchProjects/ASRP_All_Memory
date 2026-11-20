# R2 — navigation / duplicates / docs audit (branch feat/memory-v2, read-only)

Method: cold start CLAUDE.md -> AGENTS.md -> START.md -> company.md; `tools/recall.py` on 11 questions.
`check.py --schema` passes (306 neurons, 834 facts, 55 pages, 0 errors), so the issues below are not caught by the linter.

## Question table
| # | question | reads | misled/blocked? |
|---|---|---|---|
| 1 | money / no revenue | CLAUDE, AGENTS, START, company.md (+ flows/money.md) | no. company.md "How it earns money" answers it. recall: asrp, flow-money OK |
| 2 | built on what (hyperbolic) | START, company.md, directions/hyperbolic-field.md | no. recall #1 = direction page, but #2 is asrp-science (via flows_to), noise |
| 3 | school/media/journal | START, company.md, directions/school-media-journal.md | no by hand. recall MISLEADS: returns asrp-media, then neurons `media`/`school` (no page, no fact), never the direction page or flows/media-to-school-to-journal.md (see #3) |
| 4 | eras 2017-2026 | company.md "Eras" | no by hand. recall puts legal-entities/business-ip above the era neurons; no era neuron has a page (see #8) |
| 5 | patent owners | START, company.md, directions/business-ip.md | recall ranks IONS first (wrong, no facts or home); projects/patent-portfolio.md absent from top 6 (see #4) |
| 6 | journal peer-reviewed? | START truth rules (answers in 1 read) | no. recall OK (asrp-science) |
| 7 | DOI of dream sync article | recall -> banchenko-dream-research, but the DOI is in facts/pub-dream-synchronisation.yaml | BLOCKED by recall: the `pub-dream-synchronisation` neuron is not in top 6; the top hit holds only "3 DOIs verified". Found only by grep |
| 8 | founder ORCID | recall -> denis-banchenko -> facts/denis-banchenko.yaml (0000-0002-1286-2981) | ok. But "founder" is ambiguous (3 founders; Kapustin has an ORCID too), nothing in START says so |
| 9 | rejected DARPA abstracts | recall #2 darpa-2026-abstracts (facts), company.md Eras 2026 | ok; recall shows `read: -` for darpa, no page, so facts are mandatory |
| 10 | drift open questions | projects/asrp-drift.md shows only oq-drf-1 and -5; facts/asrp-drift.yaml has oq-drf-1..5 | PARTLY misled: the page "Open" lists 2 of 5 and mixes in non-questions. Full list only in facts or views/open-questions.md |
| 11 | DAAT 2020 vs 2026 | company.md "Leads to" (weak link w=0.4), projects/hyperbolic-daat-crystal.md, facts/era-2020-school | ok but recall returns `daat-crystal` (no page) first; the 2020 auction fact is not surfaced (era-2020-school not in top 6) |
| 12 | tarot course + start | recall -> neuron `tarot` (name = 150-char garbage, no facts, no page) | BLOCKED on "when did it start". Only 2018-10-23 (copyright of a different thing, a beginners book/course) exists. The tarot-course repo 2026 dossier has no start date. Nothing says the answer is unknown |

## Findings

1. **MAJOR — Timeline is mostly noise.** 570 of 834 rows in `views/timeline.md` (and ru) are dated 2026-11-19/20, i.e. the as_of/check date, not an event date (e.g. "2026-11-19 Kazpatent has applications; no granted patents"). A user asking "what eras" sees 2026-11 as the busiest period. Fix: in `tools/gen_views.py` sort facts with `as_of` >= checked date into a separate "undated / snapshot" section, or exclude them from the timeline. Only emit rows whose date is a real event date.

2. **MAJOR — views/ru/open-questions.md is mostly English.** 18 of 101 rows are plain English (checked with a Cyrillic-ratio test) and the sampled rows look the same. These are claim bodies with no `say_ru`. The ru view also keeps English-only names (`Hyperbolic_Field_..._Study`). Fix: gen_views must fall back to a `claim_ru`, or label such rows "[EN]" and move them to the end. Add a lint that fails when a ru view row has < 5 Cyrillic characters. Also several ru rows are `Досье патентной заявки — ...` titles (see #6).

3. **MAJOR — flow, direction and moc neurons are link orphans, so recall cannot reach them.** 90 of 306 neurons have no strong or weak link. They include `flow-money`, `media-to-school-to-journal`, `media-to-journal`, `research-to-journal`, `content-to-platform`, `uap-media-to-study`, `school-media-journal`, `government-contracts`, `investors-non-equity`, `prp-happiness-formula-course`, all 14 social-channel neurons (tiktok-*, youtube-*, telegram-*, instagram-*, x-asrptech, pinterest-*, vk-planned), `ref-*` literature (laberge, voss, tononi, hameroff-penrose), `cultured-meat-*`, `sports-nutrition-cluster`, `seeds-agri-inputs-cluster`, `wirebee`, `saatchi`, `dohoo`, `va`, `vidrush`, `traktor-camp-6`, `auction-house-a/b`, `mjff-outreach`, `stanford-nolan`, `calendar-admin-stanford`, `asrp-group-ubo`. Effect: Q3 returns the wrong nodes. Fix: add strong links `school-media-journal part_of asrp`, each flow `describes` its two endpoints, `ref-*` `cites` or `informs` the studies they support, and social channels `channel_of` their project. Add a check "every neuron has >= 1 link or a home page".

4. **MAJOR — recall ranking defects.**
   - Q5 (patent owners): IONS is first; `patent-portfolio` and `fbhfs-patent` are missing. Add the alias "patent applications" and "applicants" to `patent-portfolio` and `business-ip`, and cap one-word org hubs (ions, darpa).
   - Q7: DOI query does not surface `pub-dream-synchronisation`. `rules/lexicon.yaml` needs "dream synchronisation/synchronization" -> `pub-dream-synchronisation` and `mnemonic-dream-synchronization`, plus a boost for neurons whose facts match "doi" when the query says DOI/ORCID/ISBN.
   - Q8: the query "ORCID of the founder" does not rank the fact `denis-banchenko.orcid` as a hit; the facts printed are three copyright facts.
   - Q10: ranks `drift-patent` above `asrp-drift`.
   - Q11/Q12: top hits (`daat-crystal`, `tarot`) are page-less, so `read: -`. Recall should print the fact files or a "no page" warning.

5. **MAJOR — Q12 is a dead end.** Neuron `tarot` has no facts and no home; the real tarot-course repo is mentioned only in `facts/arcanum12th-education.yaml` (`repo-tarot-course`, last push 2026-10-15). `banchenko-tarot-book-2018`, `banchenko-tarot-copyright` and `tarot` are three neurons for one topic (see #7). Fix: create `facts/tarot.yaml` with status `open`: "start date of the tarot course not documented; earliest dated item is the 2018-10-23 copyright of a beginners course", a `home`, and merge the three neurons under one home rule.

6. **MAJOR — garbage names in entities.yaml (the user's example, confirmed).** 14 neurons keep `Course dossier — …` or `Study dossier — …` names, `tarot` with ~150 characters: `ai-agents, artifacts, body-building, breathing-practices, communication-protocols, embedded-systems, extrasensory, finsler-geometry, lucid-dreams, microelectronics, robotics, rtos-embedded-os, security-ssh-debugging, tarot, global-forecasting-system, hyperbolic-platform`. `Patent dossier —` appears as `aliases` and in `name_ru` (`Досье патентной заявки — …`, `Досье курса — …`) and spreads into every generated view. Fix: rename to the actual course title (strip prefix and the "(репо …)" suffix), keep the repo in `aliases`. Cap `name` at 80 characters in `check.py`. Also names `Hyperbolic_Field_BloodPlasma_Study`, `Hyperbolic_Field_DAAT_Crystal_Study` etc. are repo slugs: give a human name (e.g. "DAAT crystal study (2026)").

7. **MAJOR — duplicated meaning (one home rule broken).**
   - `body-food-patent` (kind patent-application, name "US Copyright TXu002116250 — Body Food System"), `body-food-system` (concept) and `copyright-txu002116250` (ip-record) are three neurons for one 2018 copyright; `body-food-patent` has an application kind but the identifier is a copyright (violates "application != granted/copyright" semantics). Two have the same `ids.us_copyright`. Fix: merge into `body-food-system` + `copyright-txu002116250`, delete `body-food-patent`, relabel.
   - `daat-crystal` vs `hyperbolic-daat-crystal` (project page) vs `direct-sales-daat` vs era-2020 "Daat artifact": 4 homes for DAAT, which is exactly Q11. Mark one as home, the others `aliases/part_of`.
   - `tarot`, `banchenko-tarot-book-2018`, `banchenko-tarot-copyright` (see #5).
   - Same fact written twice: `asrp-llc-florida.filed-date` and `asrp-llc-florida.founded`; `copyright-*.registration` appears again in `.us-copyright-*`. Both show up in timeline and ru brief. Fix: `fold` duplicates with `supersedes`.
   - UOS: 5 near-identical facts (`phase0-status`, `phase0-verdict`, `state-table`...) in the newcomer brief.
   - `media` and `school` neurons ("material links") vs `asrp-media` / `arcanum12th-education`.

8. **MAJOR — no page for eras or for most organisations.** START promises "eras 2017→2026" but the only place is company.md (a long paragraph). Neurons `era-*` (6) and `darpa`, `ions`, `kazpatent`, `daat-crystal` have `home: null`, so recall prints `read: -`. Fix: add `directions/eras.md` (or `company.md#eras` anchor in `home:`) and set `home: company.md` for the 6 eras; give DARPA/IONS a small `projects/grants-and-programs.md` home (it exists, and its facts already cover it).

9. **MAJOR — stale v1 references in live files.**
   - `memory-policy.md:47`: "Preflight (читай `index.md` + нужное)" — `index.md` is gone. Fix: "читай `START.md`". Also review the rest of this file for "materials/", "log.md" rules.
   - `tools/verify-freshness.py` docstring line 5 "из materials/*.md" and line 16 `python3 scripts/verify-freshness.py` — the `scripts/` dir does not exist (the file lives in `tools/`); AGENTS.md also still refers to `scripts/check-cites.py`. Fix: `tools/…`; verify that CI `freshness.yml` uses `tools/`.
   - `tools/facts.py` is cited in facts (e.g. `hyperbolic-saccharomyces.s-sac-7` -> shown in timeline and 4 ru briefs) but does not exist. Fix: reword the claim or restore the tool.
   - Some `links/strong.yaml` sources (e.g. `ions`-adjacent line 135) are `materials/relations-ledger.md:1321`-style paths that no longer resolve (now `archive/v1/materials/...`). Fix: rewrite the prefix to `archive/v1/` or document in schema §5 that `origin: v1:` paths are resolved via REDIRECTS.
   - `entities.yaml` keeps `v1:`/`v1_extra:` `maps/…` fields on ~100 neurons — fine as provenance but they are also read by recall output? If not, drop them after 1 release.

10. **MINOR — AGENTS.md vs START.md.** AGENTS.md "Check" lists `scripts/check-cites.py` (absent), and `START.md`/CLAUDE.md say `ext/<repo>` is a path; there is no `ext/` directory (only a GitHub reference). Add one line "ext/ does not exist locally; use `sources/` or the GitHub repo" in the START "Deep detail" step; a cold agent will `ls ext` and fail.

11. **MINOR — page sections.** Every project/idea/flow/person/direction page has non-empty `## Built on` and `## Leads to` (checked all 55). Quality issues: `projects/asrp-drift.md` Built on uses `[[wikilinks]]` (not `[f:]`), while `Open` lists oq-drf-1 and oq-drf-5 only and puts "applicants are individuals" (a proven fact) under Open. Fix: list oq-drf-1..5 or point to `views/open-questions.md`; move the applicants line to Proven.
    `company.md` Leads to says weights "0.4" with no link-id; fine, but those two claims (school from 2020 courses, DAAT name) should link to `links/weak.yaml` entries by id so a reader can check them.

12. **MINOR — links.** Relative links in START.md, README.md, company.md and all 55 pages: 0 broken (checked markdown links; `[[wikilinks]]` all resolve to neuron ids). Only "broken" backtick path: `tools/facts.py` (see #9).

13. **MINOR — START.md ambiguity.** "founder" questions (Q8) and "company" questions have no pointer to people/; START "Map" lists `people/` but not the ORCID/DOI location. Add to START step 2: "IDs (DOI/ORCID/patent) -> `views/identifiers.md`". It exists and is the fastest answer to Q7/Q8.

14. **MINOR — views/ru quality (10 spot lines).** Translations are understandable and consistent where `say_ru` exists (e.g. "Заявители — изобретатели как физлица", "Медиа-лицензия РК..."). Defects: (a) ru title leaks "Досье патентной заявки — ПЛАТФОРМА НООГЕНЕТИЧЕСКОГО ИЗМЕРЕНИЯ РЕАКЦИЙ НА ИСКУССТВО" in all-caps; (b) `Hyperbolic_Field_..._Study — дрожжи` mixed names; (c) `Issue 1 «Hypothesis Supported»; README p=0.027...` untranslated EN in ru timeline; (d) two identical-meaning rows for the same event; (e) the newcomer brief includes "не входит в публичный рассказ" internal-only UOS facts under an external-safe heading (`external: ok|caveat` is set too loosely); (f) `⚠️` emoji marks caveats with no legend.

15. **MINOR — claims safety.** Newcomer brief contains `kapusta-money.c11-balance`, an internal DB metric, marked external ok. Audit `external: ok` for facts whose `say_en` start "Internal repository; not public" (asrp-media.repo-content-orchestrator-cursor shows such wording in ru timeline).

16. **CRITICAL — none found.** No broken start path, no contradictory truth rules (patent / peer review / revenue statements consistent across START, company.md, flows/money.md, facts). The nearest to critical is #3 plus #4: wrong or missing recall hits on Q3, Q5, Q7 and a dead end on Q12. These produce confidently wrong "I looked and found nothing" answers for a cold agent.

## Priority order
#3 and #4 (recall reach), #6 and #7 (names and duplicates), #1 and #2 (views), #5 (tarot), #9 (stale paths), then MINOR items.
