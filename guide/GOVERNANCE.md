**English | [Русский](GOVERNANCE.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Governance and open questions

</div>

## Caveat flags and their state

Recorded as caveat-flags in [`materials/identifiers.md`](../materials/identifiers.md) (§ CAVEAT-ФЛАГИ, items a–h) — they don't block the memory's operation. The table tracks the governance items and their current state; resolved rows are kept for history, the registry is the source of truth:

| # | Item | Detail | State |
|---|---|---|---|
| 1 | **UK entity DISSOLVED** | `Companies House 11022831` — DISSOLVED (2019); the earlier internal "reinstatement" data was refuted by a direct registry check | ✅ Resolved 2026-07-14 — caveat (a) |
| 2 | **IP under personal accounts** | 7 patent repos (`denisbanchenko`) + 3 of 4 US Copyright registrations are not on the org — single point of failure for the core IP portfolio | 🔴 Open, owner decision — caveat (b) |
| 3 | **`SUBMODULE_PAT` not configured** | Without it `bump-submodules.yml` can't update private-submodule pointers (workflow no-ops safely) | 🔴 Open — not a registry caveat; secret state is not checkable from the repo, see [`.github/workflows/README.md`](../.github/workflows/README.md) |
| 4 | **Inspira-X + Body Food patents pending** | Absent from the Kazpatent cabinet — owner-ruling: they exist in another patent account, materials pending | ⚖️ Ruled 2026-07-15, ⏳ materials pending — caveat (h) |

## The other caveats of the registry

The registry carries eight flags, a to h. Besides the four in the table: (c) two "patents" without a number (GMS and Banchenko-Technology) — typing to be confirmed by the owner, no number is invented; (d) publications without an entity page — closed 2026-11-19; (e) three scientific hand-edits that are not in the upstream seed or kumu and would be overwritten by a regeneration; (f) the kumu migration must not run before the upstream is fixed; (g) a Moldova address of a participant, not a registered entity (leaning: an address annotation, not a jurisdiction). On 2026-11-19 the documents were found to diverge from the 2026-07-14 and 2026-07-15 owner rulings on patent numbers; the rulings were not changed and are marked for the owner's review.

## Open decisions of the owner

<!--n:owner_decisions-->14<!--/n--> items, taken from the section "Открытые решения владельца" of [`investigations/2026-11-19-agent-navigability.md`](../investigations/2026-11-19-agent-navigability.md) (a snapshot of 2026-11-19, not canon).

Patents and legal:

1. In every documented application the applicants are natural persons; the LLP is only the correspondence address and there is no assignment document. Decide whether to formalise an assignment.
2. A Kazpatent request of 2026-05-18 for a Kazakhstan patent attorney; the deadline for the drift application `2026/0347.1` was 2026-08-18 and has passed. Check the state of the applications in the cabinet.
3. `2026/000010` (Axionetic): by the documents it is a separate PCT application deemed withdrawn on 2026-05-12; the owner's "renumbering" ruling stays in force and a review block was added to the page.
4. A Body Food application is not found in the documents; `KZ 37070` occurs in the sources with no confirmed status.
5. 53 files outside the submodules in `sources/legal/` (wirebee-2026-08, portfolio-withdrawn-2026-08, osnova-2026-08) need a review for personal data.

Memory and schema:

6. All dossiers and the <!--n:ent_draft-->24<!--/n--> new pages are `draft`: approve or return them.
7. The <!--n:candidates-->144<!--/n--> entity candidates and <!--n:conflicts-->145<!--/n--> discrepancies in `materials/relations-ledger.md` are not triaged.
8. ADR-0004 has `status: accepted`, a value that is not in the schema vocabulary: extend the vocabulary or change the status.
9. `scripts/gen-entities.py` erases manual edits on regeneration; it is currently guarded by the `--force` flag.
10. One ResearchGate id is disputed; participants' cities in `identifiers` run against the personal-data rules.
11. <!--n:repos_unclassified-->19<!--/n--> unclassified repositories in `materials/repositories.md`.

Access and external:

12. A fix to `.github/workflows/README.md` is not pushed: the token lacks the `workflow` scope (`gh auth refresh -s workflow`); the patch lies outside the repository.
13. `arcanum12th-documents`: the passport sits on the branch `chore/passport-uniform` with no shared history with `main` — merge by hand.
14. The GFS forecast API has been unavailable since 2026-08-06 (per records in the sources).

Not done and left beyond the checkpoint: reading the code of repositories and the binary course and study materials; material links for sites, presentations and press.
