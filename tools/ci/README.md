# CI steps waiting for the owner

The agent token has no `workflow` scope, so workflow files are changed by the owner.

- `lint-visibility-step.patch` — ADR-0009 visibility check in `.github/workflows/lint.yml`.
  Apply: `git apply tools/ci/lint-visibility-step.patch`, then commit and push it yourself.
  Secret: `openssl rand -hex 32 | gh secret set MEMORY_DENY_KEY -R AdvancedScientificResearchProjects/ASRP_All_Memory`
  (keep a copy in a password manager: it is needed to rebuild `rules/deny.hmac`).
