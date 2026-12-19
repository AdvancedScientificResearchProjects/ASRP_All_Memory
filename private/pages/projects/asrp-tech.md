---
visibility: internal
id: asrp-tech
kind: project
title: "asrp.tech (shared identity and portfolio)"
status: draft
updated: 2026-12-11
---

# asrp.tech

**What it is.** The portfolio site that carries ASRP's shared identity: projects, patents, team, partners, patrons,
events. The media and school point readers here. It is more than a portfolio site: Tech is the identity provider,
accreditation authority and commerce hub that the school, journal, media and ASRP.art depend on
[f:asrp-tech.code-hub-for-products] [f:asrp-tech.code-repo-map] (see [product code reality](product-code-reality.md)).
Content extraction found 11 of 12 planned pages [f:asrp-tech.site-11-of-12-pages]; the projects page code now lists
19 projects (18 at the 2026-07-09 extraction) [f:asrp-tech.code-site-projects-static].

## How it came to be
Built as the public hub of the ecosystem (Facebook and Telegram announce it) [f:facebook-asrp-tech.crosspost]
[f:telegram-asrptech.reach]. The collaborations page lists nine public partners [f:asrp-tech.public-partner-count].
The /gfs-model page does not exist (404) [f:asrp-tech.site-11-of-12-pages]; the forecasting product plane has been off
since a security fix [f:gfs.api-disabled-2026-08-06].

## Built on
- The ecosystem registry (projects, partners) [f:asrp-tech.public-partner-count]; the media channels [f:instagram-asrp-media.crosspost].

## Leads to
- Registration: the school and media send users to asrp.tech; the account made there works across the projects
  [f:media-to-school-to-journal.one-account-via-asrp-tech-owner-2026-11-20]. In code, sign-in is implemented
  [f:asrp-tech.code-oidc-identity-provider], but no e-mail can be sent, so accreditation submission is blocked
  [f:asrp-tech.code-no-email-delivery] [f:asrp-tech.code-accreditation].
- Patron and investor pages (money flows, see `pages/flows/money.md`).

## Honest status
- **Proven:** project count in the site code [f:asrp-tech.code-site-projects-static]; partner count [f:asrp-tech.public-partner-count];
  sign-in and accreditation code [f:asrp-tech.code-oidc-identity-provider] [f:asrp-tech.code-accreditation]; profile placeholders
  [f:asrp-tech.code-profile-placeholders].
- **Stated:** the site's statuses are the project's own [f:media-to-school-to-journal.reinforce-claim].
- **Open:** login, account and traffic behaviour (not documented).
- **Stated (site README):** accreditation requests cannot be submitted yet, because the platform cannot send confirmation e-mail [f:asrp-tech.accreditation-submit-blocked-no-mail].
- **Open:** traffic and live use; which payment switches are on in production (owner proposals).

## How to say it outside
"asrp.tech is ASRP's portfolio site"; use its pages as ASRP's self-description, not as third-party proof
[f:media-to-school-to-journal.reinforce-claim].
Contact for investors and partners: info@asrp.tech [f:asrp-tech.investor-contact-owner-2026-11-20]. Visual style: asrp.tech
leads, sub-projects follow it; no ratified brand book [f:asrp-tech.design-reference-owner-2026-11-20].
