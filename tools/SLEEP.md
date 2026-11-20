---
title: "SLEEP — the brain's recurring maintenance pass"
title_ru: "СОН — регулярный проход мозга"
type: moc
lang: en
status: verified
updated: 2026-11-20
---

# SLEEP — recurring pass (ADR-0005 D2 «сон»)

Give this file to an agent started in the repo ("выполни tools/SLEEP.md"). Suggested rhythm: weekly, or after new
material lands in `sources/`. Branch `sleep/<date>`; the owner merges. Subagents: Haiku for mechanics, Sonnet for
judgement; verifier ≠ writer.

## 1. Consolidate (mechanics, ~minutes)
```bash
python3 tools/learn.py --write                 # usage → weights, decay, promotion proposals (owner/proposals/promote-links.yaml)
python3 tools/weave.py --write                 # re-find co-mention synapses (needs sources/ + ~/.cache/asrp-memory-v2/ext)
python3 tools/coverage.py                      # new files in sources → registry rows with status `todo`
python3 tools/check.py --schema && python3 tools/check.py --cites
python3 tools/gen_views.py
```

## 2. Dream (Sonnet, judgement)
- **New material:** for every `todo` row in `tools/coverage/registry-dirs.tsv`, classify it the way phase 1 did (status, kinds,
  home). Write new facts with `origin: sleep:<date>` and a source path:line. Patents, money, legal matters, people and
  any first `external: ok` go to `owner/proposals/`.
- **Hypotheses:** take the top 30 weak links by weight that are not yet checked. For each, open the evidence. If a
  document states the relation, propose a strong link in `owner/proposals/promote-links.yaml`. If the link was refuted, set
  its weight to 0.05 and add `why: refuted …`.
- **Gaps:** neurons with no facts, pages whose `## Honest status` has open items, and facts with `checked` older than
  90 days on changing topics (patent stages, programmes, money). Re-check them against the source or ask the owner.
- **Non-obvious links:** pick 3 random pairs of directions and look for lineage, shared people, shared terms and
  shared dates (see the `why` fields in `brain/links/weak.yaml` for the style). Add weak links with a `why` and evidence on both sides.

## 3. Report
Append to `owner/QUESTIONS-FOR-OWNER.md` (patents and science: `owner/QUESTIONS-FOR-BANCHENKO.md`) (context, recommended answer, where it lives in memory) and add one line to
`log.md`. Answers from the owner go back as facts or decisions, plus a `log.md` line.

Never: personal data (rules/memory-policy.md), `sources/legal/data-dumps`, anything in `rules/excluded.yaml`, patient or medical data (oncology itself is allowed since 2026-11-20), crowdfunding,
client work.
