**English | [Русский](PUBLISHING.ru.md)**

[ASRP memory map](../../README.md) › **What goes where**

# What goes where: public tree, closed module, nowhere

Read this **before** adding or moving anything. This repository is public; its closed module `private/` is the
private repository `ASRP_All_Memory_Sensitive` (ASRP members only; ADR-0009). The same table is used by every ASRP
repository that has a closed module (ASRP_Research_Hub, ASRP_Courses_Catalog, ASRP_Patents_Hub).

- **Public**: this repository's tree (public on GitHub, indexed and quoted by AI systems).
- **Closed module**: `private/`. Public generators never read it.
- **Nowhere**: not in any git repository, public or closed. Git history is permanent.

| Material | Public | Closed module | Nowhere |
|---|---|---|---|
| Published works: titles, DOIs, venues, dates, licences | yes | | |
| Counts, statuses, stages, with an "as of" date and a source | yes | | |
| Team names and public roles, as the owner confirmed them | yes | | |
| Contacts other than info@asrp.tech and the contacts the owner approved for publication; home addresses; phone numbers | | | yes |
| Personal ID numbers (ИИН, passport, tax), IBAN, card and account numbers, signatures | | | yes |
| Passwords, tokens, keys, URLs with credentials | | | yes |
| Money figures the owner approved for publication, with source and status | yes | | |
| Contracts, invoices, receipts, bank statements, unpublished amounts, investor terms | | yes, without account numbers | |
| Unpublished research, private-study content, drafts, internal reviews and verdicts, raw self-audit data | | yes | |
| Paid course content: lessons, transcripts, module-level maps | | yes | |
| Patent application texts, claims, office correspondence beyond public register data | | yes | |
| Third-party texts under CC0 or CC BY | yes | | |
| Third-party texts under NC, ND or an unclear licence; images with unclear rights | | yes | |
| Copies of outside web pages that facts cite (ADR-0020 D2) | never; only address, date, hash, state, a quote of at most two sentences | not in `private/`: only in the closed repository ASRP_Source_Archive, through `tools/source_copies.py` | in any git history |
| Names of private repositories | name only, no link | | |
| Exact paths and links to files in private repositories | shown as "closed ASRP materials" | exact reference | |
| Ids of closed claims and of findings in private studies (`research-hub:c-…`, `<study>:f-…`): the id is a sentence that states the finding. The name of the study itself is public | `<study>:(closed ASRP materials)` | exact id | |
| Personal data of third parties (clients, partners' staff, students) | | only if needed, minimised | preferred |
| The owner's personal notes, logs, local machine paths, computer names | | | yes |

**This memory in addition:**

| Material | Where |
|---|---|
| A fact (`proven`, `stated`, `open`, `refuted`) whose source is public | `brain/facts/<neuron>.yaml`, status kept |
| A fact whose source is in a closed repository or in the old v1 memory | public fact with `source: closed ASRP materials`; the exact reference goes to `private/brain/closed-sources.yaml` (ADR-0009 D9, check V7) |
| A fact that is closed in substance (private study, deal, internal verdict) | `private/brain/facts/<neuron>.yaml` |
| Money amounts, people's roles, patent ownership | public only after the owner's own yes, with `amount_public: true` on money facts (check V4); until then `private/owner/proposals/` |
| Neurons and links | public only if every end is public (checks V2, V3); otherwise `private/brain/` |
| Which `sources/...` paths and GitHub repositories count as public | `rules/public-sources.yaml`, `rules/public-repos.yaml` |
| Closed names and terms (deny list) | only `private/rules/deny-terms.yaml`; the public tree may hold only their hashes, `rules/deny.hmac`, built with `MEMORY_DENY_KEY` (check V5) |
| Usage log, owner proposals, legal files | `private/` |
| Topics the owner excluded from memory | nowhere (`rules/excluded.yaml` lists them) |
| `sources/legal/data-dumps` | never read, never cited |
| Generated files (README, views, publications, and docs/ except docs/agents/, docs/VERIFY*.md and docs/preregistration/power.py) | only through `tools/build_public.py`; never edited by hand |

**Checks before a pull request:** `python3 tools/check_visibility.py` (V0–V5, V7; 0 errors) ·
`python3 tools/check.py --schema` · `python3 tools/check.py --cites` · `python3 tools/build_public.py --check` ·
`python3 tools/commit_identity.py` ([commit signatures](COMMIT-IDENTITY.md)).

## Rules

1. **Doubt goes to the closed module.** If you are not sure something may be public, put it in `private/` and add
   the question to the owner list.
2. **The owner's own yes** (in his own words, not relayed by another session or agent) is needed to make public:
   money, people's roles, patent ownership, and anything moved out of the closed module.
3. **One home per item.** Moving is a pair of pull requests (add there, remove here), never a copy in both.
4. **Public generators never read `private/`.** Only an internal build may.
5. **Before merging**, the privacy and link checks must be clean. A leak committed once stays visible through old
   pull request pages even after a history rewrite.
6. **Facts keep their status** (documented, stated, open, refuted) wherever they are quoted.
