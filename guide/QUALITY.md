**English | [Русский](QUALITY.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Quality: lint, freshness and the agent eval

</div>

## Does a new agent find the right fact?

<div align="center">
<img src="assets/diagrams/eval-before-after.en.svg" width="100%" alt="Grouped bars of correct answers before and after: facts 99.1 to 99.1 percent, overview and projects 87.5 to 94.9, depth 95.8 to 95.8, all questions (52 before, 70 after) 96.8 to 97.1; false claims 0.0 to 0.0 percent; tool calls per question 6.70 to 6.60">
</div>

The goal of the navigability work: a new agent that is told only "go to asrp.memory" finds correct, source-backed context about ASRP on its own. It is measured on a golden set of <!--n:eval_questions-->70<!--/n--> questions, answered by a clean agent (`claude -p`, no memory and no history, read-only access to the repository).

| Group | Correct: before → after | False claims: before → after | Tool calls per question |
|---|---|---|---|
| Facts (<!--n:eval_questions_facts-->36<!--/n--> questions) | <!--n:eval_facts_before-->99.1<!--/n-->% → <!--n:eval_facts_after-->99.1<!--/n-->% | <!--n:eval_facts_false_before-->0.0<!--/n-->% → <!--n:eval_facts_false_after-->0.0<!--/n-->% | <!--n:eval_facts_calls_before-->6.85<!--/n--> → <!--n:eval_facts_calls_after-->6.58<!--/n--> |
| Overview and projects (<!--n:eval_questions_overview-->26<!--/n-->) | <!--n:eval_overview_before-->87.5<!--/n-->% → <!--n:eval_overview_after-->94.9<!--/n-->% | <!--n:eval_overview_false_before-->0.0<!--/n-->% → <!--n:eval_overview_false_after-->0.0<!--/n-->% | <!--n:eval_overview_calls_before-->5.29<!--/n--> → <!--n:eval_overview_calls_after-->6.44<!--/n--> |
| Depth: studies, patents, code (<!--n:eval_questions_depth-->8<!--/n-->) | <!--n:eval_depth_before-->95.8<!--/n-->% → <!--n:eval_depth_after-->95.8<!--/n-->% | <!--n:eval_depth_false_before-->0.0<!--/n-->% → <!--n:eval_depth_false_after-->0.0<!--/n-->% | <!--n:eval_depth_calls_before-->7.42<!--/n--> → <!--n:eval_depth_calls_after-->7.25<!--/n--> |
| **All <!--n:eval_questions-->70<!--/n--> questions** | **<!--n:eval_before_1-->96.8<!--/n-->% → <!--n:eval_after_1-->97.1<!--/n-->%** | **<!--n:eval_false_before-->0.0<!--/n-->% → <!--n:eval_false_after-->0.0<!--/n-->%** | **<!--n:eval_calls_before-->6.70<!--/n--> → <!--n:eval_calls_after-->6.60<!--/n-->** |

Main model of the measurement: Haiku, <!--n:eval_reps-->3<!--/n--> runs per question (<!--n:eval_runs-->210<!--/n--> runs); a cheap model is more sensitive to navigation.

## Lint

[`scripts/lint.py`](../scripts/lint.py) checks the curated layer. It only reports and always exits 0; with `--fix` it additionally appends orphans to cluster MOCs (the only mutating mode, explicit).

| Check | What it looks for |
|---|---|
| (a) | broken wikilinks: `[[x]]` pointing to a missing entity slug or file |
| (b) | orphans: an entity that no MOC links to |
| (c) | a missing `source:` on press and contract types |
| (d) | stale or inconsistent EN/RU pairs (a title without `title_ru`, a stale `updated` date) |
| (e) | `ids` keys outside the closed vocabulary of the schema |
| (f) | advisory: one external fact key in more than one writable registry (ADR-0002, "one home") |
| (g) | advisory: submodule passport keys and dead `source:` paths, when a submodule is initialised |

The CI workflow `lint.yml` runs it on every pull request and push to `main`, non-blocking (`continue-on-error`).

## Cross-file consistency

`python3 scripts/check-consistency.py` (stdlib, read-only) reads `materials/*.md` and `maps/**/*.md`. It exits 1 on hard conflicts: one application with filing dates more than a day apart across files; an application or KZ 37070 called granted without negation; a company that "owns/holds" a patent without negation or `[заявлено]`; the ASRP journal called peer-reviewed without negation. It prints soft warnings for IDs (patent, KZ number, DOI, OSF, BIN) used in maps but absent from `materials/identifiers.md`. Flags: `--quiet`, `--soft-only`, `--root DIR`. The registry is the truth, then the primary source. Test: `tests/test_check_consistency.py`.

## Freshness of external IDs

[`scripts/verify-freshness.py`](../scripts/verify-freshness.py) extracts external IDs from the `materials/` registries and checks the machine-verifiable ones against live registries (doi.org, Crossref, copyright.gov, Companies House): ALIVE, DEAD or UNVERIFIABLE-OFFLINE. It is read-only and never writes `last_verified` back. The weekly workflow `freshness.yml` (Monday 07:00 UTC, no secrets) opens an issue labelled `freshness` when a new dead ID appears.

## The eval harness

The harness is [`.eval/run_eval.py`](../.eval/run_eval.py); the golden set is [`.eval/golden.json`](../.eval/golden.json); summaries are in [`.eval/results/`](../.eval/results/).

- <!--n:eval_questions_facts-->36<!--/n--> factual questions (people, legal entities, patents, projects, publications, relations; some with traps on stale pages), <!--n:eval_questions_overview-->26<!--/n--> overview and project questions, <!--n:eval_questions_depth-->8<!--/n--> deep ones (study design and results, patent correspondence, the journal, code). Each has a reference answer, source paths and traps.
- The reference is removed from the tree while the agent runs. The judge is a separate model (Sonnet) that compares the answer with the reference: "correct" and "contains a false claim".
- "Before" is the previous run (`.eval/results/final-haiku.json`, 52 questions, Haiku x3); "after" is the current run (`.eval/results/after-meaning.json`, 70 questions = the 52 plus 18 meaning-layer questions M1-M18). The earlier pre-work baseline (78.2% on 52, state `78fc452`) is in [`investigations/2026-11-19-agent-navigability.md`](../investigations/2026-11-19-agent-navigability.md); run details: [`investigations/2026-11-19-meaning-eval-run.md`](../investigations/2026-11-19-meaning-eval-run.md).
- Sonnet, one run on <!--n:sonnet_runs-->52<!--/n--> questions after the work: correct <!--n:sonnet_correct-->94.2<!--/n-->%, false claims <!--n:sonnet_false-->1.9<!--/n-->%, <!--n:sonnet_calls-->4.27<!--/n--> tool calls per question.
- Share of answers that started from `index.md`: <!--n:eval_index_read-->63<!--/n-->% for Haiku and <!--n:sonnet_index_read-->54<!--/n-->% for Sonnet; the rest go straight to registries and dossiers on the hint in `CLAUDE.md` and answer correctly.

## What is still weak

- **DAAT Crystal.** Two of three correct for Haiku, a failure for Sonnet: the agent calls application `2025/1095.1` a "patent", and Sonnet took the number `KZ 37070` as an issued patent. The number occurs in the sources; its status is not settled in the memory.
- **The publication chain behind GFS.** Some answers omit Banchenko-Market as a link.
- **Ecosystem overview and the own DOI prefix.** One failure in three each; in the DOI question the reference is at fault: the agent found a third journal article that the reference lacks.
- One answer was counted as a failure because of a judge format glitch (the judge itself corrected the verdict to "correct").
