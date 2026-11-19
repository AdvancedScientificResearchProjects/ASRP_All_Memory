**English | [Русский](SECURITY.ru.md)**

[← asrp.memory](../README.md) · [Guide index](README.md)

<div align="center">

# Security and sensitivity

</div>

## Three tiers of sensitivity

This repo uses its own 3-tier sensitivity model ([`memory-policy.md`](../memory-policy.md)), not a generic public/internal split:

| Level | Meaning |
|---|---|
| 🟢 **Public fact** | Verified fact from a live source, external ID, or public site — no PII |
| 🟡 **`sensitivity: internal`** | Own verified-but-sensitive business facts — draft deal terms, pipeline forecasts, unconfirmed revenue claims. Never counterparty/personal PII (names, IIN, bank details) even when the deal fact itself is recorded |
| ⛔ **Forbidden** | Secrets/tokens/credentials, student PII (EEG/genetics/GSR/dream diaries), unpublished pending-IP oncology observations — never in git, ever |

Repository visibility is **Private** at the GitHub level, and — per standing decision — **this brain never publishes**, regardless of GitHub visibility settings. A future public-facing surface, if it ever appears, would be a separate, purpose-built repository over already-public sibling repos, never a clone or mirror of this one.

## What never goes into git

- **Secrets, tokens, credentials** — never.
- **Student PII** — EEG, genetics, GSR, dream diaries from the bot or platform of arcanum12th. Protected databases and a pointer manifest only; in git — never.
- **Unpublished oncology observations** (pending IP) — only by an explicit owner decision, only in a private repository (`update = none`, access restricted at GitHub level).
- **Large copies of sources and binary bytes** — kept outside the clone path (a stub plus a pointer); repositories above about 100 MB are mounted with `update = none` or as an "abstract + pointer" stub repository.
- **Duplicates of canon** and **external forks** (mirrors of someone else's open source) — not ASRP memory.

## Sensitive but verified: the second tier

Between a public fact and forbidden PII there is a class: ASRP's own verified but sensitive business facts. The rules for recording them:

- State the fact neutrally: raw values plus a citation (file:line or source). Keep the fact apart from editorial interpretation.
- Tag the record `sensitivity: internal` in its frontmatter.
- No counterparty or personal PII: no signatory names, IIN, contacts or bank details, even when the deal fact itself is recorded. A sole proprietor whose legal name is a personal name is treated as PII.
- Projected or draft numbers are marked as such, not as realised; founder-disclosed is not third-party-verified.
- The repository stays private for such rows.

## Restricted sources

Two submodules carry a lock mark in the index: `contracts/asrp/` (contracts and deals) and `data-dumps/education-backup/` (a database dump with student PII). Never quote them and never copy counterparty or student data out of them. `asrp.contracts` ignores `*.md` by design. Restricted repositories carry `data_classification: RESTRICTED` in their passport and add a no-PII warning to the README. Contracts and the dump are `update = none`: they are not cloned unless someone asks.
