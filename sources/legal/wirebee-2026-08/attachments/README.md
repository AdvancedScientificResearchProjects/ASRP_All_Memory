# Attachments to the letter of 10 August 2026

| # | File | Notes |
|---|---|---|
| 1 | `ASRP-1-article-corrected-EN-RU.pdf` | The article with the identified names removed |
| 1 | `ASRP-1-article-corrected-EN.md` / `-RU.md` | The same text as markdown, easier to mark up |
| 2 | `ASRP-2-portfolio-anonymised-EN-RU.pdf` | Client not named, industry not identified |
| 3 | `ASRP-3-portfolio-wirebee-named-EN-RU.pdf` | The same text with WireBee named |
| 4 | `ASRP-4-consent-to-publication-EN-RU.pdf` | For signature, English and Russian in one document |
| 5 | `ASRP-5-reference-Temnorod.pdf` | One page, for signature |
| 6 | `ASRP-6-reference-Vatamanuk.pdf` | One page, for signature |
| 7 | `ASRP-7-reference-Boruz.pdf` | One page, for signature |

Files carry an `ASRP-` prefix and the attachment number from the letter, so
they stay identifiable and in order once saved on the recipient's side.

## The reference letters

One file per signatory, each a reference for ASRP as a firm rather than for an
individual, each on a single page with a signature line. Separate files so a
signer reads only their own text, and so a refusal by one does not carry the
others with it. Nothing in them is marked as a draft.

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

The portfolio entries and the consent are bilingual: one file each, English and
Russian together, so the reader takes whichever language they prefer and there is
one document rather than a pair. Navigation and section headings are bilingual in
a single table, not repeated once per language. The reference letters are English,
since they are written to be shown to third parties.

## Rebuilding

Sources are `projects/cloud-telephony-platform/` on `main` of
`asrp-portfolio-public` for the anonymised variant, and
`ASRP-3-portfolio-wirebee-named-source.md` here for the named one. Both are
already interleaved English and Russian, so render them directly with
`scripts/build_pdf.py` — do not run `split_lang.py`, which would produce
single-language versions. Build from a directory containing a `meta.yaml`
with `org: asrp` so the letterhead resolves.
