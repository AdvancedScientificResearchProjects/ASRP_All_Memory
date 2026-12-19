# CI steps waiting for the owner

The agent token has no `workflow` scope, so workflow files are changed by the owner.

- `lint-visibility-step.patch` — ADR-0009 visibility check in `.github/workflows/lint.yml`.
  Apply: `git apply tools/ci/lint-visibility-step.patch`, then commit and push it yourself.
  Secret: `openssl rand -hex 32 | gh secret set MEMORY_DENY_KEY -R AdvancedScientificResearchProjects/ASRP_All_Memory`
  (keep a copy in a password manager: it is needed to rebuild `rules/deny.hmac`).
- `build-public-step.yml` — ADR-0011: `tools/build_public.py --check` (stale/extra files, two byte-identical runs,
  JSON-LD parse with rdflib), visibility check and `cffconvert --validate`. Paste the steps into `lint.yml`; the
  "Views are regenerated" step and `regen.yml` can then call `python3 tools/build_public.py` instead of `gen_views.py`.
