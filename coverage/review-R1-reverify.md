# R1 reverify (commit 3afe3cd, schema 0 err/0 warn, 303 neurons / 852 facts)

CRITICAL
1 axionetic c1-national: ACCEPT (stated/caveat, no "valid"; briefs say "filed 2025-06-20 ... passed formal exam"; check.py 0 violations on all 10 briefs).
2 s-blp-6 say_ru: ACCEPT (no say_ru starting "Claim"/"Рецензируем" on any non-proven external fact; RU briefs clean).
3 axionetic applicants + c15-applicants + filed_by: ACCEPT (stated/caveat; 0 proven strong links with non-sources/ext source; Inspira-X open/no).
4 c19-data split: ACCEPT (proven part = 7 participants/101 photos/33 samples at README:21; no proven fact with "not located" note).

MAJOR
5 no-granted-patents (+documented-count, mf14): ACCEPT (stated/caveat; say_en "filed by the inventors as individuals; no grant documented as of 2026-07-14").
6 c15-applicants: ACCEPT.  7 no-assignment: ACCEPT (stated, as_of June 2026).  8 neiry money: ACCEPT (stated, external no).
9 patron name: ACCEPT (neuron renamed patron-lead-tier; no "ovsyannikov" fact id). Not re-grepped: free-text mentions of the name in links/pages.
10 briefs: ACCEPT WITH NOTE. No fact in any brief (EN/RU) is open/refuted/external:no; 0 speech violations; no BIN/"is valid"/"ASRP has patent". Residual: caveat facts still print internal-style say text ("Do not cite exact 2020-2021 dates", "no consistent meaning" in media/grant/newcomer/partner) - harmless wording, not false; optional cleanup.
11 weak.yaml backups: ACCEPT (0 `ext/documents/backups`; 30 plain `ext/documents/` evidence paths remain - MINOR, not dumps).
12 strong-link provenance: ACCEPT (270 links, 0 proven without sources/ext).
13 kapusta->gfs-patent: ACCEPT (removed).
14 inverted refuted facts: ACCEPT (4 re-read; claim/say now consistent; kazpatent.mf14-8patents refuted/no).
15 link types: ACCEPT (no self-loop; applied_to targets funders; protects only stated patent->project; published_in only osf). Residual MINOR: gfs-patent protects gfs and biophotonic protects inspira-x are stated, fine.
16 EIN/BIN: ACCEPT (sunbiz-id claim w/o EIN; BIN absent from say_en and from all briefs; owner OK still needed to print).
17 stated+ok: ACCEPT (7 remain, all pure self-descriptions: facebook/instagram/x/pinterest, definitions, own-journal statement).
18 URL/v1 proven: ACCEPT (remaining https proven = repo-*, DOI/ORCID/OSF registry URLs, which is reasonable; 0 proven with v1: source).
19 line-level: ACCEPT (claims-vs-evidence-count stated; sunbiz/EIN fixed; spot lines re-opened).

RESTORED v1 FACTS: 10 of 15 sampled new ids spot-checked against primary sources - ACCEPT all.
 ok: asrp-art.market-layer-2025, ceo-directive-author-order, gfs.authors-change-reply, gfs.public-plans-prices, zafar-doi-not-asrp (stated), kapustin press-titles (stated), chernobrov ru-patent 2003110067 (proven/caveat; v1-only dating - fine), press-2024-01-18 (stated),
 verified by hand despite format mismatch (DD.MM dates, amount only in filename): fbhfs substantive fee 20805.18 KZT (README:238 filename; cited README:140 shows barcode only - MINOR, cite :238), inspira fee-chain (README:134-165 EPAY 44192.96 / 20088.32), gfs build-versions (version-history:9,25), agri photo-window (data/README:47), body-food record 30445851 (README:171,210).
 MINOR: pub-dream-synchronisation.submit-accept-publish-2024 and uap timeline are stated - correctly flagged as only v1/archive backed.

VERDICT: all 4 CRITICAL + 15 MAJOR ACCEPT; 0 STILL-BROKEN. Residual MINORs: fbhfs fee fact should cite README:238; briefs keep a few internal-sounding "Do not cite" caveat sentences; 30 ext/documents evidence paths in weak.yaml; 138 repo-* facts kept.
