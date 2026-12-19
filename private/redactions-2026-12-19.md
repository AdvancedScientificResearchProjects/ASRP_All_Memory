# Public-tree redactions, 2026-12-19 (branch feat/visibility-migration, not committed)

## Facts redacted (public file kept, detail dropped)
- asrp-media-2023-lucid-wave.bylines — non-public author names dropped (kept Banchenko, Kapustin) — private persons in byline
- asrp-media-interview-2023-dorokhov.what — author name dropped — private person
- asrp-media-interview-2023-karkotis.what — author name dropped — private person
- asrp-media.asrpart-neiry-partner-line — maker name and owner-ruling sentence dropped; id renamed to asrp-media.asrpart-partner-logo-line (ref in public-claims updated) — closed counterparty name in text and id
- public-claims.neurointerface-partner-logo-2024 — say_en: "excluded by owner ruling" dropped — owner ruling
- asrp-tech.site-collaborations-listed — company name replaced by "a further company" — closed term
- asrp-tech.design-reference-owner-2026-11-20 — undecided brand-file/deck detail dropped — Opus redaction
- asrp.team-roles-stated — leader names replaced by roles (Kapustin, Banchenko kept) — private persons
- hyperbolic-daat-crystal.first-appearance-crystal-chakras — co-author name dropped from hypothesis title — private person
- patrons.payments-not-documented — per-person "$100k" dropped; amount_public removed — per-patron amount closed
- pub-banchenko-market.school-named-as-market-player — co-author name dropped — private person
- pub-bci-neural-review.what-it-is — maker name dropped from device list — closed term
- waverox.partner-collaborations-page — co-mentioned maker name dropped (claim, say_en, say_ru) — closed term
- asrp-too-pnir-kazakhstan.registry-name-and-evidence — BIN dropped — company identifier (Opus redaction)
- uap-reverse-engineering.s-uap-5 — outreach targets and "$40M" replaced by neutral wording — DARPA/NCI outreach, amount
- uncertain: media-documents (two facts, lines 558/564) — surname "Saveliev" replaced by "an interviewee" — may be the closed CSO

## Facts moved to private/brain/facts/
- uncertain: nci-sbir-fy26.application-id → private (closed); public file now `facts: []` — grant application, not V-flagged
- nswc-ihd-outreach.c22-feedback → private (internal); public file now `facts: []` — source path names closed person

## amount_public: true
- asrp-art.market-layer-2025 — external Art Basel/UBS figures cited in the public repo
- asrp-ecosystem-map.patron-figure — the total patron sum is public
- uncertain: asrp-ecosystem-map.kc-market-work-contradicts-own-figures — market figures ($600B, $59.6B, $10B), not ASRP money
- uncertain: asrp-ecosystem-map.kc-40m-claim-graded-two-ways — DoD spend estimate from the public repo, not ASRP money
- gfs.public-plans-prices-measured — prices on the public GFS site
- pub-banchenko-market.device-comparison-table — device prices in the published article

## Neurons
- ovsyannikova-banchenko-hypothesis-2026 → private (entity, facts file, 3 strong links); node removed from brain/usage/log.jsonl line 76 — id carries a closed name
- tiktok-ovseannikova → private/brain/entities.yaml — personal channel of a private person
- nswc-ihd-outreach — name: closed surname dropped — closed term
- patrons — name: "(≈$165k cumulative)" dropped (entity names cannot carry amounts) — V4 on entities
- asrp-too-pnir-kazakhstan — BIN alias, ids.bin, ids.registry_url (with BIN) dropped — company identifier
- uncertain: asrp-uk-entity — company number alias and Companies House URL dropped — company identifier; verify-freshness loses it
- waverox — note: maker name dropped — closed term
- brain/links/weak.yaml — 3 evidence paths naming the counterparty folder or file dropped — closed counterparty

## Pages
- company.md:intro — "grants/accelerators declined" → "no grant funding documented" — application outcomes
- company.md:core 3 — "product API disabled" [f:private] → public fact gfs.c9-working-product — internal ops
- company.md:legal entities — TOO PNIR role "correspondence address and fee payer" dropped — fees/addresses internal
- company.md:legal entities — holder paragraph reduced to "filed by founders as individuals" — applicant tables internal
- company.md:people — co-founder line and "listed members of LLC" line dropped — private person, UBO-like
- company.md:eras table — bulk-assigned workspace dates, bot first commit, 15,000 RUB contract, NCI, DARPA, investor package, rejections, IONS/Allosta/accelerators, funding gate dropped — closed/internal
- company.md:patent table — applicant detail, attorney notices, office request/deadline dropped — office correspondence internal
- company.md:patent notes — cabinet/office dates, Body Food README numbers dropped — internal
- company.md:era narrative — withdrawal reason, 15,000 RUB, NCI, DARPA portal, investor package, rejections, gate, attorney demand, study-repo count dropped — closed/internal
- company.md:money — patrons $165k now cites patrons.c4-165k with vis:ok; streams count, affiliate sale, $0, post-mortem, partnership draft, NCI dropped — amounts, contracts, applications
- company.md:funnel — internal funding gate / disclosure ladder dropped — investor process internal
- company.md:designed flow — patent application text and software umbrella audit dropped — application text, private code
- company.md:leads to / honest status — funding gates bullet, grant outcomes, affiliate sale, third-party payers dropped — closed
- consciousness-dreams.md:what ASRP explores — self-rating survey, school author's model, seven-lesson draft dropped — internal course/code
- consciousness-dreams.md:inventory — whole section dropped (private dossier, campaigns, drafts) — internal campaigns
- consciousness-dreams.md:timeline — 7 rows (bot commits, platform course, course draft/review, GFS plane off, campaigns) dropped — internal
- consciousness-dreams.md:how it came to be — bot repo date, 2026 protocol/course/crowdfunding bullet dropped — internal
- consciousness-dreams.md:measured vs stated — bot commit row dropped — private code
- consciousness-dreams.md:school courses — 4 rows (platform course, recordings, seven-lesson draft, extrasensory) and canonical-repo note dropped — internal course material
- consciousness-dreams.md:devices — bot paid actions, AI model, self-rating dropped — private code audit
- uncertain: consciousness-dreams.md:outside literature — reference-check details and "17 cases" reduced to one neutral sentence — internal audit of public papers
- consciousness-dreams.md:campaigns — whole "what each campaign can say" section dropped — internal campaigns
- consciousness-dreams.md:data readiness — bot commit counts, GFS plane date, GMS patent number, Kapusta spec repo, Channel19 row dropped — private code
- consciousness-dreams.md:chain / patent / money — bot GFS button, filing contents, DARPA rejection, plane date dropped — application text, outcomes
- consciousness-dreams.md:personal data — data locations dropped — data map internal
- consciousness-dreams.md:leads to — campaign links and Channel19 link dropped — non-public neurons
- consciousness-dreams.md:open questions — 5 owner questions (bot hosting, recordings, erratum, lessons, ethics) dropped — owner questions closed
- consciousness-dreams.md:how to say — quote re-cited to banchenko-dream-research.s-drm-1 — public fact supports it
- us-copyrights.md:honest status — address on painting record dropped — address
- science-documents.md:sources — "routed to the owner" dropped — owner questions
- content-to-platform.md:all sections — workspace internals, orchestrator, owner ruling, editorial agents, "110 articles" reduced to neutral — private workspace internals
- denis-banchenko.md:what he is behind — LLC member, personal Kazpatent repos, paid contract dropped — UBO-like, contract
- mykhailo-kapustin.md:what he is behind — bot last-commit date, LLC member dropped — private code, UBO-like
- asrp-science-journal.md:honest status — platform-code audit bullets dropped — private code audit
- asrp-media.md:built on — private cross-post ref dropped — no public support needed
- research-to-journal.md:how it came to be — planned external publication dropped — internal plan
- uap-media-to-study.md:how it came to be — platform course draft sentence dropped — internal course
- hypercomplex-hyperbolic-math.md:leads to — generator sign-error detail dropped — unpublished internal study

## Tools
- tools/gen_views.py — view lines from amount_public facts now carry `<!-- vis:ok <id> -->` — V4 needs it in generated views
- rules/deny.hmac — deleted (throwaway key)
