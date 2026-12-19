---
visibility: internal
id: school-media-journal
kind: direction
title: "School, media and journal"
status: draft
updated: 2026-11-20
---

# School, media and journal

**What it is.** The public-facing half of ASRP: a school (Arcanum12th.education), a media outlet (ASRP.media), a
self-published journal (ASRP.science) and a portfolio site (asrp.tech) that carries the shared identity. The
ecosystem map presents them as one funnel (media draws readers, school teaches them, journal publishes results);
the documents show the parts, but only some of the links between them.

## How it came to be
- **Era 2017-2019 and 2020-21: esoteric teaching.** The tarot-course copyright dates from 2018 [f:banchenko-tarot-copyright.us-copyright-2018-10-23].
  Workspace articles dated 2020-21 are esoteric (magic, artifacts, dream archetypes) [f:arcanum12th-education.era-2020-dated-articles];
  one lesson frames the teaching as a school of Western-tradition magic [f:arcanum12th-education.school-of-magic-framing].
  The 2020-21 dates look bulk-assigned, so treat them as approximate [f:arcanum12th-education.era-dates-pattern].
- **2023: lucid dreams.** Most media articles are dated 2023 and are about lucid dreaming [f:asrp-media.articles-2023-cluster];
  the Telegram bot arrives in 2023 as the dream-diary tool [f:asrp-media.bot-cta-in-articles].
- **2024-10 to 2025-08: deep-tech turn.** Media starts carrying forecasting [f:asrp-media.you-have-match-2024-10-06],
  hyperbolic-field [f:asrp-media.hyperbolic-fields-2025-03-12] and UAP themes [f:asrp-media.ot-temnoj-2025-08-10].
- **2024: legal base.** The Kazakhstan media licence for asrp.media was issued in 2024 [f:kz-media-license.number].
- **2026: journal and studies.** The first journal record is in 2026 [f:asrp-science.first-record-2026-04-11]; the school hosts one yeast cohort [f:asrp-science.003-uses-school-cohort].

## How media, school, journal and research are wired (documented vs claimed)
Question: "how are these connected?" Answer in one line: **document layout, repo-set shape, two call-to-actions, cross-citations and a shared school source layer are documented; the funnel, the shared account in code and the audience flow are claims.**

| Link | What the documents show | Status |
|---|---|---|
| Parallel platform repo sets | Media, school, journal and asrp.tech each have the same set of private repos: core, infrastructure, api-nest, staff-website (and author-web / author-mcp for media, school, journal) [f:asrp-media.repo-asrp-media-core] [f:arcanum12th-education.repo-arcanum12th-core] [f:asrp-science.repo-asrp-science-core] [f:asrp-tech.repo-asrp-tech-core]. That the code is shared (a common template) was not checked; the repo names only show the same shape. | proven (names), open (shared code) |
| Shared document layout, migrated articles | Media articles were migrated into one documents repo, 29 articles, EN and RU only [f:asrp-media.repo-migrated-documents-29-en-ru-only-v2]; the journal's documents repo is modelled on it and mounted in the research hub as a submodule [f:asrp-science.documents-modelled-on-media-documents]; the journal has no content repo, articles live in a database [f:asrp-science.no-content-repo-db-served]. | proven |
| School workspace to platform | All 110 workspace articles carry sync frontmatter, but the sync scripts named in its README are absent [f:content-to-platform.api-sync-110] [f:content-to-platform.sync-tooling-absent]. Courses: GitHub repos are canon, the platform shows what is uploaded (owner ruling 2026-11-20) [f:arcanum12th-education.n10-github-canon-owner-2026-11-20]; no course repo records a platform course link [f:arcanum12th-education.courses-remote-id-empty]. | proven (frontmatter), open (sync) |
| Media to school and bot (call-to-action) | A dream-dictionary article contains a "Go to the Arcanum12th bot" step [f:asrp-media.bot-cta-in-articles]; the school landing links to the media [f:arcanum12th-education.landing-cross-promotes-media]. | proven |
| Media and school as sources of a course | The 2026 lucid-dreams course is built on the 2020 school course and twelve 2023 media articles [f:lucid-dreams.lineage-sources]. | proven |
| Journal and media cite each other? | Journal papers cite media interviews (2023 and 2024) [f:asrp-media.journal-cites-media]; none of the 29 English media article folders contains an asrp.science link or journal DOI [f:asrp-media.no-journal-links]. | proven one way, open the other |
| Research to journal to school | The journal has three DOI articles [f:asrp-science.three-doi-articles]; article 003 says its yeast arm ran in the school's April 2026 cohort [f:asrp-science.003-uses-school-cohort]. | stated |
| One account for all services | **Owner ruling 2026-11-20:** "Register" on the school or media site goes to asrp.tech and that account works across all ASRP projects [f:media-to-school-to-journal.one-account-via-asrp-tech-owner-2026-11-20]; the map's own table marks the one-account claim NOT VERIFIED and no auth code is in memory scope [f:asrp-ecosystem-map.one-account-claim]. | owner-stated, code unchecked |
| Shared design | asrp.tech is the design reference; sub-projects follow a very similar design; no single brand file is ratified [f:asrp-tech.design-reference-owner-2026-11-20]. | owner-stated |
| The "ladder" and funnel | The map's Frequency Ladder: journal credibility, media for the general audience, short video for scale, bot plus school convert to revenue [f:asrp-media.frequency-ladder]; every piece of content carries a banner to an own product or affiliate [f:asrp-media.cross-promo-banners-claimed]. Only one affiliate sale is claimed, with no amount [f:affiliate-commission.c7-proof]. The funding "ladder L0-L4" is a different thing (investor disclosure) [f:pre-submission-gate.effective-2026-09-26]. | stated, not verified |
| Student data feeding research | Claim only; no biodata flow is documented [f:school-to-research-participants.biodata-claim-not-verified]. | claim only |

## Website claims audit (landing pages and public numbers)
For a website editor. Status: refuted = documents contradict; unverified = no source found; supported = a document shows it. Do not publish the first two kinds.

| Claim | Shown where | Status | Fact |
|---|---|---|---|
| Students 250K+, Courses 1 800+ | School landing hero | refuted | Catalogue has 14 courses [f:arcanum12th-education.catalogue-14-courses]; 8 of them have no lessons [f:arcanum12th-education.lessons-zero-8-of-14]; the audit marks both figures unverified and contradicted [f:arcanum12th-education.landing-counters-refuted] |
| Satisfied 98% | School landing hero | unverified | No source [f:arcanum12th-education.hero-98-satisfied-unverified] |
| Students 1.2M | School landing instructor block (shown with Authors 16+, Courses 14+) | refuted | Largest course has 127 students [f:arcanum12th-education.instructor-block-counters-refuted]; "Courses 14+" in that block matches the catalogue |
| 10 courses / 40K / 4.9 per author | School landing author cards | unverified | [f:arcanum12th-education.author-cards-counters-unverified] |
| 100 successful stories, 5 courses, 3 methods | School landing pitch block | unverified | [f:arcanum12th-education.block-d-successful-stories-100] |
| Platform metrics and reviews | Education database | unverified | Partly seeded, not organic users [f:arcanum12th-education.c3-metrics] |
| ASRP.media: 13 languages, 100+ articles, 23+ authors | School landing cross-promo block | unverified | The media site itself carries no such counter [f:asrp-media.landing-shell-no-100-articles-claim]; the media archive holds 29 articles, EN and RU only [f:asrp-media.repo-migrated-documents-29-en-ru-only-v2]; the audit marks the block unverified [f:arcanum12th-education.media-block-counters-unverified] |
| "They talk about us" / press mentions | asrp.tech about page (carousel of about 10 titles) | partly supported | 29 third-party mentions 2021-08-10 to 2024-06-10 archived [f:era-2020-school.press-mentions-2021-2024]; 24 confirmed live, 5 not found [f:asrp-media.press-archive-24-live-5-not-found]; the map names no outlet and says seven topics [f:asrp-media.about-us-seven-topics-stated] |
| Hackathon win (GFS) | GitHub org profile badge | refuted | Devpost shows no award [f:theta-hackathon-berlin.c12-win]; the asrp.tech events page says only "showcasing" [f:asrp-tech.events-page-gfs-hackathon-demonstration] |
| Awards, DARPA and Tesla "accreditations" | asrp.tech collaborations page | unverified as awards | DARPA is proposal-portal access, not an award [f:darpa-baa-access.accreditation]; three abstracts rejected [f:darpa-2026-abstracts.three-rejected]; Tesla accreditation is stated [f:tesla-business-program.accredited-2025-08-22] |
| 9 public partners | asrp.tech collaborations page | supported (listing only) | The page lists nine [f:asrp-tech.public-partner-count]; the listing is not evidence of an agreement |
| Peer-reviewed journal | Journal build spec (own wording), older READMEs | refuted | Self-published, no review records [f:asrp-science.c26-peer-reviewed] |
| GFS "working product with public API" | Map, site | refuted | [f:gfs.c9-working-product]; the site describes GFS as energy-flow monitoring [f:portfolio.site-gfs-described-as-energy-flows] |
| "Active" status of programmes | asrp.tech research page | unverified | Only nine programmes carry a status label (seven Active, two Development) [f:portfolio.site-status-labels-nine] |
| Patrons about 165k USD | Map and patrons material | unverified | No payment records [f:patrons.c4-165k] |
| Social reach: TikTok 6 014, YouTube 447 subscribers and 27K views, Telegram 29 and 112, Medium 13 and 27 | Ecosystem map | stated, not re-measured | [f:tiktok-asrp-tech.main-reach] [f:youtube-asrptech.main-reach] [f:telegram-asrptech.reach] [f:medium-kapustinomm.profile] [f:medium-lorddenisbanchenko.profile]; no audience figure in the hundreds of thousands appears in these facts |

## Built on
- Banchenko's dream research and the Kapustin bot (media articles point to both) [f:asrp-media.bot-cta-in-articles].
- The hyperbolic-field theory and the 2026 studies (journal article 003) [f:asrp-science.003-uses-school-cohort].
- Course repositories (drafts) behind the school [f:arcanum12th-education.courses-13-draft].

## Flows between the parts
| Flow | Evidence | Page |
|---|---|---|
| media to school and bot | file (article call-to-action) [f:asrp-media.bot-cta-in-articles] | [media-to-school-to-journal](../flows/media-to-school-to-journal.md) |
| one account for all services (registration via asrp.tech) | owner statement [f:media-to-school-to-journal.one-account-via-asrp-tech-owner-2026-11-20] | same |
| media to journal | no link found [f:asrp-media.no-journal-links] | [media-to-journal](../flows/media-to-journal.md) |
| workspace to platform (api_sync) | file for the frontmatter, scripts absent [f:content-to-platform.sync-tooling-absent] | [content-to-platform](../flows/content-to-platform.md) |
| research to journal | file (3 DOI articles) [f:asrp-science.three-doi-articles] | [research-to-journal](../flows/research-to-journal.md) |
| research to patents to grants | patents are applications, grant chain not verified [f:research-to-patents-to-grants.grant-chain-not-verified] | [research-to-patents-to-grants](../flows/research-to-patents-to-grants.md) |
| school to research participants | claim only [f:school-to-research-participants.biodata-claim-not-verified] | [school-to-research-participants](../flows/school-to-research-participants.md) |
| UAP media to UAP study | stated by interviews [f:asrp-media.uap-lineage-claims] | [uap-media-to-study](../flows/uap-media-to-study.md) |

## Leads to
- Study dossiers (the journal prints three of them) [f:asrp-science.three-doi-articles].
- The patent applications cited in article 003 [f:asrp-science.003-patent-holder-wording].
- The forecasting product narrative that the school and bot are said to feed [f:gfs.c10-biosensors].

## Honest status
- **Proven:** the school catalogue has 14 courses, half with no visible lessons at extraction [f:arcanum12th-education.catalogue-14-courses] [f:arcanum12th-education.lessons-zero-8-of-14]; 15 course repos exist, all drafts [f:study-repo.count-15-vs-14] [f:arcanum12th-education.courses-13-draft]; the journal is self-published [f:asrp-science.s-jrn-1].
- **Stated:** the integrated funnel and one account [f:media-to-school-to-journal.reinforce-claim]; media dates are metadata only [f:asrp-media.media-dates-pattern].
- **Open:** no media-to-journal link [f:asrp-media.no-journal-links]; school metrics are partly seeded [f:arcanum12th-education.c3-metrics]; courses: GitHub is canonical, upload code absent [f:arcanum12th-education.n10-github-canon-owner-2026-11-20].

## How to say it outside
- "ASRP runs a school, a media outlet and its own self-published journal" [f:asrp-science.s-jrn-1].
- Do not quote landing counters [f:arcanum12th-education.landing-counters-refuted].
- "One ASRP account, created on asrp.tech, works across the projects" [f:media-to-school-to-journal.one-account-via-asrp-tech-owner-2026-11-20].
