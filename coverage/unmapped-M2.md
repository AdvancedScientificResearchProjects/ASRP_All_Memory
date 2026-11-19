# Unmapped rows - group M2 (claims-ledger.md, open-questions.md)

Every `C*`, `S-*` row of claims-ledger and every `XXX-n` row of open-questions became at least one fact (origin lines in facts/). Below are lines with content not turned into facts, and the owner queue.

## owner queue

`needs-owner` open-questions rows (also stored as open facts, `ledger:` = row id); they go to QUESTIONS-FOR-OWNER.

- AXA-2 (axionetic-art, open-questions.md:40): ASRP.art's rights to method RU 2848137 (OQ-017) are unknown: no licence/assignment found; founder and attorney decisions OQ-023..OQ-053 are open (52 of 53 OPEN-register rows).
- DRF-2 (asrp-drift, open-questions.md:55): Owner must align the 'holder = TOO' wording (the application has applicants not a holder; individuals unnamed), the Russian spelling and graph id of the third team member, FBHFS and Biophotonic repo URLs and PDF checksums.
- DRF-5 (asrp-drift, open-questions.md:58): What GFS actually consumes from drift, if a flow exists, is documented on neither side; EEG hardware models are TO VERIFY; the content of the 184-page BCI review (PDF must be read) is unknown.
- AGR-1 (hyperbolic-agricultural, open-questions.md:66): The protocol v8.3 text is absent from the repo; the 15,600-seed goals and design cannot be traced to it; which crystal is in arm G7 (DAAT or other) and further folder security-level placements are unresolved.
- AGR-5 (hyperbolic-agricultural, open-questions.md:70): Participant consent to be mentioned in the (public) percipient layer of the repo is not recorded.
- BLP-5 (hyperbolic-blood-plasma, open-questions.md:82): A personal e-mail of an external collaborator remains in three mirror files (removal is for the maintainers); donor consent and screening are not confirmed by any artifact; the article's publication, DOI and journal are not named (external fact).
- DAT-1 (hyperbolic-daat-crystal, open-questions.md:92): The repo has no guide/EVIDENCE.md, OPEN.md or FIGURES.md pages in main or in branch fix/showcase-rules-2026-11; reconciliation C16 rests on the earlier reading; repeat after restructuring the repo.
- EMP-3 (hyperbolic-emitter-programs, open-questions.md:102): Provenance of the 8 programs is undocumented while the transform is pending; Great Pyramid recordings lack source/licence (names resemble video-platform IDs); research protocol and session logs not in repo; what the 'Avaddon system' is; how Adam Kadmon normalises; where the emitter is described; whether channels 14/17/19/21 match other studies' channels.
- PLT-2 (hyperbolic-platform, open-questions.md:113): 'holder = company' wording in metadata.yaml and the old README with unnamed applicants (needs owner correction); a link to the private Emitter Programs repo; the graph holds unsourced details (a Cortical Labs counterparty note, role/personal fields of nodes) - source or remove before wider release.
- PLT-5 (hyperbolic-platform, open-questions.md:116): External sources needed: verify the three-dimensional-time DOI; DOI of the dispersion-and-cancer article; OSF registration of the plant and caviar studies; whether the plasma effect holds beyond one operator.
- SAC-5 (hyperbolic-saccharomyces, open-questions.md:128): Access outside the repo is needed: the OSF page (what was registered 2026-04-04, DOI 'TBD - pending'), the handwritten lab journal (3 pages, only a transcription in repo), original HEIC files; the hardware lead's statement on channels; the staining recipe; the randomization log; the 'blue whales' citation.
- QTD-2 (qtdsa, open-questions.md:137): Security level for the public repo (four levels defined, none assigned); who fills in the team composition ('TBD') and when; investment contact ('pending', no URL).
- UAP-5 (uap-reverse-engineering, open-questions.md:150): Decisions needed: OSF preregistration and patent-filing intent; sources (letters, replies, dates) for each outreach claim in the graph or removal of the nodes; name and link of the course repo; the FBI date 2026-04-19 (sole YouTube author) is not verified.
- DRM-4 (banchenko-dream-research, open-questions.md:161): The KZ application number and applicants for the 'Banchenko-Technology Set' are not recorded; the Track 3 article text is missing; the original source of the press piece on Track 2 was not found; hops 2-4 'dreams to bot to GFS to forecasts' are unproven (forecast action hidden in the live bot, GFS API reported unavailable 2026-11-19).
- GFS-1 (global-forecasting-system, open-questions.md:169): Eight owner forks D1-D8 are queued, not resolved: Polymarket betting; the truth about the pass count; grammY bot; how GFS will return a callable endpoint; Foresight vs Forecasting; 8 public claims that did not survive checking; GMS status; fixing study_repo: null.
- GFS-2 (global-forecasting-system, open-questions.md:170): Server access needed: whether the second /analyze entry (GraphQL on the corporate site) is alive; whether nginx matches the committed config; whether NCI SBIR/IONS is the same application as the cancelled solicitation or a new one; identities of three unmatched names; whether a config defect bit in production; 14 TO VERIFY gaps.
- GMS-1 (gms, open-questions.md:181): TODO: owner - the Kazpatent application number for GMS (not in the registry, not asserted); Russian spellings of three team members' surnames; URLs for investment enquiries; whether intake/ stays in the public repo.
- INX-1 (inspira-x, open-questions.md:192): Content of article 10.66082/asrp-2026-001 (abstract, N, results - extract only from the DOI page); the list of 22 methodologies; roadmap dates; crowdfunding date; check of the DAAT protocol against Inspira-X channels; which signal Inspira-X passes to drift - all unknown.
- JRN-4 (asrp-science-journal, open-questions.md:206): No reviewer, editor, report, submission/acceptance date although the old README calls the journal peer-reviewed; ISSN; ethics/consent for article 001 participants and article 003 donors; raw data (local); English full text of 002; Crossref replies not saved.

Owner-queue summary Q1-Q11 (open-questions.md lines 215-225; aggregation of the rows above, no new facts):

- open-questions.md:215: | Q1 | Патентообладатель: «ТОО держит» против заявителей-физлиц — сверить формулировки `holder` в метаданных и README (нужна правка у владельца или инструмент уступки) | DRF, PLT, INX, GFS, GMS | DRF-2, PLT-2, INX-2, GFS-3, GMS-4 |
- open-questions.md:216: | Q2 | Стадия и заявители KZ 2025/1095.1 (FBHFS) и KZ 2025/0914.1 / 1097.1 (Inspira-X / biophotonic): подтвердить по реестру или самой заявке и поправить репо, где неверно | PLT, AGR, BLP, SAC, EMP, INX, JRN | PLT-1, AGR-4, BLP-6, SAC-4, EMP-4, INX-2, JRN-2 |
- open-questions.md:217: | Q3 | Исходы и права по ASRP.art: KZ 380648 (экспертиза), PCT (восстановление), RU 2848137 (права), вопросы поверенному OQ-040/041 и решения OQ-023…053 | AXA | AXA-1, AXA-2, AXA-3 |
- open-questions.md:218: | Q4 | Согласие участников и доноров, этика: перципиенты на планшетах агро, доноры плазмы, участники статьи 001, перципиенты ECP (эскизы), лишний персональный e-mail в зеркале плазмы (удалить?) | AGR, BLP, JRN, UAP | AGR-5, BLP-5, JRN-4, UAP-5 |
- open-questions.md:219: | Q5 | Решение по публичности и состав команд: security-уровни, видимость репо/`intake/`, URL запросов об инвестициях, русские написания, состав команды QTDSA | AGR, QTD, GMS, DRF | AGR-1, QTD-2, GMS-1, DRF-2 |
- open-questions.md:220: | Q6 | Очередь решений GFS: D1–D8 (ставки Polymarket, число пассов, endpoint, naming Foresight/Forecasting, 8 публичных утверждений, статус GMS, исправление `study_repo: null`); доступ к серверу (второй вход, nginx, дефект конфигурации); NCI SBIR/IONS; три несопоставленные личности | GFS | GFS-1, GFS-2 |
- open-questions.md:221: | Q7 | Происхождение и полнота данных: 8 программ эмиттера без происхождения, записи пирамиды без лицензии; рецептура окраски, лог рандомизации, замороженный текст OSF, лабжурнал (дрожжи); текст протокола v8.3 и кристалл G7 (агро); статья Трека 3 и пресс-публикация (сны) | EMP, SAC, AGR, DRM | EMP-3, SAC-5, AGR-1, DRM-4 |
- open-questions.md:222: | Q8 | Решения по UAP: OSF-пререгистрация, намерение подавать патент, источники для outreach-узлов графа (или удаление узлов), репо курса, дата события ФБР | UAP | UAP-5 |
- open-questions.md:223: | Q9 | Журнал ASRP.science: рецензирование/ISSN/этика/сырые данные (при заявленном «peer-reviewed»), английский текст статьи 002 | JRN | JRN-4 |
- open-questions.md:224: | Q10 | Inspira-X: извлечь результаты статьи 001 со страницы DOI, перечень 22 методик, roadmap и дата краудфандинга | INX | INX-1 |
- open-questions.md:225: | Q11 | DAAT Crystal: страниц `guide/` в репо нет — решить, делать ли витрину (сверка C16 без неё держится на прежнем чтении) | DAT | DAT-1 |

## other unmapped lines

- claims-ledger.md:14-17, 19-27, 29-37, 39-41 (preamble, legend, key, invariant): meta/definitions of the ledger itself; replaced by schema status/external fields.
- claims-ledger.md:72: note that C15-C28 research claims are 'exploratory / unsupported' (C16, C18-C21): evidence-level summary; already carried by each fact's status.
- claims-ledger.md:74-78: commentary that the v1 canon inherited founder-disclosed figures (C4-C7) from MONEY_FLOW without verification; process finding about v1 memory, not a fact about an entity (the effect is encoded in C4-C7 facts: status stated, external no).
- claims-ledger.md:84: MONEY_FLOW:82 self-admission 'Numbers without explicit anchors are deliberately omitted' (marketing one-pager, not a financial report): meta-comment on the source MONEY_FLOW.md; no entity for that file.
- claims-ledger.md:85: pointer to investigations/2026-07-14-moneyflow-geography.md (investigation snapshot, not canon).
- claims-ledger.md:87-89: description of the S-* block and repo gaps (hyperbolic-daat-crystal has no guide/ pages, qtdsa only EVIDENCE): covered by DAT-1 / QTD-3 facts.
- claims-ledger.md:185: totals (91 rows: claimed 44, not-done 14, proven 33): derived statistic.
- claims-ledger.md:187-191: 'invariant of circulation' (lifecycle process rule for ledger rows): process, not a fact.
- open-questions.md:14-17, 19-29, 31, 209-211, 227: preamble, class counts (27/13/12/19 = 71), headings, 'Досье:' lines linking to maps/studies and repo names: navigation/meta.
- Out of scope (none removed): the rows were checked for oncology/crowdfunding content; C22 mentions UAP-adjacent oncology only as a graph node that the repo says has no patent under it - kept as part of S-UAP-6 (no oncology content stated as fact). C-rows touching crowdfunding: none beyond S-INX-6 'crowdfunding date' (open item kept as a date question, no crowdfunding content).
- Personal data: BLP-5 (a personal e-mail of an external collaborator in mirror files) is recorded only as 'a personal e-mail', no address; C5/C4 patron amounts are on entity facts with external: no. Names of three applicants were not written into facts.
- Compound rows: open-questions rows are one fact per row (not split further) to preserve row-level origin; sub-items remain in the claim text. Table rows of S-* with multiple clauses are likewise one fact per row.
