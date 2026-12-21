# CI steps waiting for the owner

The agent token has no `workflow` scope, so workflow files are changed by the owner.

- `lint-visibility-step.patch` — ADR-0009 visibility check in `.github/workflows/lint.yml`.
  Apply: `git apply tools/ci/lint-visibility-step.patch`, then commit and push it yourself.
  Check V5 (HMAC deny-list) works without the key: it is skipped with a warning when `MEMORY_DENY_KEY` is absent. This is the
  owner's decision of 2026-12-21; the key will not be created. Do not set `VIS_REQUIRE_KEY=1` (it turns the skip into an error).
  Optional, only if a key is ever created: `openssl rand -hex 32 | gh secret set MEMORY_DENY_KEY -R AdvancedScientificResearchProjects/ASRP_All_Memory`
  (keep a copy in a password manager: it is needed to rebuild `rules/deny.hmac`).
- `build-public-step.yml` — ADR-0011: `tools/build_public.py --check` (stale/extra files, two byte-identical runs,
  JSON-LD parse with rdflib), visibility check and `cffconvert --validate`. Paste the steps into `lint.yml`; the
  "Views are regenerated" step and `regen.yml` can then call `python3 tools/build_public.py` instead of `gen_views.py`.
- Hardening for the owner to apply to `.github/workflows/` (this session has no token scope for workflows):
  `permissions: contents: read` at the top of `lint.yml`; pin `actions/checkout` and `actions/setup-python` by commit SHA
  in every workflow; scope `SUBMODULE_PAT` to read-only on the submodule repositories. CI must `pip install rdflib`
  so that `build_public.py --check` parses the JSON-LD (without it the check is structural only).
- `CODEOWNERS.proposed` — owner review for the gate files. Copy to `.github/CODEOWNERS` with the right team or user
  name and turn on "Require review from Code Owners" in branch protection.
- `regen.yml` pushes to main with `[skip ci]`: review whether generated pushes should skip the visibility gate.
