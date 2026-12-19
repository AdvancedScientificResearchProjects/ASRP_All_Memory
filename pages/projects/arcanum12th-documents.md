---
id: arcanum12th-documents
kind: project
title: "Arcanum12th school documents - the school's texts as a knowledge corner"
status: draft
updated: 2026-12-13
visibility: public
---

# Arcanum12th school documents (knowledge corner `arcanum12th-documents`)

**What it is.** The texts of the ASRP school [[arcanum12th-education]] (lectures, course fragments, essays, memoirs,
technical articles) with a machine-readable layer under knowledge standard 1.2 (content hub, ADR-0008). The texts stay
the canon; the corner records what each text says, what it rests on and how it links to other texts and to ASRP
research. Memory holds only the top layer: counts, the hub claims that passed a second agent's check, and links.
Everything here is `stated` and `external: no`: an agent wrote it and another agent checked it; no person has yet.

## The corpus in numbers
- Document records, findings (core and raw), record status, basis, sources and runs: [f:arcanum12th-documents.k-corpus].
- Evidence levels of findings and of the core: [f:arcanum12th-documents.k-evidence]. No finding of this corpus is
  above E1, and every teaching is E0 by rule: `proven` on the school's own text means only "the document really says
  this", never "this is true".
- Newer counts (2026-12-12, after the corner grew): [f:arcanum12th-documents.k-corpus-2026-12-12], evidence levels
  [f:arcanum12th-documents.k-evidence-2026-12-12]. Counts after the last partly source checks were recorded
  (2026-12-13): [f:arcanum12th-documents.k-corpus-2026-12-13], evidence levels
  [f:arcanum12th-documents.k-evidence-2026-12-13]; checks of attributions against the cited sources, by result
  [f:arcanum12th-documents.k-checks-2026-12-13]. Newest counts (2026-12-19, corner main at c7f83ad (same counts at 0e7df17) after its
  verification): [f:arcanum12th-documents.k-corpus-2026-12-19], evidence levels
  [f:arcanum12th-documents.k-evidence-2026-12-19]. The English file of the society-of-magi text is cut short and ends
  with a translation-tool error line [f:arcanum12th-documents.society-of-magi-en-truncated].
- Hub claims: how many passed, how many failed and stay open, how many memory routes to the owner instead of keeping
  as facts [f:arcanum12th-documents.k-claims].

## Main themes (passing hub claims only)
**The Magic system, as taught in the earlier school texts.**
- Castes: the basis of the doctrine shifts between texts, from axiom to brain anatomy to zodiac stages
  [f:arcanum12th-documents.kc-caste-basis-axiom-vs-anatomy].
- Earth as a conscious superorganism (Gaia), with a status that drifts from "proven hypothesis" to "axiom"
  [f:arcanum12th-documents.kc-gaia-conscious-planet]; peer-reviewed proof is said to exist elsewhere, with no journal
  named [f:arcanum12th-documents.kc-gaia-peer-review-deferred].
- The assembly point as the master variable of the teaching [f:arcanum12th-documents.kc-assembly-point-central]; the
  term is Castaneda's, the chakra scale and caste link are the author's additions
  [f:arcanum12th-documents.kc-assembly-point-castaneda-plus-chakras]; gradual vs sudden shifts are told differently
  [f:arcanum12th-documents.kc-assembly-point-gradual-vs-sudden].
- Seven bodies [f:arcanum12th-documents.kc-seven-bodies]; brains linked into one planet-wide system
  [f:arcanum12th-documents.kc-planet-wide-brain-sync]; the Totem and earthquake teaching told the same way twice
  [f:arcanum12th-documents.kc-totem-earthquake-consistent].

**How the teaching argues.** Missing evidence and critics are explained by suppression or ignorance
[f:arcanum12th-documents.kc-critics-explained-by-suppression]; key mechanisms are deferred to the author's other
articles and courses [f:arcanum12th-documents.kc-mechanisms-deferred-to-own-articles]; Castaneda is the outside author
the corpus leans on most [f:arcanum12th-documents.kc-castaneda-most-named-outside-author]; one memoir series measures
its events against Lazar's account [f:arcanum12th-documents.kc-lazar-reference-point]. The corpus gives two
incompatible figures for how far Magic is ahead of science [f:arcanum12th-documents.kc-magic-lead-2000-vs-8000-years].

**ASRP research retold.** The chakra-gland map of the crystals and chakras article is stated in the article's own
voice [f:arcanum12th-documents.kc-chakra-gland-map]. The two earlier statements about the "time as medicine" essay and
the crystal-EEG reading were dropped from the corner registry after its 2026-12-19 verification and are no longer facts.
The two articles are not set against each other here (memory hold B).

**How ASRP is presented.** ASRP is described differently from text to text
[f:arcanum12th-documents.kc-asrp-self-description-varies].

**Technical articles.** Agent decomposition "improved quality" with no metric
[f:arcanum12th-documents.kc-decomposition-without-metric]; the LM Studio guide exists twice with the same unmeasured
claim [f:arcanum12th-documents.kc-lm-studio-guide-twice]; the electronics lessons rest on unidentified sources
[f:arcanum12th-documents.kc-electronics-lessons-unsourced].

## What the corpus rests on
The teaching rests on the author's own voice, his other articles and courses, Castaneda for vocabulary and an unnamed
tradition; definitions and history rest on encyclopedia pages; real papers are named and used by analogy. Source
resolution (resolved, probable, unresolved) is in [f:arcanum12th-documents.k-corpus]; the basis split of the core
(retelling vs own text) is in [f:arcanum12th-documents.k-evidence].

## Bridges to research
- Record-level links from document records to research corners, by relation, strength and target corner:
  [f:arcanum12th-documents.k-bridges]. Most are thematic; no school text retells an ASRP study by name.
- Strong links memory takes from passing claims: the research hub and the DAAT crystal, hyperbolic platform and UAP
  studies qualify or undermine statements of this corpus (`brain/links/strong.yaml`, content-corner block). A
  retelling of a study is never counted as support for it (ADR-0008 D5).

## Known limits
- Agent-written and agent-verified; human spot check pending (ADR-0006 D8). Failed hub claims are leads, not findings,
  and are not in memory.
- Sources used by the core are mostly not appraised: appraisal of named works belongs to the research corners.
- Personal data, funding, valuation and legal-entity content were removed from the corner in a privacy sweep.
- The corner lives on an unmerged branch of its repository; the `sources/knowledge/arcanum12th-documents` pin does
  not contain it yet, so the fact sources resolve only after the pin is bumped.
- A passing claim about paid offers and prices is with the owner, not here (`owner/proposals/content-corners-2026-12-09.md`).

## Built on
- [[arcanum12th-education]] - the school whose texts these are (part_of).
- The research corners that qualify or undermine its statements: [[research-hub]], [[hyperbolic-daat-crystal]],
  [[hyperbolic-platform]], [[uap-reverse-engineering]].

## Leads to
- [[media-documents]] - the same outside figures (Castaneda, Lazar) and the assembly point recur in passing claims of
  both corpora, and both meet one UAP research claim (hypothesis, weak link).
- [[school-media-journal]] - the direction this corpus belongs to.
