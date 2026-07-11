# Osnova Attractor — an autonomous software factory

**Osnova GmbH · Lead engineer and architect · product · 2026-03 → ongoing**


---

## 1. Executive summary

Osnova Attractor is a **software factory**: you hand it a product spec and it returns a working, evaluated, merged product with a pull request opened against your repository. Under the hood it plans the work, opens issues, dispatches isolated coding agents each in its own git worktree, validates their output through a layered evaluation pipeline, retries failures with structured feedback, merges what passes group by group, and reports what it did. The headline is not "an LLM that writes code" — it is the *machinery around* the LLM that turns unreliable single-shot generation into a repeatable, auditable production line. The unit of output is a **product**, not a code suggestion.

The system is structured as three nested control loops running at three timescales, and the actual code-writing step (L0) is a **pluggable runner** — Claude Agent SDK, Claude Code CLI, or the Zeroshot planner/validator agent — so the factory never depends on which coding engine is behind the wheel. It is in active development, ships as a self-contained installable CLI, and has already been used to build a downstream product end-to-end (see §12).

## 2. Positioning & problem

Coding agents are individually capable and collectively unreliable: a single agent can implement one task well, but stringing many tasks into a coherent product exposes the hard parts — dependency ordering, cross-task integration, merge conflicts, silent regressions, and the fact that "the tests passed in my sandbox" says nothing about whether the *merged* result works. The industry's answer is usually a better prompt or a bigger model. Attractor's thesis is different: treat software delivery as a **manufacturing process** with explicit planning, isolation, inspection gates, rework loops, and a merge queue — and make the coding agent an interchangeable part on that line.

Before: a human copies a command into an IDE agent, reviews the diff, fixes what broke, repeats. The objective was to **automate that entire loop** — planning through merge — while keeping every decision inspectable (persisted events, replayable sprints, a computational trace) and keeping the coding engine swappable so the factory outlives any one vendor's agent.

## 3. What was built

- A **factory agent (L2)** — an LLM loop with orchestration tools (not code-editing tools) that reads a spec, plans strategically then tactically, opens GitHub issues, groups them by dependency, and drives sprints to completion across multiple cycles.
- An **orchestrator (L1)** — a deterministic batch executor that creates worktrees, dispatches L0 agents in a bounded parallel pool, merges each group to a dev branch, runs integration checks, and retries failures with backoff.
- A **pluggable L0 runner interface** with three implementations (Agent SDK, Claude Code CLI, Zeroshot) plus a generic subprocess wrapper for any CLI agent — selected by an `auto | sdk | claude | zeroshot` flag.
- A **git-worktree isolation layer** giving each task its own filesystem and branch (`factory/<sprint>/<task>`) with near-instant creation via shared git objects, and a branch-per-task path straight to PR.
- A **multi-layer evaluation pipeline**: L0 self-tests, L1 per-task LLM judge + DB validator, per-group build/integration/runtime verification, and L2 cross-sprint / introspection / solution evaluators — every applicable gate must pass before a merge to `main`.
- A **mutation and retry engine**: on failure the factory reasons (retry / repair / split / skip) and re-dispatches with structured failure evidence injected into the next attempt.
- **Full persistence and observability**: SQLite-backed sprints/tasks/results/events with sprint replay, a computational trace (DB + git cross-check), OpenTelemetry tracing hooks, and a cross-project global DB for run comparison and process-mining export.
- A **self-contained distribution**: a bundled CLI installer (Windows / macOS / Linux) that needs no monorepo checkout, plus a supervising **foundation daemon** that manages factories across multiple registered project bases.

## 4. Architecture

Spine sentence: **an LLM factory agent (L2) plans and reasons; a deterministic orchestrator (L1) executes sprints by dispatching isolated coding agents (L0) into git worktrees and merging what clears the evaluation gates.** Each loop runs at its own timescale and provides feedback the others cannot.

```mermaid
graph TD
    User([You: spec.md]) --> L2
    subgraph L2["L2 · Factory Agent — LLM loop, hours→weeks"]
      PLAN[Plan · open issues · group by dependency]
      MUTATE[Evaluate results · mutate graph · decide next]
    end
    L2 -->|start_sprint groups + config| L1
    subgraph L1["L1 · Orchestrator — batch executor, minutes→hours"]
      WT[Create worktrees per task]
      POOL[Bounded parallel pool]
      MERGE[Merge group → dev · integration + runtime checks]
    end
    L1 -->|runner.run task, worktree| L0
    subgraph L0["L0 · Coding Agent — one task, minutes"]
      R{Pluggable runner}
      R --- SDK[Claude Agent SDK]
      R --- CLI[Claude Code CLI]
      R --- ZS[Zeroshot]
    end
    L0 -->|TaskResult| L1
    L1 -->|SprintReport| MUTATE
    MERGE --> REPO[(Target repo: task branch → factory-dev → main → PR)]
```

| Component | Layer | Responsibility |
| --- | --- | --- |
| **Factory agent** | L2 | The only intelligent layer. Reads the spec, plans, opens issues, groups tasks, dispatches sprints, evaluates results, mutates the plan, decides when to stop. Uses orchestration tools + GitHub MCP — never edits code directly. |
| **Playbook** | L2 | Structured command/agent prompt files loaded at runtime (assess, plan-general, plan-details, prompter, graph-mutator). Planning logic lives in editable prompts, not hardcoded control flow. |
| **Orchestrator** | L1 | Deterministic. Creates worktrees, runs a bounded worker pool, merges each group to the dev branch in order, runs integration/runtime checks, retries with backoff, reports. Makes no strategic decisions. |
| **Space manager** | L1 | Git-worktree isolation: one worktree + branch per task, shared `.git` objects, `.worktreeinclude` for config that must be copied in. |
| **Agent runner (L0)** | L0 | The `AgentRunner` interface (`run` / `cancel` / `onEvent`). Three implementations + a subprocess wrapper. The orchestrator does not know which engine ran. |
| **Evaluation pipeline** | L0–L2 | Task tests, per-task LLM judge + DB validator, per-group build/integration/runtime verification, cross-sprint + introspection + solution evaluators. Gates a merge to `main`. |
| **Store** | all | SQLite-backed sprints/tasks/results/events behind a `Store` interface; conversation history persisted as events for crash recovery and replay. |
| **Foundation daemon** | above L2 | Supervises factories across multiple registered project bases (Postgres-backed); the cross-project layer above a single repo. |

## 5. Engineering deep-dives

### 5.1 Isolation by git worktree, not by container

**Problem.** Running N coding agents in parallel against one repository is a recipe for corruption — two agents editing the same working tree stomp each other, and a failed task can leave the tree dirty.

**Insight.** You do not need a container per agent to get filesystem isolation; git already has the primitive. A **worktree** gives each task its own working directory and its own branch while sharing the underlying object store.

**Mechanism.** Each task gets `git worktree add -b factory/<sprint>/<task>` under `.factory-spaces/<sprint>/<task>/`. Creation is near-instant (no file copying), isolation is complete, and each task ends on its own branch — already the right shape for a PR. Groups merge to a dev branch sequentially so group *k+1* builds on group *k*'s merged, integration-tested output.

**Why not the obvious alternative?** Docker-per-agent buys the same isolation at far higher cost: image builds, volume mounts, cold-start latency, and a heavier operational surface. Worktrees are seconds-to-create, need no daemon, and keep the branch-per-task property that makes the eventual PR trivial. Containerization is reserved for where it actually pays off (the foundation daemon's Postgres/Phoenix stack), not for per-task isolation.

### 5.2 Cross-task validation is the real problem

**Problem.** A coding agent's own tests (or a validator agent's checks) prove a task works *in isolation*. They say nothing about whether merging ten tasks yields a coherent product — the interesting failures are integration failures and merge conflicts.

**Insight.** Validation has to happen at every scope, and each scope catches a class of failure the others structurally cannot. So the gate is layered, not singular.

**Mechanism.** L0 runs per-task tests with structured retry feedback. L1 runs a repo-aware LLM judge plus a DB validator per task, then a per-group build + integration run + a mandatory **runtime verifier** that actually executes the built software. L2 runs cross-sprint build/test, introspection over the DB, and README-driven solution scenarios. A merge to `main` requires **every applicable gate to pass**; a failed group blocks subsequent groups. Retry feedback is bounded and injected as evidence into the next attempt rather than discarded.

**Why not just trust per-task tests?** Because "all tasks green, product broken" is the default failure mode of naive multi-agent codegen. The per-group merge-then-verify step is what converts a pile of individually-passing diffs into something known to build and run together.

### 5.3 The coding engine is a replaceable part

**Problem.** Betting the whole factory on one vendor's coding agent makes the factory only as durable as that agent's API.

**Insight.** The factory's value is the *line* — planning, isolation, evaluation, merge — not the drill bit. So the L0 step is defined by a narrow interface and everything above it is engine-agnostic.

**Mechanism.** `AgentRunner` is a three-method contract (`run`, `cancel`, `onEvent`). Claude Agent SDK, Claude Code CLI, and Zeroshot each implement it; a generic subprocess runner wraps any other CLI agent. Selection is a single flag (`--agent sdk|claude|zeroshot|auto`), and `auto` probes for the first available. The orchestrator collects a `TaskResult` without knowing which engine produced it.

**Why not hardcode the best available agent?** Because "best" is a moving target and availability varies by environment. A stable interface lets the factory adopt a new coding engine by adding one adapter — and lets Zeroshot's rigorous planner/validator flow be used for high-stakes tasks while a faster runner handles trivial ones.

## 6. Stack

| Layer | Technology |
| --- | --- |
| Language / runtime | **TypeScript** (5.8+, ESM, strict) on **Node.js** 22.x |
| Factory brain (L2) | **Anthropic Claude** API; optional **Azure AI Foundry** fallback (`azure-openai`-style endpoint) |
| Persistence | **SQLite** via `better-sqlite3` (no ORM) for per-project state; **PostgreSQL** for the foundation supervisor daemon |
| Isolation | **git worktrees** (one branch per task) |
| Issue / PR tracker | GitHub via the official `github-mcp-server` (MCP subprocess) |
| Observability | OpenTelemetry → **Phoenix** collector (optional), run via **Docker** Compose |
| CLI | `commander`; distributed as a self-contained installable bundle |
| Testing | **Vitest** (unit / integration / e2e / git), Stryker mutation testing |

> Stack-vocab note: `sqlite` is added here as a new value — it is the factory's primary datastore (`better-sqlite3`) and is not otherwise expressible from the existing vocabulary.

## 7. Data & interfaces

State persists to SQLite behind a `Store` interface, with four central concerns: **sprints** (metadata, status, config), **tasks** (status, group assignment), **results** (exit code, output, duration, files changed), and **events** (every factory action, for replay and crash recovery). The factory's own LLM conversation is persisted as events, so a crashed run reloads its context and continues rather than restarting.

The primary interface is a CLI: `factory build <spec.md>` runs multi-cycle builds; `factory status` / `report` / `trace` / `replay` inspect runs; `factory eval` runs the evaluation harness against scenarios; `factory issues …` manage GitHub issues; and a cross-project **global DB** (`factory bases` / `runs` / `events`) tracks every run across every project the factory has touched, exportable to process-mining tools. Configuration is four Zod-validated YAML files (`factory`, `orchestrator`, `agent`, `eval`) with a clear precedence chain (CLI/env → project YAML → learned config → package defaults).

## 8. Reliability & operations

- **Crash recovery** — stale-orchestrator detection via heartbeat, run-level resume of interrupted factory runs, and merge reconciliation that re-merges successful-but-unmerged tasks at dispatch time.
- **Bounded, backing-off retries** — per-task retry with exponential backoff and a capped feedback budget so a flailing task cannot burn the run.
- **Timeout profiles** — per-task timeout and stall detection scaled by task complexity (trivial → large), so a hung agent is reaped rather than blocking the pool.
- **Deterministic merge queue** — sequential merge strategy with rebase-based conflict handling and a bounded queue.
- **Environment probe** — pre-flight check (with optional auto-remediation) so a broken toolchain fails fast instead of mid-sprint.
- **Deliberate releases** — distribution artifacts are rebuilt and re-uploaded by hand; merging to `main` does not silently change what a user downloads.

## 9. Metrics

The factory's own quality bar is itself a signal of maturity: a **3,750+ test** regression suite (unit / integration / e2e / git-level), Stryker mutation testing, and a scenario-regression harness. Structural facts: **3** interchangeable L0 runners, **4** evaluation scopes a merge must clear, and a bounded parallel worker pool (default small, configurable up to ~10). Outcome metrics (build success rate, cost per product) are tracked per-run in the global DB rather than asserted here — see `factory runs --compare` for live comparison.

## 10. Status & roadmap

**Status: active development, used in anger.** The factory ships as a versioned, self-contained CLI (a `factory-v0.1.0` release exists), has a supervising foundation daemon, and has been used to build at least one downstream product end-to-end (§12). Development is heavy and ongoing — a four-month, high-commit-volume effort with a live operational context and a running proposals backlog.

**Direction:** a long-running daemon mode for L1 (Phase 0 is a run-to-completion batch executor by design); a richer mutation taxonomy beyond retry (repair / split / regroup); deeper cross-sprint self-improvement (the factory extracting learnings from its own run history); and expanded multi-judge evaluation consensus.

## 11. What ASRP delivered

ASRP designed and built Osnova Attractor for Osnova GmbH as lead engineer and architect: the three-layer loop architecture; the deterministic orchestrator and its bounded, retrying worker pool; the git-worktree isolation layer; the pluggable L0 runner interface and its adapters; the multi-layer evaluation pipeline and runtime verifier; the SQLite `Store` with event-sourced crash recovery and the cross-project global DB; the four-file YAML configuration system; and the self-contained CLI distribution and foundation supervisor daemon.

## 12. See it / try it

The repository is at **github.com/osnova-gmbh/osnova-attractor**. From a monorepo checkout, a first product build is five commands:

```bash
pnpm install && pnpm -r build           # build the factory
cp factory/.env.example factory/.env     # add your ANTHROPIC_API_KEY
echo "# A Python CLI to-do app with add, list, done" > spec.md
factory build spec.md                    # plan → dispatch → evaluate → merge → PR
factory status                           # inspect what happened
```

**Worked example — a product built *by* the factory.** `agent-landing-builder` ("Landing Architect") is a headless landing-page-planning agent that the factory built end-to-end from a single `SPEC.md`. It is a real, non-trivial Python product on a different stack from the factory itself: a two-stage LLM pipeline (positioning memo → section planner → composer) with a fully deterministic validator and a repair loop, a data-driven block catalog, and an agent surface (`build_page` / `refine_page` / `validate_page`) served over HTTP by a runtime host. Every LLM step has a deterministic no-credentials fallback, and the delivered repo ships a full pytest suite (models, validator rules, catalog loading, action handlers, sanitization, integration) that passes on a clean checkout.

That is the whole thesis in one artifact: the factory was handed a spec for a product it had never seen, in a language and framework different from its own, and produced an evaluated, tested, runnable codebase — the unit of output is a product, not a code suggestion.

## 13. Sub-components

| Component | Role | Link |
| --- | --- | --- |
| `factory` | The factory CLI — L2 agent, L1 orchestrator, L0 runners, evaluators | github.com/osnova-gmbh/osnova-attractor |
| `foundation` | Supervisor daemon managing factories across registered project bases (Postgres-backed) | same repo, `foundation/` |
| `@osnova/libex` | Curated, searchable library of high-quality code exemplars (flat files → generated SQLite read model) | same repo, `packages/libex/` |
| `agent-landing-builder` | A product built *by* the factory — headless landing-page architect agent (Python) | github.com/osnova-gmbh/agent-landing-builder |

---

*Prepared by ASRP for portfolio use, attributed with Osnova GmbH's consent. Written fresh from the delivered source; internal identifiers, credentials, and operational security detail are intentionally omitted.*
