---
id: content-to-platform
kind: flow
title: "Flow: workspace content to the school platform (api_sync)"
status: draft
updated: 2026-11-20
---

# Content to platform (api_sync)

**What it is.** How the school's articles get from an author workspace onto arcanum12th.education, and the intended
editorial AI that would format future articles.

## Evidence status
- **file:** every article file in the author workspace carries `api_sync` frontmatter and the status published
  [f:content-to-platform.api-sync-110]. The backlog is empty at the snapshot (all published).
- **self-report:** the workspace README describes a sync script and an orchestrator CLI; `launch.sh` starts a Cursor-CLI
  orchestrator [f:content-to-platform.launch-cursor-orchestrator].
- **claim only:** a working automated pipeline. The named script and orchestrator are absent from the repository
  [f:content-to-platform.sync-tooling-absent]. The same gap exists for courses: no course repo records a platform id
  [f:arcanum12th-education.courses-remote-id-empty], and the owner has ruled that GitHub is the canonical copy [f:arcanum12th-education.n10-github-canon-owner-2026-11-20].

## How it came to be
The workspace holds the author's Russian articles; the frontmatter shows they were pushed to the platform once with a
recorded sync flag [f:content-to-platform.api-sync-110]. The editorial agents add the goal of formatting all future
articles automatically [f:content-to-platform.editorial-agents-intent].

## Built on
- The platform API (the sync flag proves some sync happened) [f:content-to-platform.api-sync-110].
- Editorial prompt files (journalist-bot, teacher-bot) [f:content-to-platform.editorial-agents-intent].

## Leads to
- (hypothesis) the same editorial agents formatting ASRP.media articles, as the README examples suggest [f:content-to-platform.editorial-agents-intent].
- Course upload from the canonical GitHub repositories [f:arcanum12th-education.n10-github-canon-owner-2026-11-20].

## Honest status
Proven: past sync of 110 articles [f:content-to-platform.api-sync-110]. Open: tooling, live sync, production use of editorial agents.

## How to say it outside
"Articles are prepared in a workspace and published to the platform"; do not describe an automated publishing system
[f:content-to-platform.sync-tooling-absent].
