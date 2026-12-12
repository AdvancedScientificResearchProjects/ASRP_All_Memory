---
title: "Deep study 2026-12-12: verified results and items awaiting the owner"
title_ru: "Глубокое исследование 2026-12-12: проверенные результаты и что ждёт решения владельца"
type: proposal
lang: en
status: draft
updated: 2026-12-12
---

# Deep study of the content corners and studies, 12 December 2026

## Кратко по-русски

Что сделано. 38 направлений проверки («плоскостей») по пяти группам: источники, цепочки утверждений, числа,
взгляд извне, вопросы владельца. Каждый результат писал один агент, проверял другой (проверяющий ≠ автор). В
документ попало только то, что проверяющий пропустил; где он исправил формулировку, взята исправленная;
отклонённое выброшено. Всего проверено около 3 350 пунктов (из них 1 018 ссылок статей на источники).

Насколько можно верить. Второй слепой проверяющий перепроверил 240 случайных пунктов. Согласие с первым
проверяющим: 89 % (212 из 238). Явные ошибки первого проверяющего: по источникам около 1 % (1 из 120), по
цепочкам и плоскостям около 2 % (1 из 60, 1 из 58); по «дрейфу» формулировок согласие только 72 %, эти метки
надо читать как «верно примерно 7 раз из 10». Все агенты были субагентами под ролевыми контрактами иерархии
ASRP Agents Hierarchy, без квитанций иерархии.

Главное (подробно в разделе 2):
- Плазма крови: на сайте «подтверждено на 7 пациентах, p = 0,027»; на деле лучший прогон 11 из 19, точное
  p = 0,024, после поправки на 15 сравнений 0,34; буква B всегда означала канал 19; формулировку
  репозиторий снял 2026-11-19, сайт — нет.
- Регистрация «до сбора данных» для плазмы и дрожжей не подтверждается датами (донор 01 — за день до регистрации;
  файл пререгистрации дрожжей закоммичен после фотографий).
- Дрожжи «+83 %» держатся на 2 из 3 циклов и одном отчёте; 8 копий в 4 исследованиях восходят к нему.
- Статья о синхронизации снов: «−33 %» на деле −22,6 %, «×2,5» на деле ×2,62 (×2,13 на записанный сон);
  статистических тестов в работе нет.
- Префикс DOI 10.66082: 4 записи, 0 журнальных статей; записи журнала нет ни в Crossref, ни в OpenAlex, ни в DOAJ.
- 191 случай, когда текст ниже по цепочке меняет утверждение исследования (сильнее — 67, статус выше — 49);
  главный источник — живой сайт; в 39 случаях страница просто старше оговорки исследования (обновить, а не
  «раздула»).
- Из 1 018 ссылок на источники: подтверждено 158, отчасти 253, противоречит 15, проверить нельзя 531.

Что решить (раздел 4): формулировки о заявках на патенты; заметки об этике и регуляторике; цифры
иерархии агентов; поправка к схеме — результат проверки «partly» («отчасти»); 178+ непринятых исправлений
метаданных источников; правки текста, которые можно сделать сегодня. Ни по патентам, деньгам, юридическому,
этике и людям выводов здесь нет — только списки.

---

Paths: `run/` = the run folder `_wt/kc/run/` (outside the repositories); `RH/` = `asrp.research-hub`;
`K/` = the corner clones in `_wt/kc/` (school, media, press, ecosystem, code); `AH/` = `ASRP_Agents_Hierarchy`
at commit 5430ed4d. Lines in the corner clones move (other agents rewrote the corners during the run). Digests
that this document condenses: `run/deep/synth/{sources,chains,numbers,outside,owner}.md`.

**Process note, stated once.** Every agent behind this study (readers, writers, verifiers, red team, second
blind checker, digest writers, and the writer of this document) was a subagent under a role contract of the ASRP
Agents Hierarchy. None had a hierarchy receipt.

## 1. What was done and how reliable it is

Rule used everywhere: a result counts only if its verify file passed it; a verifier correction replaces the
original; rejected items are dropped (named once as "rejected on check"); items with no verify entry are
"unverified" and are not used as conclusions.

| Group | Planes | Items checked by a verifier | Passed |
|---|---|---|---|
| sources | 32 reading batches + attack on "supported" + second blind check | 1,018 attributions; 57 attack points; 30 blind-check points | 943; 42; 30 |
| chains | drift (14 studies), circular support, contradictions, number consistency, translations | 484 hops (+23 qtdsa items); 38; 69; 30; 34 | 354 (+21); 30; 65; 18; 26 |
| numbers | 8 statistics, 6 reproduction, 1 evidence plan | 473; 256; 52 | 419; 213; 35 |
| outside | 6 science, landscape, publication record, chronology | 485 (+14 ordering problems) | 429 (+14) |
| owner | patent wording, ethics-regulatory, hierarchy claims, plans vs done, courses, terms | 65; 66; 29; 49; 40; 37 (+173 quotes) | 60; 63; 28-29; 47; 35; 33 (173 of 173) |

Sources: `run/deep/synth/sources.md:11-13`, `chains.md:12-16`, `numbers.md:15-158`, `outside.md:9-19`,
`owner.md:13-20`. Hierarchy-claims category counts do not add up in its verify file (`owner.md:22`): read as
approximate.

**Measured verifier error rate** (second blind check, 240 items drawn with seed 20261212;
`run/deep/planes3/second-blind-check.yaml`, verify passed 30 of 30; summary `synth/sources.md:119-146`):

| Stratum | Agreement with first verifier (95 % interval) | Clear first-verifier errors |
|---|---|---|
| source readings | 112/120 = 93 % (87-97) | 1/120 = 0.8 % (0.1-4.6), up to 2.5 % |
| drift hops | 43/60 = 72 % (59-82) | 1/60 = 1.7 % (0.3-8.9), up to 6.7 % |
| other planes | 57/58 = 98 % (91-100) | 1/58 = 1.7 % (0.3-9.1) |
| all | 212/238 = 89 % (85-92); fully blind 146/171 = 85 % | 3 clear errors in 27 disagreements |

Plain reading: source-reading verdicts are right about 9 times in 10 on agreement and about 97-99 times in 100 on
clear error; drift labels about 7 times in 10 (a floor: the second checker was shallower there). Weakest strata:
"caveat lost" or "scope widened" drift labels, 5 of 11 agreement. Blinding was imperfect (18 items not blind, 49
partly blind).

**Limits that apply to everything below.**
- Outside literature was read mostly as abstracts, not full texts; searches were limited (OpenAlex,
  ClinicalTrials.gov, Cochrane, arXiv mostly not run). Absence of a hit is not proof of absence.
- Pages were fetched through tools that return summaries; Medium, ResearchGate and several publisher pages gave
  403 and were not opened. 531 of 1,018 source attributions could not be checked at all.
- No raw per-person data exist for the dream, Inspira-X or plasma studies; frames and paid model panels are absent
  for agriculture and yeast, so pixel-to-number steps are unverified; only downstream statistics were re-run.
- Two reproduction runs (forecasting, agriculture) re-ran scripts copied from the statistics planes: they show the
  scripts execute, not an independent derivation.
- Writers' evidence grades were dropped; no E-grade from ADR-0006 is assigned here.
- Holds in `run/hierarchy/memory-holds.md` (debates A, B, C) were respected; nothing here concludes on them.

## 2. Findings that matter most

Each is a verified result; numbers are with their locator. Arithmetic and provenance only: none of this says
whether any treatment, device or forecast works.

1. **Plasma p-value.** The site sentence "confirmed across 7 patients with p = 0.027" rests on one blinded model run,
   11 of 19 triplets. Exact one-sided binomial p is 0.0241, not 0.027; after Holm over a family of 15 it is 0.34.
   Letter B is always channel 19 in the prompt, so "prefers a letter" cannot be told from "prefers a channel".
   Sources: `RH/studies/hyperbolic-blood-plasma/reports/2026-03-14_cv-ml-analysis/report_en.md:233`;
   `RH/studies/hyperbolic-blood-plasma/knowledge/findings.yaml:227`, `:367`; `run/deep/planes/stats-hyperbolic-blood-plasma.verify.yaml`.
2. **Plasma timeline.** Report of 2026-03-14 called the signal "suggestive but inconclusive"; the site captured
   2026-04-13 says "confirmed"; the repository withdrew the significance wording on 2026-11-19; the site was
   unchanged on 2026-12-09 (`run/deep/planes/chronology.yaml`, problem 3; `synth/outside.md:159`).
3. **Plasma clot drop.** The channel-19 figures (-37 % clot count, -42 % area, 2026-02-25) come from 7 of 14 photos
   where the detector found zero clots; in 6 of those 7 the human label says clots are present. No test stands
   behind the figures (`RH/studies/hyperbolic-blood-plasma/original_research/scripts/cv_analysis/segment.py:588-599`;
   `.../reports/2026-02-25_ai-analysis/report_en.md:75-76`). The English site page gives these figures to channel 19,
   the Russian page to channel 21 (see also content-corners 2026-12-09, item 1.5).
4. **Registration dates.** Plasma: OSF registration 2026-01-25, first donor session 2026-01-24
   (`RH/knowledge/claims.yaml:353-354`). Yeast: the registration text was first committed 2026-06-10, after
   photographs of 2026-04-19 to 04-22, and already contains a result (`RH/knowledge/claims.yaml:355-358`). The site
   still says protocols were registered before data collection.
5. **Yeast "+83 %".** Rests on 2 of 3 cycles (`RH/studies/hyperbolic-saccharomyces/reports/2026-06-09_density-analysis/report_en.md:190`);
   fields within a dish correlate (ICC 0.762, about 40 effective observations); at cycle level (n = 2) p = 0.22. An
   independent blob counter keeps the order but gives +51 %. Eight hub-claim copies in four studies go back to this
   one report (`report_en.md:79`, `:160`; copy at `RH/studies/hyperbolic-daat-crystal/README.md:657`).
6. **Dream-synchronisation paper numbers.** Printed "-33 %" lucid dreams is -22.6 % (62 to 48); printed "x2.5" group
   dreams is x2.62 raw (21 to 55) and x2.13 per recorded dream; 366 dreams (164 to 202, +23 %) from 8 dreamers; the
   study prints 0 tests; a plain exact test on 164 vs 202 gives p = 0.053 before any correction for clustering
   (`RH/studies/banchenko-dream-research/dream-synchronization/raw/banchenko-dream-synchronization.pdf` p.7, p.9;
   `RH/studies/banchenko-dream-research/knowledge/sources.yaml:124`).
7. **Lucid-dream induction paper.** 18 volunteers, 11 dropped out, 7 completed; the line "Of the remaining 11
   participants, 7 completed" is the paper's own error (`RH/studies/banchenko-dream-research/knowledge/files/asrp2023induction/paper.txt:351`,
   `:370`, `:449`). 7 of 18 = 39 % (95 % interval 17-64 %). Independent best field rate for the leading technique:
   16.5 % of mornings (PMC7379166).
8. **Forecasting paper (2024).** R² = 0.111 is not reproduced from the ten printed rows (OLS gives 0.187, p = 0.21;
   write "not reproduced from the printed rows", not "wrong"); 158 dreams said analysed, 86 + 34 + 16 = 136 in the
   printed groups; direction calls 6 of 10 while "always up" scores 9 of 10
   (`RH/studies/global-forecasting-system/knowledge/files/asrp2024forecasting/paper.txt:427-670`). Per hold A, this
   is not "no predictive value": the design is too small to decide (power 0.06-0.33 for r 0.1-0.5).
9. **Agricultural frames.** 52 frames (34 control, 18 treated) sit in two contiguous file-number blocks; dropping 5
   post-hoc-chosen treated frames moves area fraction to p = 0.35 (random drops do that in 0.4 % of draws)
   (`RH/studies/hyperbolic-agricultural/reports/2026-07-03_pattern-embedding-analysis/report_en.md:6`, `:55-57`).
   The 13 trial group folders hold no data (`RH/studies/hyperbolic-agricultural/README.md:39`), while the ecosystem
   writes "Field trials (Day 4+)" (`K/ecosystem/knowledge/findings/ecosystem.yaml:1535`; roadmap marks it NOT
   VERIFIED, `K/ecosystem/docs/ROADMAP.md:93`).
10. **DAAT crystal.** No human-subject data yet (`RH/studies/hyperbolic-daat-crystal/README.md:39`); the OSF address
    given as the registration (`README.md:40`) resolves to a user account with 0 public registrations (API check
    2026-12-12; private or embargoed cannot be ruled out). The primary test pools two wearing sites (power 0.29-0.40
    pooled vs 0.49-0.65 sternum only; `docs/STUDY_DESIGN.md:101`).
11. **Inspira-X article arithmetic.** Table 1 percents are change over the before value, Table 3 change over the
    midpoint; "19.11 %" (quality of life) matches no formula; Table 4 SpO2 cannot be a split of the 77
    (`asrp.research-hub/journal/documents/documents/inspira-x/content.en.md:63-68`, `:97-101`). No raw data and no
    analysis code exist (`RH/studies/inspira-x/guide/EVIDENCE.md:17`).
12. **Own DOI prefix.** 10.66082 holds 4 items: 1 database and 3 datasets, 0 journal articles, no ISSN; no journal
    record in Crossref, OpenAlex or DOAJ; the repository records no reviewer, editor or review report
    (`RH/journal/documents/guide/JOURNAL.md:23`). Hold C: this says none is documented, not that none happened.
13. **Wrong identifiers in circulation.** The school site shows 10.17605/OSF.IO/BKFHX for both dream synchronisation
    and forecasting; the forecasting registration is EM9SF. The ecosystem whitepaper gives an OSF project DOI as a
    journal-article DOI (`K/ecosystem/whitepaper/README.md:28`, `:63`; `K/ecosystem/docs/RESEARCH_AND_IP.md:89`).
14. **Drift on the way out.** Of 354 verified downstream restatements of 14 studies: 124 unchanged, 39 on pages
    older than the study's later caveat (update stale pages; not inflation), 191 changed: strength raised 67, status
    upgraded 49, caveat lost 22, scope widened 20, new claim with no origin 16, number changed 11
    (`synth/chains.md:22-33`). The live product site is the main place where wording goes beyond the study.
15. **Self-published grade.** Ecosystem documents grade a self-published pilot as "Article (journal-published)" and
    say "All published in journals" (`K/ecosystem/whitepaper/README.md:57`, `:61`); the Inspira-X study has said
    "self-published" since 2026-07-15.
16. **Plans written as working things.** Of 49 plans: 27 not started, 13 partly, 7 cannot tell. GMS and the exchange
    have no code (`K/code/asrp.gms-core/README.md:25`, `K/code/asrp.exchange-core/README.md:25`) while the site
    speaks in the present tense (`run/live/products-live.yaml:61`); ASRP.art sensing is a mock returning a random
    mean (`run/code/art-tech-core.md:55`) and the "three experts" on the page are test accounts.
17. **Circular support.** 18 of 19 citation cycles are among 8 school documents on castes and artifacts that cite
    each other, with no outside root (`K/school/knowledge/claims.yaml:9`); 1,844 chains cross 3 or more layers with
    only ASRP text in them; no outside source is used in more than 4 places (`run/deep/planes3/circular-support.yaml`).
18. **Source readings.** Of 1,018 attributions, after correction: 158 supported, 253 partly, 15 contradicted, 49 not
    in the text read, 531 not checkable. "Supported" means the source says what the article says it says, not that
    the claim is true. A red team attacked the supported pool: 39 of 156 downgraded to partly, none overturned.
19. **Contradicted attributions (15 stand)**, for example: element 115 named in 2016, not 2015
    (`K/school/documents/how-i-found-my-way-home-or-events-that-change-us-forever-part-seven/content.en.md:35`); a 2018
    paper cited as "confirming" earlier civilisations says it strongly doubts any existed (arXiv:1804.03748); a
    "2014 study by American scientists" is from a Dutch university; the Gaia hypothesis called "proven". Full list:
    `synth/sources.md:50-65`.
20. **Broken translations.** The school crystals article's EN file is the Russian text, and its only statement of
    limits for the EEG study exists only in RU (`.../crystals-and-their-possible-interaction-.../content.ru.md:139`);
    the "society of magi" EN file stops at line 50 with a model refusal ("The content provided does not match the
    required format.") (`K/school/documents/the-society-of-magi-a-fragment-of-the-artifacts-course/content.en.md:50`).
21. **Stale hub counts.** Media hub says 1,109 findings, files hold 1,280; press 483 vs 822; school 2,235 vs 2,504
    (`K/media/knowledge/hub.md:13`, `K/press/knowledge/hub.md:18`, `K/school/knowledge/hub.md:24` against each
    `manifest.yaml:6`).
22. **Study restated nowhere.** QTDSA appears in none of the six downstream layers; it says itself "No hardware has
    been built, no firmware written and no measurement data collected" (`RH/studies/qtdsa/README.md:76`).
23. **Outside literature, abstract level.** Where neurofeedback trials have a real sham arm the specific effect
    mostly vanishes (13 trials, 520 people; adult triple-blind n = 118, p = 0.168). No independent test of torsion,
    hyperbolic or scalar emitters on biology was found in 5 PubMed queries. A registered multi-lab precognition test
    gave 49.89 % over 37,836 trials against 50 % chance (`RH/studies/global-forecasting-system/knowledge/files/kekecs2023/paper.txt:859`).
    Searches limited; see section 3.4.

## 3. Per plane: short verified results

### 3.1 Sources (`synth/sources.md`)
- Readings, 32 batches: school 681 checked / 632 passed; media 192 / 175; press 104 / 98; ecosystem 41 / 38.
- Most material "partly": a brain-model paper has about 31,000 neurons, not "14 thousand"; a media article says a
  market paper gives "no method, figure or result", but the paper has three valuation approaches and a table (money
  figures not copied); a crystal-EEG paper (touch only, no test, no sham, n = 20) is retold more strongly (hold B: no
  efficacy reading).
- 4 cited en.wikipedia pages now return 404 (re-checked 2026-12-12); the claims hold on the Russian pages.
- Rejected on check: 7 reader "contradicted" verdicts lowered; 1 attribution dropped as invalid; 5 attack downgrades
  reversed.

### 3.2 Chains (`synth/chains.md`)
- Drift per study, verified hops: forecasting 44, platform 37, dream research 36, drift 28, UAP 28, GMS 29, plasma 26,
  Inspira-X 26, DAAT 25, art 24, agriculture 20, emitter programs 16, yeast 15, QTDSA 0. Drift files miscounted
  their own totals in several studies; only verifier counts are used.
- Contradictions: 69 pairs, 65 passed (17 "cannot both be true", 22 inside one layer, 17 stance only, 7 dated or
  scoped, 3 resolved, 3 undecided). Also: ecosystem "~1M viewers" for one video vs 27K views for the whole channel
  (`K/ecosystem/knowledge/findings/media-and-channels.yaml:79`, `:146`).
- Number consistency: 46,232 numeric mentions, 278 candidate pairs; of the top 150, 1 documented conflict (DOI
  10.15761/JBN.1000134 issued 2022 in Crossref, 2023 in memory; already recorded in
  `brain/facts/pub-lucid-dreaming-induction.yaml:68`), the rest rounding, date of statement or different objects.
- Translations: 104 first-class RU/EN pairs; Inspira-X RU "Клиническая апробация" became EN "Clinical Validation";
  organisation name rendered three ways in EN; a reincarnation abstract adds "scientifically verified" in EN only.
- Rejected on check: 130 drift hops, 8 circular-support items, 4 contradiction pairs, 12 number items, 8 translation
  items.

### 3.3 Numbers (`synth/numbers.md`)
- Statistics planes, all "pass with corrections": dream research 62/76; forecasting 48/54; agriculture 45/46;
  plasma 52/63; DAAT 68/74; yeast 51/57; Inspira-X 46/52; QTDSA 47/51 (QTDSA holds no data: design numbers only,
  14 of 21 agree with its own tools, 0 disagree).
- Reproduction planes: yeast "pass with corrections" (972 images re-run identically, report tables reproduce);
  five others "fail" for fixable reasons (scripts reported as reproduced that exit 1, copied scripts, one
  privacy slip). Four study test suites fail 1 of 6 tests because `tools/tree.py` does not list `knowledge/`.
- Plasma reproduction: the stored probe file is trained on all labelled photos, so it cannot stand in for the
  leave-one-set-out result, which has no code in the repository; stored repeat runs disagree (one model identical on
  14 of 19 triplets, another on 9 of 19).
- Evidence plan: 35 of 52 passed; the verified part is used in section 5.
- Rejected on check (selection): "41 % is a coding artefact"; "effective sample is 4-5 dreamers"; "threefold rise";
  GFS 158 as the headline sample size.

### 3.4 Outside (`synth/outside.md`)
- Art and body: a 2021 scoping review (DOI 10.1136/bmjopen-2020-043549) has 14 studies, 13 with lower self-reported
  stress; a 2026 registered report (PMID 42085467, 42 women) found no differences across four conditions (p = 0.38).
  The one matched-placebo crystal trial found (PMID 40855750, 138 adults) found anxiety fell only among believers,
  regardless of crystal; no sham-controlled HRV trial of a worn crystal was found.
- Lucid induction: a 35-study review says no technique was verified to work reliably (PMID 22841958); 7 relevant
  independent works are not in the hub source lists.
- Shared dreaming: no independent test of ASRP-style dream synchronisation was found in a limited search; the one
  group-dreaming item is a 7-person preprint.
- Weak fields: yeast results in the literature point both ways; the crystal study's 396 µT is computed at full
  amplifier power, not measured (`RH/studies/hyperbolic-daat-crystal/knowledge/findings.yaml:2933`); the plasma
  repository holds 101 photographs from 7 donors and no clotting-time data.
- Landscape: 35 comparable organisations (27 opened); the strongest regulatory tier among those checked is one
  device with an FDA premarket approval (P230024).
- Publication record: six external journal articles, none in DOAJ, Crossref cited-by 0 each; one paper is volume 6,
  2022 in Crossref and "Volume 8", 2023 in its PDF (`RH/studies/banchenko-dream-research/knowledge/files/asrp2023induction/paper.txt:3`, `:18`).
- Chronology: 110 of 111 events and 14 of 14 ordering problems confirmed. Forecasting page: from the first capture
  (2024-10-13) items marked "Came true" for events that began earlier; no capture shows a forecast dated before its
  event. Art study README listed a DOI publication 19 days before the first DOI existed.
- Rejected on check: all writers' E-grades; wrong author list for one drug trial; "only one regulatory-grade
  comparator".

### 3.5 Owner planes (`synth/owner.md`)
- Courses: 223 lessons in 15 courses, all with text; every course states its own boundary (not medical, no
  guaranteed result). Russian text about 366,000 words (the earlier 686,700 was wrong).
- Terms: 75 terms, 173 quotes all found; agreement with standard meaning yes 29, partly 13, no 21, single source 12.
  `rules/lexicon.yaml` covers 15 of 75 terms; duplicate keys заявк, курс, кристалл. The hub glossary defines the
  p-value wrongly (`RH/studies/hyperbolic-saccharomyces/guide/GLOSSARY.md:35`).
- Plans vs done, hierarchy, patent wording, ethics: listed as decisions in section 4.

## 4. Decisions asked of the owner

Lists only; no conclusion is drawn on patents, money, legal matters, ethics or people. Each item has a recommended
answer.

1. **Patent wording (applications, not grants).** Verified: no grant is documented for any filing family; the newest
   status is the cabinet snapshot of 2026-07-14 (`brain/facts/kazpatent.yaml:4`, `:18-21`). Of 131 mentions, wording
   says more than the record in 58 and partly in 18 (`run/deep/planes/patent-wording.yaml`, flags_grouped). A company
   is named as holder or filer in 8 places where the record names natural persons. Incoming numbers 413554 and PCT
   412362 are shown as if they were patent numbers; the PCT application was deemed withdrawn 2026-05-12. One FBHFS
   filing has three different dates on the site. The site counts 7 national applications (6 documented; a 7th is
   open, `brain/facts/body-food-system.yaml:49-54`) and 2 US copyright registrations (4 on the register).
   *Recommended:* approve one wording sweep using `rules/speech.yaml` ("patent application No. ..., stage ...";
   applicants are the inventors as individuals); remove "Total Patents".
2. **What the application texts cover.** For five filings the opened application text is narrower than the public
   wording (for example the FBHFS text has 0 hits for blood, yeast, seeds or agriculture,
   `brain/facts/fbhfs-patent.yaml:208`). *Recommended:* describe each filing only by its own title and claims.
3. **Ethics and regulatory notes** (not legal advice; `run/deep/planes3/ethics-regulatory.yaml`):
   a. Plasma study (7 donors): the protocol requires consent, but no consent document is in the repository and no
      ethics review was found by keyword search.
   b. Dream track 1: consent is one sentence, no ethics body named (`paper.txt:347-349`).
   c. DAAT crystal: ethics approval is required before enrolment; version 2.0 is a draft.
   d. Treat, cure and "clinically validated" wording on the live site (no clinical validation is documented), and health and ability wording in school and
      media texts (items 40-65), sit beside general rules of the kind those rules address.
   e. A school article calls a vaccine preservative methylmercury; the cited page says ethylmercury.
   f. A media interview carries a cancer-treatment sentence in RU only (`ru:26`).
   g. Inspira-X "Clinical Validation" title for a 77-person before/after pilot with no control group.
   *Recommended:* add consent and ethics status to each study README (document or "not obtained"); take down
   treat, cure and validation wording until a review is documented; correct item e.
4. **Hierarchy figures** (`AH/README.md`). 846 agents; 820 labelled TOOL_EXECUTION_VERIFIED, a label written after a
   function passes its own built-in example; independent review not run for 514; 673 own a distinct algorithm
   (README:252 says every agent does); routing drops the request text and runs a built-in example; the
   MISSING_EXPERTISE test fails; README:115 says 833 sealed, the seal covers 837. *Recommended:* correct the README
   to these counts and do not cite "verified agents" outside; keep valuation figures out of memory.
5. **Schema amendment: add a "partly" check result.** `check.result` allows consistent, contradicted, unconfirmed,
   not_checked, not_comparable (`rules/knowledge-standard.md:194`); the import maps 253 "partly" readings to
   "unconfirmed" (`run/deep/integrate/media/integrate.py:41`), which loses the difference between "source supports
   half" and "no source read". *Recommended:* yes, by an ADR amending standard 1.2 (schema changes go through ADR),
   then re-run the idempotent import.
6. **Metadata corrections of sources not yet applied** (readers proposed, verifiers did not rule): school 178 notes,
   51 open attributions, 32 passed items with no place (`run/deep/integrate/school/out/open.yaml:2`, `:616`, `:782`);
   media 10 proposals (`run/deep/integrate/media/curated.yaml:323`); ecosystem 5 not applied
   (`run/deep/integrate/ecosystem/integrate.py:450`). *Recommended:* one verifier pass that re-opens each work, then
   apply only what it confirms.
7. **Wording fixes that can be made today** (neutral, each traced to a source line):
   a. Plasma: "7 donors, best single run 11 of 19, exact p 0.024, letter B fixed to channel 19, clotting not
      measured".
   b. Registration: drop "registered prior to data collection" for plasma and yeast, or give the dates.
   c. Dream synchronisation: -22.6 % (not -33 %); x2.13 per recorded dream (x2.62 raw).
   d. Induction paper: "11 dropped, 7 completed" (not "remaining 11").
   e. Forecasting: "R² 0.111 not reproduced from the printed rows"; "printed parts sum to 136; 22 of 158
      unaccounted"; school-site DOI EM9SF, not BKFHX.
   f. ASRP.science: "not independently peer-reviewed; review not documented" (hold C wording).
   g. Ecosystem: correct the OSF-as-journal DOI, "journal-published" grade, "All published in journals", "Field
      trials (Day 4+)", the plasma "published" tick (`K/ecosystem/docs/ROADMAP.md:91`).
   h. School: replace the crystals EN file with a translation that keeps the limits line; complete the "society of
      magi" EN file; fix the 15 contradicted attributions (`synth/sources.md:50-65`).
   i. Corner hubs: update finding counts in the media, press and school hub.md.
   j. Hub glossary p-value row.
   *Recommended:* yes, as pull requests in the corner and hub repositories; memory follows by re-import.
8. **DAAT registration link** (`RH/studies/hyperbolic-daat-crystal/README.md:40`) points to a personal OSF account.
   *Recommended:* replace with the registration DOI if it exists, or say "registration not public".
9. **Statements about people and attribution.** Birthplace of a historical physician (two articles), one retraction
   record, attribution of interview answers, surnames inside path strings of the patent-wording plane.
   *Recommended:* leave out of memory until you rule item by item.
10. **Run-folder hygiene.** A study copy with participant names, flagged by a verifier
    (`run/deep/planes3/repro-banchenko-dream-research.verify.yaml:47`), is no longer present (checked 2026-12-12); a
    full study clone remains in `run/deep/planes3/repro-global-forecasting-system/study_clone`. *Recommended:* delete
    study copies from the run folder after each run.
11. **Import of verified candidate facts** (`run/deep/synth/*.facts.yaml`). A first batch of 33 neutral facts was
    imported afterwards in a separate commit (origin `agent:2026-12-12`, `external: no`); the rest is not written.
    *Recommended:* import only neutral items, after a verifier who did not write them; nothing on owner topics.

## 5. Evidence plan: smallest next steps, in order

The order "wording first, plasma second" is a judgement from material already held, not a measured result
(`run/deep/planes3/evidence-plan.verify.yaml`). Effect sizes in the plan are assumptions.

1. Make the wording fixes in 4.7 (no data needed).
2. Plasma, no new samples: publish the stored verdicts with the fixed letter map and per donor; then re-run the blind
   model test with letters randomised per triplet on the stored photos. With 19 triplets and a true rate of 0.50,
   power is 0.32; 58 triplets are needed. A donor-level study needs 34 donors at d_z 0.5 (41 with Bonferroni).
3. Yeast, no new samples: report at cycle level; blind re-count of the 398 stored 100x fields; five cycles are
   underpowered unless the ratio is about 1.5 with run SD about 0.15.
4. Agriculture: publish the 52 frames with labels; record capture times; interleave arms on the trays.
5. Inspira-X: release per-person before/after data and name the test; a controlled study needs 64 per arm at d 0.5.
6. DAAT crystal: make the registration public; the move to N = 34 is already in the draft v2.0 amendment
   (`STUDY_DESIGN.md:21`, `:28`); registered N = 20 gives power 0.565 at d_z 0.8.
7. Dream research: release per-person counts; a matched dream study needs 12 to 18 groups under stated assumptions.
8. Forecasting: keep a sealed, dated forecast log; a Brier-score test needs about 300 to 600 independent questions,
   1,000 or more with clustering (`planes/stats-global-forecasting-system.yaml`).
9. Sources: one verifier pass over the 178+ open metadata notes; re-open the 403 pages; read full texts where only
   abstracts were read.
10. Searches not yet run: OpenAlex, ClinicalTrials.gov, Cochrane for each study topic.

Items 3 to 14 of the evidence plan's own ranking have no item-level verify entry beyond the sample sizes: they are
proposals, not results.

## 6. Not done

- No live site, OSF page, Kazakh patent register (down), Patentscope or Espacenet (403) re-read for this document;
  newest patent status is 2026-07-14.
- No full texts for most outside literature; no PDF page images, table OCR or graphs.
- No raw per-person data exist to test; no paid model panels, cell segmentation or deep-network features were run.
- Hierarchy: full 401-file test sweep, seal signature and independent Monte-Carlo not run.
- Ethics: Kazakh and EAEU rules not opened; COPE blocked; most PDFs not opened; 4 ethics items unverified.
- Money: valuations, crowdfunding goals, prices and fees not reviewed or copied.
- The companion summaries of the 8 statistics planes were never written; three plane files (landscape,
  science-shared-dreaming, number consistency) are not valid YAML and were read through their md and verify files.
- Number consistency below rank 150 and 431 second-class translation pairs were checked by script only.
- When this document was written nothing was in `brain/`; the 33 neutral facts came in the next commit. The dream-sync
  "17 % to 27 %" item was dropped: its verify entry failed (stats-banchenko-dream-research item 11).
- The writer of this document did not re-run any script; it relied on the five digests, opened the underlying
  verify and integrate files where a line was unclear, and re-read a few repository lines.
