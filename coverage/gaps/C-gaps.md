# Group C gaps (courses, Arcanum12th sites, courses-hub)

Marks: **[documented]** = file proves it · **[stated]** = someone says so in a file · **[inferred]** = my link, not in the text.
Paths: EXT = /Users/mykhailokapustin/.cache/asrp-memory-v2/ext ; MEM = /Users/mykhailokapustin/Projects/asrp/asrp.memory

## Top gaps (v1 does not know)

1. PRP course is absent from v1 as knowledge. Repo row only (MEM/materials/repositories.md:91). It is "PRP / L-PRP" platelet-rich plasma protocols plus the "Happiness Formula" = combined PRP + Hyperbolic Field Protocol (L11). [documented] EXT/prp-happiness-formula-course/README.md:126. Kinds: project, method. Home: `projects/prp-happiness-formula`.
2. PRP module 05 is a clinical indication list (dermatology/aesthetics, musculoskeletal, intimate restoration, ...). [documented] EXT/prp-happiness-formula-course/modules/05-pokazaniya-k-primeneniyu-l-prp/content.md:3. Medical claims: needs owner decision and a claims-ledger entry before any ingest. Kind: claim.
3. Non-obvious link: PRP L11 "Hyperbolic Field" protocol to the v1 hyperbolic-blood-plasma study. [documented] title only (README.md:126); the link to MEM/maps/entities/hyperbolic-blood-plasma.md is [inferred] from the name overlap, text not checked.
4. Platform course index omits 3 courses. EXT/asrp-courses/course-repos/courses.tsv has 13 course rows; body-building, finsler-geometry and prp-happiness-formula are absent (grep count 0) although the repos exist. [documented]. Finsler also has a public catalog card (MEM/sources/website-content/arcanum12th/catalog/finsler-geometry/card.ru.md:1-5). Home: `facts/arcanum-course-platform-ids`. Owner decision: publish or not.
5. uap course has no platform id yet: courses.tsv last row course_id = `pending-platform-course-id`. [documented]. Home: same facts page.
6. Owner taxonomy ruling N-9 (2026-09-07): canonical set = lesson + homework (module-level homework); assignments/exams/labs/lectures/projects/readings are not shipped and not justified. [documented] MEM/sources/courses-hub/docs/OWNER_NOTES_RECONCILIATION.md:174-186. Not in v1 (no grep hit). Home: `decisions/course-taxonomy`. Content gap: embedded labs/ holds only a README although the owner's note cites 24 claimed labs (line 186); uap labs/ (18 files) and lectures/ (9 files) hold content with no v1 home. Owner decision: keep that content or drop it.
7. N-10 fork is still OPEN and the owner calls it "the main question of the whole effort": arcanum12th-native repo (A) vs GitHub as draft with manual upload (B). [documented] OWNER_NOTES_RECONCILIATION.md:201-218. Not in v1 (no hit for "N-10" or "arcanum12th-native" in MEM outside sources/). Also in that note: 1044 broken links in embedded-systems, bilingual mode wrong on 52/52 (line ~215). Home: `decisions/course-format-owner-notes`. Owner decision.
8. Other owner rulings already made and absent from v1: front-matter dropped, one content = one YAML (N-3, N-11), bilingual mode removed (N-1), provenance footer moves to YAML (N-8). [documented] same file. Home: `decisions/course-format-owner-notes`.
9. Course module text is generated bootstrap, not authored. [documented] EXT/ai-agents-course/.asrp/project.yaml:1-3 (schema asrp.project_bootstrap.v1, generated_at 2026-09-14); MEM/maps/courses/ai-agents.md states "author of lessons not specified". Implication: lesson claims need status draft, not verified.
10. Shared CourseKit scaffold: each CourseKit module skeleton opens with the same "Цель / Результат / Source Guidance" headings; the identical lead line appears in 5 of 15 content.md files in each of 8 courses (ai-agents, artifacts, breathing, communication, robotics, rtos, security, tarot). [documented, grep count]. Treat as template; the 14 `.asrp/` trees are template duplicates.
11. Lesson-level depth is not in v1. Course dossiers are 57-109 lines (MEM/maps/courses/*.md) against 36-file module trees; embedded has 117 content.md incl. case studies modules/15-buran-onboard-case-study (58 files), modules/14-drakon-visual-language (82 files). [documented]. Suggested home: `projects/course-<slug>` lesson index (kind: method, work).
12. Person entity missing: Dmitry Pavlov is the research base of the finsler course ("На основе исследований Дмитрия Павлова", card.ru.md:5). [documented]. He appears in MEM/materials/aliases.md, relations-ledger.md and open-questions.md but has no maps/entities page. Home: `people/dmitry-pavlov` (person·external).
13. Unverified landing counters are cited in relations-ledger.md:68 but not in materials/claims-ledger.md (grep "250K", "1 800", "98%" → no hit). [documented] source: MEM/sources/website-content/arcanum12th/migration-skipped.md:28-30 (250K+ students, 1 800+ courses, 98% satisfied). Home: claims-ledger, status external-unverified.
14. Owner-decided quality claims about embedded: "1044 broken links in 105 of 234 contents" [documented] OWNER_NOTES_RECONCILIATION.md:56. Kind: claim, status draft. Home: `facts/embedded-course-link-audit`.

## Sensitive and third-party (kept out; metadata only)

15. Student data (not opened): lucid-dreams and tarot knowledge/platform-snapshot are platform DB exports including homework tables (filenames only, e.g. backup-export/_raw/tables/homeworks_content.json); extrasensory docs/reviews student-journey files (3); prp references/student_feedback.md and agents/student-persona.md; uap .opencode/agent/student-psychologist.md. [documented by file names]
16. Third-party copyrighted corpus (metadata only): extrasensory knowledge/research (216 papers); lucid knowledge/research (44 files incl. SRC-004 Dresler 2012 PDF); prp source-pdfs (3); uap sources/HAL5 talk PDF + transcript.
17. Arcanum documents: all 69 article dirs are cited by slug in MEM/maps/articles/school.md (grep). Only gap: the 4 sensitive metadata.yaml files are not opened, and topics/ (8 files) is a duplicate navigation index (skip).

## Non-obvious links (for the brain)

18. Dream-matching idea: 12thArcanumBot 2023 README "technology will find matches between dreams" [documented] EXT/12thArcanumBot/README.md:4-5. Already linked in MEM/maps/entities/arcanum12th-bot.md:38, so cited; link to pub-dream-synchronisation is [inferred].
19. courses-hub owner notes connect the embedded-systems repo defects to the N-10 fork (line ~157, 215). Link: decision ↔ quality claim. [documented]
20. asrp-courses legacy video pipeline (README): Whisper transcription + ChatGPT titles + ffmpeg covers → TikTok/YouTube channels (MEM/maps/entities/tiktok-arcanum12th.md). [documented README; link to channel is [stated] by name only]
21. uap course agent team is modelled on the PRP agents tree [documented, already in MEM/materials/relations-ledger.md:912]; cited.

## Needs owner decision

A. N-10 fork: arcanum12th-native repo vs GitHub draft (item 7).
B. Keep or drop lab/lecture/exam content the owner's taxonomy removed (embedded labs, uap labs/lectures) (item 6).
C. PRP: publish status and medical claims review (items 1-2). Dermatology/intimate-restoration indications need a safety owner.
D. Publish or hide body-building, finsler-geometry, prp-happiness-formula on the platform index (item 4); assign uap platform id (item 5).
E. Whether the unverified landing counters should be removed from the site or marked (item 13).
