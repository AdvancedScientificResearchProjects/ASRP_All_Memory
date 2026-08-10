# Attachments to the letter of 10 August 2026

| # | File | Notes |
|---|---|---|
| 2 | `2-portfolio-anonymised-EN-RU.pdf` | The entry as published: client not named, industry not identified |
| 3 | `3-portfolio-wirebee-named-EN-RU.pdf` | The same text with WireBee named |
| 4 | `4-consent-to-publication-EN-RU.pdf` | For signature, English and Russian in one document |

Attachment 1 — the article, for marking under section 3 of the letter — is
not here; export it from the platform where it was published.

## How variant 3 differs from variant 2

By naming the client, and by nothing else. The engineering text is
identical line for line. Four passages change: the byline gains
**Client: WireBee Inc.**; the notice at the top reads "published with the
client's consent" instead of "anonymized"; the FAQ question "why is the
client not named" becomes "what is deliberately not published here"; and
the footer attributes the work to WireBee.

The industry is not restored, and no vendor, table, tool, or
configuration name is reintroduced. Both variants were checked against
the five items identified in WireBee's notice — none appears in either.

## The consent document

Bilingual, clause by clause: each provision in English then in Russian.
Clause 8 states that the English text prevails on any discrepancy, which a
bilingual instrument needs — without it a translation difference becomes a
dispute of its own. English prevails because the Agreement itself is in
English.

Source: `../consent-to-publication-bilingual.md`. The single-language
version it replaces stays in `../consent-to-publication.md`.

All three attachments are bilingual: one file each, English and Russian
together, so the signer reads in their own language and there is one
document to sign rather than a pair.

## Rebuilding

Sources are `projects/cloud-telephony-platform/` on `main` of
`asrp-portfolio-public` for the anonymised variant, and
`3-portfolio-wirebee-named-source.md` here for the named one. Both are
already interleaved English and Russian, so render them directly with
`scripts/build_pdf.py` — do not run `split_lang.py`, which would produce
single-language versions. Build from a directory containing a `meta.yaml`
with `org: asrp` so the letterhead resolves.
