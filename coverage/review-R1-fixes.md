# R1 fixes (memory-writer, FIX step)
Checks at end: check.py --schema 0 errors/0 warnings; losscheck 0 uncovered; briefs EN+RU 0 speech-rule violations. Not committed.

1  axionetic c1-national: status stated, external caveat; say = filed 2025-06-20, formal exam 2025-09-17, current status unconfirmed (absent from 2026-07-14 cabinet); "valid" removed everywhere (grep clean). Speech-rule regex was already fixed by orchestrator.
2  hyperbolic-blood-plasma s-blp-6 say_ru := correction. Class fix: for all 56 `S-*` ledger facts with status stated/open/refuted, say_ru was "claim - verdict": now only the verdict part kept (2 without separator left: s-jrn-6, s-inx-6, both open).
3  axionetic applicants: README has no applicant table; fact now stated/caveat, cites correspondence-log:148,235 (letters from the 3 individuals), :70 (first filing by Banchenko alone), :219 (TOO = fee payer). 3 filed_by links -> stated, source log:148. asrp-too c15-applicants rewritten per application (FBHFS/Biophotonic README tables, GFS:37, Drift:139-140, Inspira, Axionetic) -> stated/caveat.
4  c19-data split: proven part (7 patients, 101 images, 33 samples, 2026-01-24..02-07; README:21-24, wording "participants") + new stated fact c19-data-unlocated (19 triplets / 5 donors / one operator not located). s-blp-1, data-collection, comparative-llm re-sourced to lines that show them (cv-ml report:169,231; OPEN.md:30 for p=0.024 as new proven fact comparative-llm-p-exact). check.py now errors on proven + note "not located/not found".
5  kazpatent no-granted-patents -> stated (absence in corpus, as_of 2026-07-14); say_en no longer "ASRP has patent applications"; same for documented-count and mf14-8patents.
6  c15-applicants: external caveat, per-application `also` lines, Inspira-X part open (inspira-x-patent.applicants status open, external no: README:62 lists the TOO as applicant).
7  c15-no-assignment / no-assignment-document -> stated, as_of 2026-06-06, "no assignment document known as of June 2026".
8  neiry executed-paid / paid-to-founder -> stated (registry self-record, no receipt). funded_by links were already non-proven after downgrade rule.
9  alexander-ovsyannikov neuron+facts renamed patron-lead-tier (unnamed, $100k stated, external no); entities/REDIRECTS updated; its 8 weak links removed. aleksandr-gromyko orcid-email-initials fact deleted.
10 orchestrator (gen_views filter); no change by me.
11 orchestrator stripped; added check.py rule rejecting ext/documents/backups and /raw_data in source/also/evidence.
12 strong links: filed_by sources re-pointed to applicant-table lines (FBHFS 76-78, GFS 37, Biophotonic 108-110, Drift 139-140); every other proven link whose source is not sources/|ext/ (fact ids, v1:, fill:, page paths, 61 links) -> stated. check.py errors on proven link without sources/ext source and on proven fact with v1: source.
13 kapusta-money built_on gfs-patent removed (contradicts refuted c11-rating).
14 4 inverted refuted facts fixed (claim = false wording; say = correction): drift cabinet-date, axionetic cabinet-date-2025-11-08, asrp-uk reinstatement-claim-refuted, asrp-too holds-portfolio-stated-not-fact. Also gfs.c14-broad (claim was the true statement; private-key detail removed from say).
15 strong-link types: protects(ip-record->project) x4 -> describes (copyrights stated); published_in work->project x4 -> produces flipped; self-loop and asrp-art filed_by llc deleted; applied_to retargeted to funders (forge-tokyo-programme new org neuron, techstars, allosta-partners, darpa; project in note); fbhfs protects -> hyperbolic-field-theory; hyperbolic-field flows_to -> school-media-journal; pub-chrono cites patent -> describes idea. Deduped.
16 EIN moved to new fact asrp-llc-florida.ein (stated, external no, source contracts .tex:411); sunbiz-id claim without EIN. TOO BIN: external caveat, BIN removed from say_en/say_ru (kept in claim). Owner OK still needed to print BIN.
17 20 stated+ok facts -> caveat (7 pure self-descriptions keep ok with note "self-description"); check.py rule stated => external != ok.
18 ~120 URL sources rewritten to ext/ or sources/research-hub/ path(:line); remaining https proven only repo-* (exempt), doi/orcid/osf registry URLs; 3 others re-sourced/downgraded. Rules in check.py.
19 claims-vs-evidence-count -> stated with per-file derivation (121 confirmed); c21-pilot re-quoted from report lines 8/82/91; uk dissolved -> metadata:7; registered-agent-address -> record:14 (street, "changed 2026-02-28" dropped); txu002114560 live-verification dropped from claim; 6 pub DOI facts: 3 re-pointed to the "Verified via Crossref" lines, 3 + 3 stated; inspira s-inx-2 reworded.
20 7 duplicate pairs merged (origins concatenated; page refs updated).
21 repo-* facts left (138); exempted from the https rule; generated-registry move deferred.
22 relations-ledger link -> archive/v1 path, stated; 7 fill:G5 links -> source directions/business-ip.md, stated.
23 dream-sync fact re-pointed to line 25 (366 dreams), demographics line dropped; "donors" -> participants in blood-plasma proven facts and pages.
24 unchanged (external no, not in briefs).
25 ip-personal-accounts source -> corporate/README.md:193 (+89,90,92).
26 as_of added in say_en of patent stage lines (kazpatent facts); not done for all stage facts.
27 speech.yaml: gov-labs and llp-holds use [^\n]; new rules asrp-has-patents, eight-patents, vau-gfs (PlayOne rule tried and dropped: it hits the neuron name in briefs).
28 26 weak links confidence high -> medium.
29 gfs.c14-broad: security detail removed (external no kept).
30 LOSS: 24 facts added with origin v1:<path>:<line>: Zafar DOI not ASRP, Chernobrov RU 2003110067, Body Food 30445851, GFS authors-change 2024-12-23 / query 2026-01-06, Biophotonic formal exam 2026-03-18, Inspira fee chain, FBHFS fee 20,805.18, Axionetic correspondence ids, article submit/accept/publish dates (x4), sync-viewing dates, GFS build versions + plan prices, agri photo window, UAP timeline, ASRP.art market layer + audit set, CEO author-order directive, press item 2024-01-18, Kapustin press titles. Primary sources verified by line token; 5 are `stated` where only v1/archive backs them.
31 losscheck is line-keyed (still 0 uncovered); not cited as proof of no loss.
Story pages: merged fact refs repointed; wording softened in company.md, business-ip, patent-portfolio, legal-entities, money, research-to-patents, inspira-x, hyperbolic-field, hyperbolic-blood-plasma.
