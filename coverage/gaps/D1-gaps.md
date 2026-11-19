# D1 gaps: hyperbolic-field study repos (6 sources, 66 dirs)

Scope: sources/research-hub/studies/hyperbolic-{agricultural,blood-plasma,daat-crystal,emitter-programs,platform,saccharomyces}.
Tags: [documented] = a file proves it (path:line or hash). [stated] = a README/roadmap says it, not checked against data.
Note: coverage/registry-dirs.tsv was absent at run time (coverage/ dir emptied 00:15), so rows were built from coverage-files.tsv (66 dirs, same dir set). Re-check against the registry when it returns.
v1 already covers the six study stories, the thread hyperbolic-family, channels, the patent, OSF IDs and most per-study facts. The gaps below are the ones v1 does not hold.

## Gaps (what v1 does not know)

GAP-1 [documented] Provider-layer lineage across three repos. kind: method. suggested home: methods/llm-vision-provider-layer.
- asrp.science-llm (a separate app repo, materials/repositories.md:226, linked only to asrp-science) -> blood plasma providers.py "Adapted from asrp.science-llm/app/images/providers.py", 8 providers (OpenAI, Google, Anthropic, xAI, Groq, Mistral, Qwen, Bedrock): sources/research-hub/studies/hyperbolic-blood-plasma/original_research/scripts/llm_analysis/providers.py:3.
- -> yeast providers.py "Modeled on the BloodPlasma study's provider layer", with only the Anthropic / Claude Opus 4.8 entry active: sources/research-hub/studies/hyperbolic-saccharomyces/scripts/llm_analysis/providers.py:4.
- v1 maps mention "providers" only for plasma. The chain asrp.science-llm -> plasma -> yeast is not written anywhere.

GAP-2 [documented] One README/figure toolchain copied into five studies. kind: method, tooling-class. suggested home: methods/readme-figure-toolchain.
- tools/svgkit.py is byte-identical (md5 ea283f8b...) in agricultural, blood-plasma, emitter-programs, platform and saccharomyces.
- tools/verify_no_loss.py exists in all five and differs per study (five md5s). tools/build_facts.py, build_readme_excerpts.py, build_legacy_map.py and tests/test_no_loss.py follow the same pattern.
- The machinery is the `<!-- excerpt ... -->` and `legacy-anchors` blocks in the READMEs (e.g. saccharomyces README.md:106 "excerpt STUDY 2").
- v1 has no mention of svgkit, verify_no_loss or the excerpt mechanism (grep: 0 hits in maps/ and materials/).
- Owner relevance: the five repos share one generator, so a fix in one repo does not reach the others.

GAP-3 [documented] Blind LLM photo protocol: one family, two designs, undocumented link. kind: method. suggested home: methods/blind-llm-photo-panel.
- Agricultural scripts/llm_analysis/run_blind_panel.py:1-12 defines the protocol: neutral filenames, orientation A and horizontal-flip B as a position-bias control, 5+5 runs, Claude Opus 4.8 vision, winner plus confidence. Source frame: 2026-05-11 radish microgreens (results/llm_blind/runs.json meta).
- Saccharomyces results/llm_blind/ (blind_run_1.json, blind_run_2.json, KEY.json) has no flip or orientation string (grep: 0 hits in json and README). Its per-run design is not the same as agricultural's.
- Plasma runs blind multi-provider comparisons on 2026-02-25, 02-26, 03-12 and 03-14 (reports/ folders; dates per maps/studies/hyperbolic-blood-plasma.md).
- Gap: no note says which design was the reference, or that yeast dropped the flip control. [documented for the code, stated for the intent.]

GAP-4 [documented] Agent-ID roster is shared across studies and is not in memory. kind: person (role-based, not human), work. suggested home: methods/ai-agent-roles.
- 11 distinct ASRP-AGENT-* IDs appear in the DAAT (20 files) and emitter (4 files) repos.
- Emitter RAW_DATA/WORK_LOG.md:21-30 maps stages to roles and IDs: AcademicAgent 1A74AA49, Physicist D4C1A389, Domain Docs E3AF4F5F, Diagram Engineer 196E9103, Visual QA AF3C8DEC, and others.
- DAAT reports/evidence/*.json (e.g. meridians.json:5) credit "Evidence Research Agent ASRP (ASRP-AGENT-F1BFAEAC)".
- v1 knows the emitter roles (maps/studies/hyperbolic-emitter-programs.md, "Кто делал") but not the cross-repo ID roster or the DAAT evidence agent. The WORK_LOG itself states "No autonomous-agent runtime claim is made" (WORK_LOG.md:43).

GAP-5 [documented] DAAT evidence bases exist as structured records, not only as prose. kind: claim, fact. suggested home: facts/daat-evidence-bases.
- reports/evidence/: six JSON bases (meridians, chakras, biofield_water, crystals_biology, penrose_quantum_biology, assembly_point), generated 2026-11-17 under UNIFIED_ASRP_STANDARD v6.1, with PubMed E-utilities and Crossref verification (meridians.json:3-6).
- v1 cites the 719-source count (maps/studies/hyperbolic-daat-crystal.md:79) and the EVIDENCE_* docs only at summary level. The per-claim records were not read.

GAP-6 [documented] Study methods live in code, not in the prose. kind: method. suggested home: methods/daat-randomisation-power.
- DAAT scripts/analysis/randomize.py (7 KB) and power_analysis.py (11 KB) define the crossover randomisation and N for the human stage. STATISTICAL_ANALYSIS_PLAN (docs/) is the prose form.
- v1 cites power_analysis once. The randomisation logic is not described in memory. (Human stage has not started, per DAAT README "no human-subject data".)

GAP-7 [documented] Platform "Plants Study" and agricultural may be the same study under two names. kind: open-question. suggested home: projects/hyperbolic-agricultural (owner decision).
- Platform family table lists "Hyperbolic Field Plants Study: Germination and growth kinetics, Planned" (sources/research-hub/studies/hyperbolic-platform/guide/FAMILY.md:28; analysis/family-roadmap.md:38).
- The agricultural repo, active, is "Seed Germination, Plant Growth & Agricultural Yield" (hyperbolic-agricultural/README.md:9); the platform roster lists the same repo as "Plant and seed growth" (Active).
- Both describe germination and growth kinetics. Whether Plants is a planned second trial or a renamed first one is not stated in any file.

GAP-8 [stated] Plasma and yeast: "dependency" versus "siblings". kind: claim. suggested home: flows/hyperbolic-plasma-to-yeast (or directions/hyperbolic-field).
- Yeast README.md:235 (ecosystem excerpt): "depends on its companion blood plasma study for the meaning of channels 19 and 21"; README.md:245 (table): plasma "provided the plasma-system precedents for the directional channel hypotheses".
- Plasma README.md:363: "The studies are siblings; no code or data from one is imported into another."
- Both can be true (concept dependency, not code import), but the public wording differs. The directional claim (CH19 accelerates, CH21 decelerates) is carried from plasma (yeast README.md:252: "a source of hypotheses, not of evidence").

GAP-9 [documented] Yeast OSF registration ID does not match the memory's plants/caviar OSF. kind: fact. suggested home: facts/osf-registrations (verify before use).
- Repos: yeast osf.io/vxkum (README.md:20); plasma osf.io/8q42f; DAAT osf.io/m9h6g; platform/agricultural cite no plants ID.
- materials/identifiers.md:93 and chronology.md:95 give osf.io/Jgt3h for the plants and fish-caviar pre-registration (announced 2026-04-22) and mark it "ПОДТВЕРЖДЁН" after a 2026-07-14 direct verify.
- No file in sources/ contains "Jgt3h". The platform repo still says "TO VERIFY" (guide/FAMILY.md:32). Source and memory disagree; the memory's confirmation has no source line. Re-verify.

GAP-10 [documented] Emitter repo visibility is inconsistent across the family. kind: open-question. owner decision.
- Platform guide/FAMILY.md:27 "(private) ... PRIVATE, link TO VERIFY"; yeast README.md:246 lists the same repo as a public View link.
- Owner to decide which status is current; the emitter repo's own README was not checked for visibility.

GAP-11 [documented] Duplicate donor-level tree inside the plasma repo. kind: none (privacy). owner decision.
- hyperbolic-blood-plasma/ADVANCED_SCIENTIFIC_RESEARCH_PROJECTS/ (47 files) is a nested copy of the study, including per-donor folders (original_research/data/patient-0X). Not opened. Recommend the owner decide whether this copy belongs in a public repo.
- Agricultural reports/percipient_reports/ has a session folder whose name holds a participant's first name (v1 already flagged). Not opened.

GAP-12 [stated] Date spine across the six studies is not in one place. kind: timeline. suggested home: timeline.
- Dates per repo: plasma OSF 2026-01-25 (vs donor session 2026-01-24, OSF_PREREGISTRATION.md:14); plasma reports 02-25, 02-26, 03-12, 03-14; DAAT protocol v1.3 "March 2026"; platform OSF announcement 2026-04-22; yeast density analysis 2026-06-09; agricultural blind photo 2026-06-16, exp29 2026-06-29, microscopy 07-02, pattern-embedding 07-03, earlier samples 07-08; emitter RAW_DATA session 2026-11-10; DAAT evidence bases 2026-11-17.
- materials/chronology.md has some of these; it does not show the study-to-study order (plasma -> yeast precedents -> platform synthesis).

## Not read (sensitive or out of scope)

- Plasma original_research/data/ and processed/ (donor-level), the nested ADVANCED_... copy, agricultural reports/percipient_reports/ (participant sessions): metadata only.
- DAAT docs/internal/DAAT_internal_specification_DSP.docx: binary, not opened.
- DAAT EEG/GSR hardware references (README team table): mentioned, not followed.
- Russian mirrors (*.ru.md) in all six repos: treated as duplicates, not re-read.
- Emitter RAW_DATA third-party raw media, saccharomyces data/ photos, DAAT crystal photos: metadata only.
