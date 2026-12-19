---
visibility: internal
id: patent-portfolio
kind: project
title: "Patent portfolio - Kazpatent and PCT applications"
status: draft
updated: 2026-11-20
---

# Patent portfolio (overview of all applications)

**What it is.** One table of every Kazpatent and PCT application, with number, object, stage and applicant. The documented count is 6 numbered national applications, 2 withdrawn predecessors and 1 PCT application deemed withdrawn [f:kazpatent.documented-count]. No patent has been granted [f:kazpatent.no-granted-patents]. Applicants are individuals; the KZ LLP is only the correspondence address and fee payer [f:asrp-too-pnir-kazakhstan.not-patent-applicant].

## How it came to be
First filings were made in November 2024: Axionetic 2024/0998.1 on 2024-11-18 [f:axionetic-patent.first-application-filed-2024-11-18] and GFS 2024/1018.1 on 2024-11-27 [f:gfs-patent.first-application-filed-2024-11-27]. Both were withdrawn on missed formal-examination replies and refiled in 2025 [f:patent-portfolio.withdraw-refile-pattern]. The big wave came in November 2025 (three applications filed 2025-11-08) [f:kazpatent-incoming-number.definition] and drift followed in March 2026.

## Canonical status table (one row per family; latest document per row)
Trust order: office letter, then cabinet snapshot of 2026-07-14, then repo README [f:kazpatent.filing-dates-cabinet-vs-office]. The cabinet snapshot shows four national applications plus one PCT record and omits two national ones [f:kazpatent.cabinet-snapshot]; its stage dates are the sync date, not real transition dates [f:kazpatent.cabinet-stage-dates-are-sync-dates]. Every row is an application; no row is documented as granted [f:kazpatent.no-granted-patents].

| Family | Application no. (incoming no.) | Office | Filed (office letter) | Stage as of the latest document | Applicants | Key source fact |
|---|---|---|---|---|---|---|
| FBHFS, see [[fbhfs-patent]] | KZ 2025/1095.1 (no incoming no. in the corpus) | Kazpatent | 2025-11-08 (cabinet 2025-11-07) [f:fbhfs-patent.filed-2025-11-08] | formal exam passed 2026-03-18, substantive examination per cabinet 2026-07-14 [f:fbhfs-patent.stage] | three individuals, the co-founders [f:fbhfs-patent.applicants-three-cofounders] | [f:fbhfs-patent.formal-exam-positive-2026-03-18] |
| GFS, see [[gfs-patent]] | KZ 2025/1096.1 (KZ 412106) | Kazpatent | 2025-11-08 (cabinet 2025-11-07) [f:gfs-patent.refiled-2025-11-08] | substantive examination per cabinet 2026-07-14; no formal-exam notice in the repo [f:gfs-patent.stage] | three individuals [f:gfs-patent.applicants-three-cofounders] | [f:gfs-patent.number-and-filing] |
| Biophotonic, see [[biophotonic-patent]] | KZ 2025/1097.1 (incoming no. not documented) | Kazpatent | 2025-11-08, README and cabinet agree [f:biophotonic-patent.filed-2025-11-08] | formal exam completed 2026-03-18 (per README), substantive examination in progress; only the cabinet is authoritative [f:biophotonic-patent.stage] | three individuals [f:biophotonic-patent.applicants-three-cofounders] | [f:biophotonic-patent.formal-exam-completed-2026-03-18] |
| Axionetic / ASRP.art national, see [[axionetic-patent]] | KZ 2025/0592.1 (KZ 380648) | Kazpatent | 2025-06-20 [f:axionetic-patent.national-application-filed-2025-06-20] | formal exam positive 2025-09-17, expedited exam refused 2025-09-24 [f:axionetic-patent.stage]; absent from the cabinet, substantive examination is stated only | three inventors named; formal applicants not shown by documents [f:axionetic-patent.applicants] | [f:axionetic-patent.formal-exam-positive-2025-09-17] |
| Axionetic PCT | PCT/KZ2026/000010 (incoming "PCT 412362"; cabinet "2026/000010") | Kazpatent (withdrawal notice) | 2026-03-07 [f:axionetic-patent.pct-filed-2026-03-07] | deemed withdrawn since 2026-05-12, fees not paid [f:axionetic-patent.pct-withdrawn-2026-05-12]; cabinet still showed Registration on 2026-07-14 [f:kazpatent.cabinet-2026-000010-row] | same as the national family | [f:axionetic-patent.c1-pct] |
| Inspira-X, see [[inspira-x-patent]] | KZ 2025/0914.1 (KZ 399693) | Kazpatent | 2025-09-20 [f:inspira-x-patent.filed-2025-09-20] | formal exam passed 2025-12-11, substantive-exam fee paid 2025-12-17, start not documented [f:inspira-x-patent.stage]; absent from the cabinet [f:inspira-x-patent.not-in-cabinet-snapshot] | one individual; second entry names the founder and the LLP, applicant of record not settled [f:inspira-x-patent.applicants] | [f:inspira-x-patent.number-and-filing] |
| drift, see [[drift-patent]] | KZ 2026/0347.1 (KZ 413554) | Kazpatent | 2026-03-24 (cabinet 2025-11-12 is the fee-payment date) [f:drift-patent.filed-2026-03-24] | office query of 2026-05-18, reply deadline 2026-08-18 expired, outcome not documented [f:drift-patent.reply-deadline-2026-08-18]; cabinet: formal examination [f:drift-patent.stage-and-deadline] | two individuals, a third person is inventor only [f:drift-patent.applicants] | [f:drift-patent.number-and-filing] |
| Axionetic first filing | KZ 2024/0998.1 (KZ 327274) | Kazpatent | 2024-11-18 [f:axionetic-patent.first-application-filed-2024-11-18] | withdrawn 2025-03-14, refiled as 2025/0592.1 [f:axionetic-patent.first-application-withdrawn-2025-03-14] | the founder alone per the log [f:axionetic-patent.applicants] | [f:axionetic-patent.predecessor-2024-0998-1] |
| GFS first filing | KZ 2024/1018.1 (KZ 329742) | Kazpatent | 2024-11-27 [f:gfs-patent.first-application-filed-2024-11-27] | withdrawn 2025-04-01, refiled as 2025/1096.1 [f:gfs-patent.c13-withdrawn] | individuals | [f:gfs-patent.predecessor-2024-1018-1] |

Count: 6 numbered national applications, 2 withdrawn predecessors, 1 PCT application deemed withdrawn [f:kazpatent.documented-count]. Of the 6, four are in the cabinet and two (2025/0592.1, 2025/0914.1) are not [f:kazpatent.cabinet-snapshot]. Stage of every row after 2026-07-14 is not documented.

Not applications: GMS and the Banchenko-Technology set have no application number [f:gms-patent.no-number], [f:banchenko-technology-patent.no-number]; Body Food has only a US copyright and no documented Kazpatent filing [f:body-food-system.filing-undocumented]; incoming numbers are not patent numbers [f:kazpatent-incoming-number.definition].

## Source conflicts (name them when answering)
| Topic | Source A | Source B | Resolution |
|---|---|---|---|
| Filing date of FBHFS, GFS | cabinet 2025-11-07 | office letters 2025-11-08 | office letter wins [f:kazpatent.filing-dates-cabinet-vs-office] |
| Filing date of drift | cabinet 2025-11-12 | office query: 2026-03-24 | 2025-11-12 is the fee-payment date [f:drift-patent.cabinet-date-is-fee-payment] |
| Filing date of the Axionetic family record | cabinet 2025-11-08 for "2026/000010" | PCT filed 2026-03-07; national filed 2025-06-20 | cabinet date is not a filing date [f:axionetic-patent.cabinet-date-2025-11-08-not-a-filing] |
| Axionetic PCT status | repo README: ACTIVE; cabinet 2026-07-14: Registration | office notice: deemed withdrawn since 2026-05-12 | withdrawn [f:axionetic-patent.c1-readme-pct-active] |
| What 2026/000010 is | cabinet reconciliation note and owner ruling of 2026-07-14: renumbering of national 0592.1 | PCT notice: separate PCT application, 0592.1 keeps its number | documents win; ruling awaits owner review [f:kazpatent.cabinet-renumbering-note-refuted], [f:axionetic-patent.renumbering-ruling-contradicted] |
| What 413554 is | site: "KZ 413554" as the number | cabinet: 2026/0347.1 | 413554 is the incoming number of 2026/0347.1 [f:drift-patent.c1-413554], [f:drift-patent.renumbering-413554] |
| "PCT 412362" | ecosystem map and site: PCT number | claims ledger: incoming number | incoming number, not a PCT number [f:axionetic-patent.c1-pct-412362] |
| Axionetic core patent number | ASRP.art dependency register: 2025/1097.1 | patent registry: 2025/0592.1 | 1097.1 is the biophotonic number [f:asrp-art.oq-axa-4] |
| Count | MONEY_FLOW and older canon: 8 patents, or 7 KZ + 1 PCT | documents: 6 + 2 withdrawn + 1 PCT | superseded [f:kazpatent.mf14-8patents], [f:kazpatent.c15-count] |
| Inspira-X and Body Food in cabinet | cabinet: absent | owner ruling 2026-07-15: "another patent account", materials pending | Inspira-X has office documents; Body Food has none [f:inspira-x-patent.other-patent-accounts-ruling], [f:body-food-system.c27-application] |
| Applicant | site, ecosystem map, investor overview, article 003: the LLP is holder | application documents: individuals | individuals [f:asrp-ecosystem-map.holder-claim], [f:investor-package.ip-claims-vs-documents], [f:asrp-science.003-patent-holder-wording] |
| GFS second copyright number | GFS README: VAu 001-625-508 | Copyright Office register: absent | unconfirmed; the GFS copyright is TXu002114560 [f:copyright-txu002114560.vau-001-625-508-unconfirmed] |

## Identifiers in READMEs with no document behind them
- Six "Kazakhstan patent" numbers in the Body Food README (36553, 8277, 37070, 8502, 37321, 8609) are unexplained and are not ASRP identifiers [f:body-food-system.readme-patent-numbers-unverified]. KZ 37070: no grant document is found, so it is not presented as granted.
- VAu 001-625-508 is absent from the register [f:copyright-txu002114560.vau-001-625-508-unconfirmed].
- "RU 2848137" is a Russian method whose rights for ASRP.art are unknown, no licence or assignment found [f:asrp-art.oq-axa-2]; "RU 2823580" is called withdrawn in one summary and is open [f:asrp-art.oq-axa-6].
- Body Food: a copyright, and the README dates it to 2024 without a source [f:copyright-txu002116250.readme-says-2024].

## Granted, assigned, held: the investor answer
- **Granted:** nothing is documented as granted; no grant document is in the corpus for any family [f:kazpatent.no-granted-patents].
- **Assigned to a company:** no assignment or licence to any ASRP entity is documented; the founders asked the office on about 2026-06-06 whether a transfer to the KZ LLP is allowed and no reply is documented [f:asrp-too-pnir-kazakhstan.no-assignment-document], [f:fbhfs-patent.summary-letter-2026-06-06]. The owner decision of 2026-11-19 keeps applicants individual [f:patent-portfolio.individual-applicants-rule].
- **Other IP on record:** four US copyrights, three in the founder's name and one (a painting) in ASRP LLC's name [f:us-copyrights.four-registrations]; a KZ trademark for the ASRP logo [f:asrp-trademark-kz-94456.logo-mark]. These are not patent rights [f:us-copyrights.not-a-patent].
- **Who is exposed:** the documentation of the applications lives in personal repositories [f:denis-banchenko.kazpatent-repos-personal-account]; the investor overview itself says the rights chain needs formalisation [f:investor-package.self-disclosed-ip-risk].
- **Foreign applicants:** on 2026-05-18 the office required a Kazakh patent attorney [f:kazpatent.attorney-requirement-2026-05-18]; the response is open [f:kazpatent.foreign-applicant-attorney-requirement].

## ASRP.art patent chronology (for gallery and art partners)
| Date | Event | Fact |
|---|---|---|
| 2020-03-22 | earliest located record of the concept (author not verified) | [f:asrp-art.first-appearance] |
| 2024-11-18 | first application 2024/0998.1 filed | [f:axionetic-patent.first-application-filed-2024-11-18] |
| 2024-12-13 | formal-exam query; no reply in 3 months | [f:axionetic-patent.correspondence-ids] |
| 2025-03-14 | first application withdrawn | [f:axionetic-patent.first-application-withdrawn-2025-03-14] |
| 2025-06-20 | refiled as 2025/0592.1 (KZ 380648) | [f:axionetic-patent.national-application-filed-2025-06-20] |
| 2025-07-16 | office rejects "ASRP.art" in the title as a trade name | [f:axionetic-patent.trade-name-refused-2025-07-16] |
| 2025-09-17 | positive formal-exam result | [f:axionetic-patent.formal-exam-positive-2025-09-17] |
| 2025-09-24 | expedited examination refused | [f:axionetic-patent.expedited-exam-refused-2025-09-24] |
| 2026-01-04 | US copyright VAu001586295 for a painting, claimant ASRP LLC | [f:copyright-vau001586295.registration] |
| 2026-03-07 | PCT/KZ2026/000010 filed | [f:axionetic-patent.pct-filed-2026-03-07] |
| 2026-05-12 | PCT deemed withdrawn, fees not paid | [f:axionetic-patent.pct-withdrawn-2026-05-12] |
| 2026-07-14 | cabinet shows "2026/000010" at Registration; 0592.1 absent | [f:kazpatent.cabinet-2026-000010-row] |

Open for art partners: the substantive-examination outcome and whether the PCT can be restored [f:asrp-art.oq-axa-1]; priority date given as 2024-11-18 and 2024-11-24 in different places [f:asrp-art.oq-axa-5]; priority from the first filing is not confirmed by a document [f:axionetic-patent.predecessor-2024-0998-1]. The repo's own summary calls "the patent covers the system" uncertain [f:asrp-art.s-axa-4]. Say "an application was filed" with its number and documented stage from the table, never "patented art".

## Built on
- The inventions and studies behind each row (see the project pages linked in the table); applicants are [[denis-banchenko]], [[mykhailo-kapustin]], [[valeria-ovseannicova]].
- Kazpatent procedure: the office required a Kazakh patent attorney from foreign applicants on 2026-05-18 [f:kazpatent.attorney-requirement-2026-05-18].

## Leads to
- [[grants-and-programs]]: the 2026 funding applications reuse these themes (hypothesis, weak link).
- [[investor-package]] and [[asrp-ecosystem-map]], which both describe the portfolio, with errors (see their pages).
- [[legal-entities]] and [[business-ip]]: who may use the inventions is a rights question that documents do not answer.

## Honest status
- **Proven:** numbers, filing dates, withdrawals. **Stated:** applicants (individuals in most repo tables) and absence of a grant as of 2026-07-14 [f:kazpatent.no-granted-patents] [f:asrp-too-pnir-kazakhstan.c15-applicants].
- **Stated:** the owner decision of 2026-11-19 keeps applicants individual, no assignment to the LLP [f:patent-portfolio.individual-applicants-rule]; the summary letter of about 2026-06-06 asked whether a transfer is allowed, no reply documented [f:fbhfs-patent.summary-letter-2026-06-06].
- **Open:** outcome of the drift query; stage of every application after 2026-07-14 [f:kazpatent.cabinet-snapshot]; whether Body Food was ever filed [f:body-food-system.readme-patent-numbers-unverified]; the owner ruling that cabinet 2026/000010 is a renumbering of the national Axionetic application is contradicted by documents [f:axionetic-patent.renumbering-ruling-contradicted].
- **Risk:** the only documentation of the portfolio, seven Kazpatent repositories, sits under a personal GitHub account [f:denis-banchenko.kazpatent-repos-personal-account].
- Older counts ("8 patents", "7 KZ + 1 PCT") are superseded [f:kazpatent.mf14-8patents].

## How to say it outside
"Patent applications are pending at Kazpatent, filed by the inventors as individuals; no grant is documented as of 2026-07-14." [f:kazpatent.no-granted-patents]. Do not write "company patents", "valid patent", or give an incoming number as a patent number.
