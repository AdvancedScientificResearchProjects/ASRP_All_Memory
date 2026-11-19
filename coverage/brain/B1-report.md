# B1 LINEAGE — report

Output: `new-entities.yaml` (16 neurons), `links.yaml` (44 strong), `weak.yaml` (24 hypotheses), `facts/` (16 files, 21 first-appearance and lineage facts).
PDF evidence is cited as `file.pdf:pN` (PDF page), not line.

## The 10 most valuable connections

1. **Publication chain is documented, not inferred.**
   - Each paper cites the earlier ones: 2023 market -> 2023 induction; 2024 dream sync -> induction; 2024 forecasting -> induction + market; 2024 stress paper -> all four; 2025 whitepaper -> market, forecasting, induction, dream sync, stress.
   - The whitepaper's abstract says it is "a logical continuation of our previous work [1]", and [1] is the 2023 Moscow Economic Journal market article.
   - Evidence: `WP.pdf:p1`, `:p18`; `GR.pdf:p14-15` (the stress paper cites four earlier papers, refs 10, 12, 19, 23); `FC.pdf:p14`. Confidence: high.
   - Why it matters: "built_on" and "cites" can be strong links; the v1 note "cites all previous" is confirmed for each pair I checked.
2. **Artifacts course -> crystals -> DAAT.** The 2020 Artifacts-course lectures (artifacts, "Market of Magic") and the 2025-09-29 crystals/chakras article carry the same `course_id` as the Artifacts course.
   - The 2026-01-11 Ovsyannikova-Banchenko hypothesis (parts I and II) follows, and the DAAT study README lists both texts as its ASRP articles.
   - Evidence: `crystals.../metadata.yaml:13`, `ext/artifacts-course/course.yaml:2`, `hyperbolic-daat-crystal/README.md:701-703`. Confidence: high for the chain, medium for "same concept".
   - Why it matters: the DAAT crystal does not come from the hyperbolic emitter alone. It also comes from a teaching line that started in 2020.
3. **The Body Food System origin question is answered.** The study repo found no origin for the term outside a course card.
   - The origin is the 2018-09-08 copyright, plus the press item "Nutrition Based on Genetic Code" (dated 2021-10-07). Line 21 of that item says that in 2018 ASRP developed BFS and links the copyright record.
   - The lucid-dreams and extrasensory course titles then put BFS into dream and extrasensory teaching (2026). The 2023 Banchenko Algorithm already contains a diet.
   - Evidence: `alimentation-based-on-genetic-code/article.en.md:21`, `ext/lucid-dreams-course/course.yaml:5`, `ext/extrasensory-course/course.yaml:9`. Confidence: high.
4. **Hyperbolic fields are in ASRP texts from July 2024, not 2025.** The forecasting paper (published 2024-07-04) has "brain as an H-field antenna" and cites the 2012 Pavlov-Kokarev article. That is 16 months before the FBHFS filing.
   - The same article is in the H-field repo `Articles/` folder.
   - The 2026 journal report on the hyperbolic field cites no Pavlov or Kokarev work at all (53 refs). Evidence: `FC.pdf:p12`, `:p15`. Confidence: high (the same-file match is medium).
5. **Journals cite media, not only the reverse.** The 2024 forecasting paper cites eight 2023 ASRP.media interviews as refs 20-27. The 2023 market article cites the Schredl interview and two 2022 press items, by Banchenko himself (Digital Report 2022-01-25) and the AiF interview (2022-02-22).
   - The same 2023 market article also cites the 2018 tarot book.
   - Evidence: `FC.pdf:p14`, `MEJ.pdf:p23`, `:p26`. Confidence: high.
   - The flow note "no media-to-journal link" concerns the other direction; it should say so.
6. **ASRP.art starts in 2020, from artifacts.** The art repo's own history puts the first located record at 2020-03-22 (a lecture on artworks as artifacts with thought-forms), followed by the 2023 journal article, then the 2024-11-18 filing.
   - Evidence: `axionetic-art/docs/history/PROJECT_HISTORY.md:16`, `:24`. Confidence: medium, because the author of the lecture is unverified.
7. **Kapusta predates its own concept.** A points balance named Kapusta exists in the asrp.tech API from the migration of 2021-06-23, for a dream-journal bot stack.
   - The currency is first described in a paper on 2024-07-04. This also puts a dream journal two years before the "bot released in 2023" statement.
   - Evidence: `gms-reconciliation.md:96`, `gms-theory-of-operation.md:5`. Confidence: medium (study-repo statement; I did not read the code).
8. **The market idea has a trail back to 2022-01-25.** Banchenko's Digital Report article ("what motivates the wealthy to fund lucid dream research") is dated 2022-01-25. The NFT press item follows on 2022-09-23, the market article in 2023-08, and the whitepaper in 2025-01.
   - A June 2024 interview ("The Economy of Dreams", 2024-06-10) says dreams influence global markets: 24 days before the forecasting paper and 118 days before the "you-have-match" text counted as the first idea.
   - Confidence: medium-high.
9. **The 2023 Banchenko Algorithm joins diet and breathing.** It names breathing techniques as "one of the most significant mechanisms" and a sugar-free choline diet. Both later become separate products: Inspira-X (breathing) and BFS-based course titles (diet).
   - The 2023 market article sizes the breathing-device market two years before the Inspira-X filing. All of this is weak (0.3-0.4): nothing states that the product grew from it.
10. **Whitepaper and Neiry.** The whitepaper (submitted 2024-12-11) claims "collaborations with ... Neiry". The only documented relation is a 15,000 RUB referral contract dated 2024-12-02.
    - Evidence: `WP.pdf:p13`, `ASRP-CTR-2024-0001/README.md:5`. Weak, shared-date 0.4.

## Other findings
- ASRP.science 2026 articles (Inspira-X, Reincarnation, Chrono-regulatory) cite no earlier ASRP DOI (grep of the DOI prefixes in all three). The journal is not a citation chain; the chain stops at the 2025 whitepaper.
- The stress paper (2024-09) cites the ResearchGate id 370913525 in ref 19. The memory marks that id as disputed ("flagged fabricated"). The paper's own use is evidence that the id existed in 2024. Evidence: `GR.pdf:p15`.
- The asrpart interview (2024-12-18) links a ResearchGate preprint of the whitepaper (RG 384706504), five weeks before the journal publication of 2025-01-23. The registry holds a different id, 388438082.
- The Telegram bot's first commit is 2023-10-23 (ext repo log). Press says the bot was released in 2023, and the points balance exists from 2021.

## Questions for the owner
1. Was a dream-journal bot running in 2021 (the Kapusta balance migration of 2021-06-23)? Or was the points system built first for something else?
2. The 2024 forecasting paper cites Pavlov-Kokarev H-field work, but the 2026 hyperbolic-field journal report does not. Was that a deliberate cut for the patent?
3. Is the 2020 Artifacts-course material (crystals, artifacts) the intended conceptual root of the DAAT crystal, or only a shared topic?
4. Forecasting paper ref 33 cites a CycloWiki page "Banchenko V. Algorithm and its Applications" (`FC.pdf:p14`). Is that the same Banchenko Algorithm, or an older, unrelated one?
5. Does "Time as Medicine" (created 2026-01-26, no publish date) belong to the plasma study, and was it ever published?
6. Is the 2018 tarot book (ISBN 978-5-532-08114-7) the origin of the tarot course?
7. Was the 2020-03-22 Telegra.ph artifacts lecture written by Banchenko? The ASRP.art repo does not confirm it.

## Process note
The shared scratchpad is used by other groups. `build.py` there was overwritten by group B2 while I worked. I accidentally ran their `build.py` once, which regenerated their B2 output from their own spec; the B2 directory may be touched.
My outputs were produced before this and then patched in place in `B1/`.
