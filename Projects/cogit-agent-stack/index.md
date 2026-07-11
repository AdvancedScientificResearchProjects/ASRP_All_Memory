# Cogit Agent Stack: Spec-First Infrastructure for Resident Business Agents

**Osnova GmbH · Architecture & technical proposals across the SDK, runtime, and CLI; spec-first method and CI guardrails for an agent-assisted build · Product · 2026-07 → ongoing**


---

## 1. Executive summary

The Cogit Agent Stack is the infrastructure layer under Osnova's business-agent platform: the plumbing that lets a "resident" business agent be defined, hosted, and given domain capabilities without every team reinventing the agentic loop, the wire types, or the operational contract. It is three repositories that fit together — a typed **agent-harness SDK** that owns the one LLM→tool→LLM loop in the ecosystem, a **runtime** that boots one agent per process from a `cogit.yaml` manifest and exposes it over HTTP, and a **backend-action template** that domain services copy to publish the actions an agent is allowed to call.

The hard part here is not any single component; it is the *discipline* that keeps three independently-evolving repos coherent. The stack is built spec-first: numbered specifications are the architecture of record, a small binding decision log resolves the load-bearing questions once, each repo carries a local `SPEC.md` that honestly states what works today versus what is still scaffolded, and CI mechanically enforces the two invariants that matter most — exactly one agentic loop, and a typed boundary that makes API drift impossible rather than merely discouraged. The stack is at a v0 vertical-slice maturity: the contracts and gates are real and green; several runtime subsystems (durable store, eval runner, auto-resume) are deliberately scaffolded behind named future PRs.

## 2. Positioning & problem

Osnova's thesis is a platform of *self-managing business agents*: an agent lives in the platform (its instructions, model, policy, triggers, allowed tools, run history), and "serious" agents get a dedicated backend repo exposing the domain actions they may call. That thesis only scales if the boilerplate underneath every agent is shared and trustworthy. The failure mode it is built to prevent is the one every multi-agent codebase hits: three teams each grow their own turn loop, their own request/response types, their own idea of "context," and within a quarter the platform is a pile of subtly-incompatible re-implementations that no one can evaluate uniformly.

The objective was to make the *right* structure the *only* structure: one place that owns the agentic loop and the type vocabulary, a runtime that is purely an adapter around it, a template that domain teams can fill in without touching agent internals — and gates that reject a pull request the moment it tries to grow a second loop or hand-author a wire type the SDK should own.

## 3. What was built

- **A harness SDK (`cogit-agent-sdk`), not a thin wire client.** It owns the shared type vocabulary (context, messages, tool calls/results, model descriptors, runs, records, events), the model abstraction (`ModelClient` + an optional first-party Anthropic adapter), and the single `AgentLoopEngine` — wrapped by a stateful `Agent` facade — that everything else configures rather than re-implements.
- **A runtime (`cogit-runtime`) as a FastAPI app factory.** `CogitRuntimeApp.from_manifest("cogit.yaml", agent_class=…).build()` returns an app with auth, context propagation, run lifecycle (sync + async), sessions, idempotency, and a queue worker already wired around an agent class.
- **A backend-action template (`cogit-agent-backend-template`).** A minimal, deployable FastAPI service that publishes domain actions over `POST /actions/{name}` with a standard `/health`, `/manifest`, `/capabilities`, `/openapi.json` surface and a reference `echo` action proving the contract.
- **A single loop host.** All model turns in the runtime pass through one `loop_host.py`; a CI gate proves there is no second loop anywhere in runtime source.
- **A generated-from-source typed boundary.** The runtime's OpenAPI is diffed against the SDK's schema export in CI, so a request/response shape cannot silently diverge from the SDK model that defines it.
- **A spec-first paper trail.** A numbered planning suite plus a program decision log (D1–D6) and per-repo `SPEC.md` files that carry implementation-status tables, explicit spec deviations, and an acceptance matrix.
- **A uniform static-gate contract.** Each repo runs the same ordered gate — `ruff` lint, `ruff format --check`, `pyright` (strict, zero errors), `pytest`, `deptry` dependency allow-list, and `import-linter` layering contracts — as a single `check.ps1` entry point in CI.

## 4. Architecture

The spine is a strict one-way dependency chain — **template → runtime → agent SDK → wire** — with the SDK at the bottom owning the loop and the types, and each layer above adapting it. Arrows never reverse: the SDK imports nothing from the runtime or any agent repo, which is what makes the loop and type ownership enforceable.

```mermaid
graph TD
    subgraph Platform["Cogit platform (org plane, external)"]
      P["/ai-org/* · /v1/* wire API"]
    end
    subgraph SDK["cogit-agent-sdk — the harness"]
      T["Type vocabulary<br/>(context, messages, records, events)"]
      L["AgentLoopEngine<br/>(the ONE loop) + Agent facade"]
      M["ModelClient abstraction<br/>+ Anthropic adapter"]
      C["Platform client<br/>(records, state)"]
    end
    subgraph RT["cogit-runtime — one agent per process"]
      APP["CogitRuntimeApp.from_manifest().build()"]
      LH["loop_host.py<br/>(single loop mount point)"]
      HTTP["HTTP surface: query · runs · sessions ·<br/>actions · attention · evals · queue worker"]
    end
    subgraph BE["cogit-agent-backend-template — domain actions"]
      A["POST /actions/{name}<br/>+ /manifest /capabilities"]
    end

    A -->|"agent calls domain actions"| HTTP
    APP --> LH
    LH --> L
    HTTP --> C
    L --> M
    C -->|"HTTP, camelCase wire"| P
    APP -.->|"reads cogit.yaml manifest"| APP
```

| Component | Repo | Responsibility |
| --- | --- | --- |
| Harness SDK | `cogit-agent-sdk` | Owns the type vocabulary, the model abstraction, the single agentic loop, and the typed platform client. The layer everything else depends on. |
| Runtime | `cogit-runtime` | App factory + CLI that hosts one resident agent per process from a manifest; wires auth, context, run lifecycle, sessions, and a queue worker around the SDK loop. Adapter only — authors no contracts of its own where the SDK has a type. |
| Loop host | `cogit-runtime/loop_host.py` | The single place a model turn runs in the runtime; the CI one-loop gate whitelists this file and nothing else. |
| Backend-action template | `cogit-agent-backend-template` | Reference deployable service exposing domain actions over HTTP/OpenAPI, declared in `cogit.yaml`. The agent lives in the platform; this is what it is allowed to call. |
| Spec suite + decision log | numbered specs + `decision-log.md` (D1–D6) + per-repo `SPEC.md` | The architecture of record and the honest per-repo status surface. |

## 5. Engineering deep-dives

### 5.1 "One loop" as a mechanical guarantee, not a convention

**Problem.** In an ecosystem where a runtime, a template, an evaluator, and future org-coordination code all need to drive a model, the natural entropy is for each to grow its own `while`-loop of *call model → parse tool calls → run tools → append results → repeat*. Once that happens, budgets, step reporting, hook policy, and eval legibility fork silently, and there is no single place to reason about agent behavior.

**Insight.** The invariant is cheap to *state* ("exactly one loop") and expensive to *maintain by review alone*. So it was made mechanical. The SDK is declared — in a binding decision (D1) — to be the harness that owns the loop, superseding an earlier "thin wire client" reading of the same package. Everything else is an adapter: the runtime adapts HTTP/queue/session state into loop state and consumes loop events; the template adapts domain prompts and actions into loop config; evaluators adapt eval items and terminal-verdict tools.

**Mechanism.** Two enforcement layers. First, `import-linter` contracts pin the dependency direction — the SDK's `types` layer is forbidden from importing the loop, client, or provider layers, so ownership can't invert. Second, a `one_loop_gate.py` CI script greps runtime source for the tell-tale patterns of a hand-rolled loop (`AgentLoopEngine(` construction, a `while True` that touches both "model" and "tool", functions named like `run_agent_loop`/`step_loop`) and fails the build on any hit outside the single whitelisted `loop_host.py`. A companion rule (D4) makes it *normative* that agent handler code may run arbitrary deterministic work but may only reach a model *through* the loop — direct `import anthropic`-style provider calls from a handler are forbidden.

**Why not the obvious alternative — a shared base class or "please use the SDK" convention?** A base class can be subclassed and overridden; a convention degrades the first time someone is in a hurry. Neither is checkable in CI. The grep gate is crude on purpose: it needs no type information, runs in milliseconds, and turns "we agreed to have one loop" into "a second loop cannot merge." The cost — the gate can in principle flag a false positive on unusual code — is accepted because the whitelist is explicit and a reviewer sees exactly why.

### 5.2 A typed boundary that makes API drift structurally impossible

**Problem.** The most common way a multi-repo agent platform rots is wire drift: the runtime's HTTP schema and the shared type definitions slide apart, and clients break in ways no test catches because each side is internally consistent.

**Insight.** Don't *document* that the API matches the types — *generate* the API from the types, then diff the two in CI. If the SDK's model is the single source of truth and the runtime's OpenAPI components are the SDK's schema export, drift stops being a discipline problem and becomes a build failure.

**Mechanism.** The SDK exports its models as schema; the runtime runs `openapi_schema_diff.py` in its gate to assert the two agree, with a small named allow-list for the handful of genuinely runtime-owned envelopes (health, accepted-run/cancel, eval request bodies) that the SDK has no type for. A second gate, `domain_word_gate.py`, forbids domain vocabulary (invoice, order, specific vendor names…) from ever appearing in runtime *source* — the runtime must stay domain-free so it can host any agent. Both are honest about their current limits in the runtime's SPEC: today the schema diff is name-based and a structural diff is a named future PR. That honesty is the point of the next deep-dive.

### 5.3 Spec-first as an operating discipline, not a document dump

**Problem.** "We wrote a spec" usually means a stale aspirational document that lies about what the code does — the worst of both worlds, because readers trust it.

**Insight.** Separate the *target* spec (what we're building toward) from the *repo-local* truth surface (what this repo does today), and make the second one honest to the point of listing its own bugs. Then resolve the recurring architecture arguments *once*, in a numbered decision log, so section text stays stable while decisions stay traceable to their source.

**Mechanism.** Each repo's `SPEC.md` carries a status table with a controlled vocabulary — `implemented` / `partial` / `scaffold` — a list of explicit, deliberate deviations from the target spec, and an acceptance matrix mapping every target acceptance criterion to a status and a *proving test* (or the literal word "none"). The runtime SPEC, for example, states plainly that its store is in-memory and lost on restart, that its outbox can drop entries on a partial-flush failure, and that its eval command is a scaffold that intentionally refuses to look like a real runner — each tied to an owning PR (RT-2…RT-12). The program-level decisions D1–D6 (SDK owns the loop; SDK owns context-envelope encode/decode; runtime hooks *compose with* rather than replace SDK defaults; deterministic-code-free/LLM-only-via-loop; queue is platform-brokered HTTP; approved parked runs auto-resume) are stated once and referenced by number everywhere they bite.

**Why not "just keep the README current"?** A README is marketing-shaped: it wants to describe a finished thing. The `implemented/partial/scaffold` surface is *diff-shaped* — it survives an unfinished v0 because "not done yet, here's the PR" is a first-class, non-embarrassing state. This is what lets the stack ship a genuinely partial runtime without the docs lying.

## 6. Stack

| Layer | Technology |
| --- | --- |
| Language | **Python** (3.11+), `pyright` strict, `ruff` for lint + format |
| SDK core deps | model/validation library (Pydantic-style), an HTTP client, YAML parsing, stdlib — deliberately thin; provider SDKs are optional extras |
| Model adapter | Optional first-party **Anthropic** adapter (`cogit-agent-sdk[anthropic]`); other providers are declared-later, not built |
| Runtime | **FastAPI** app factory + a `cogit-runtime` console CLI (`serve` / `work` / `eval` / `migrate`) |
| Persistence (target) | SQLAlchemy models + Alembic migration for a `cogit_rt_*` schema (present but not yet the live store — in-memory today) |
| Packaging / tooling | `uv` for reproducible installs; `deptry` dependency allow-list; `import-linter` layering contracts |
| Backend template | **FastAPI** service with a **Docker** build; `cogit.yaml` service manifest |
| CI | GitHub Actions running a single `check.ps1` gate per repo (six SDK steps; runtime adds domain-word, one-loop, and OpenAPI-diff gates) |

*Note on stack vocab:* the closed portfolio vocab covers `python`, `fastapi`, and `docker`, which are the load-bearing entries here; supporting tools (pyright, ruff, uv, deptry, import-linter, SQLAlchemy/Alembic) are named in this table but intentionally not added to the frontmatter vocab.

## 7. Data & interfaces

The SDK speaks the platform's existing wire (`compat="ai-org"`) across eight namespaces — `executions`, `cases`, `queue`, `agents`, `knowledge`, `evals`, `learnings`, `experiments` — over the platform's `/ai-org/*` and `/v1/*` routes, using **snake_case in code, camelCase on the wire** to stay byte-compatible with the current SaaS API. Context travels as a **Cogit Context Envelope**: a base64url-encoded compact JSON blob in an `x-cogit-context` header, alongside individual headers (tenant, correlation, organization, agent, execution, session ids) for cheap server-side routing without decoding the envelope. Per decision D2 the SDK is the *single* owner of that encode/decode logic; the runtime is required to go through SDK helpers rather than parsing the header itself.

The backend template's contract is small and strict: every action takes an `{input, context}` envelope where `context` carries required `agent_id` / `tenant_id` / `run_id`, and returns `{status, output, events}` with `status ∈ {completed, accepted, failed}`. Every public action must be declared in `cogit.yaml`, have request/response schemas, and have tests — enforced by the template's own development rules.

## 8. Reliability & operations

- **Fail closed on credentials.** Non-dev boot raises a configuration error if no agent API key is set; a later fix extended the same fail-closed check to the `work` (queue-worker) command so it can't start unauthenticated.
- **Constant-time key comparison + tenant/agent mismatch rejection** on the runtime auth path; unauthenticated requests are rejected on every endpoint except `/health`.
- **Idempotency** on `/runs` via an `Idempotency-Key`, so retried submissions don't double-execute.
- **Cooperative async cancellation** with heartbeats and pollable run events for long-running executions.
- **Telemetry never fatal to business work** — a platform outage degrades health and buffers telemetry rather than failing the run (the buffer's drop-on-partial-failure gap is documented and assigned to a future PR, not hidden).

The operational posture is explicitly v0: state is in-memory and does not survive a restart, the queue worker is sequential, and the eval runner is a scaffold. These are named in each SPEC with owning PRs rather than presented as done.

## 9. Metrics

| Dimension | Value | Kind |
| --- | --- | --- |
| Agentic loops in the ecosystem | exactly 1, proven by a CI grep gate | measured |
| SDK static-gate steps per change | 6 (ruff · ruff format · pyright-strict · pytest · deptry · import-linter) | measured |
| Runtime CI gates | +3 beyond the SDK set (domain-word, one-loop, OpenAPI-schema-diff) | measured |
| Platform wire namespaces covered (v0) | 8 (executions, cases, queue, agents, knowledge, evals, learnings, experiments) | measured |

These are structural facts checkable in the repos, not performance benchmarks; the stack is pre-load-testing at this maturity.

## 10. Status & roadmap

**Now (v0 vertical slice).** SDK harness — types, model abstraction, single loop, hook surface, context envelope encode, `ai-org` client surface — implemented with a green six-step gate and a standalone-runnable `Agent` facade (no runtime required). Runtime — broad HTTP surface, auth, context propagation, sync/async run lifecycle, idempotency, a sequential queue worker, and the single loop host — implemented, with all gates green; store, eval runner, structural OpenAPI diff, outbox durability, and approval auto-resume scaffolded behind named PRs. Backend template — full service contract and reference `echo` action.

**Next.** Symmetric context decode helpers in the SDK (D2); hook composition around SDK defaults (D3); durable SQL-backed runtime store (RT-2/RT-3); execution-step draining; typed `/actions` boundary (RT-7); approval auto-resume (RT-8); real queue transport and dead-letter proof (RT-9); an independent eval runner (RT-10); and credential/boot hardening (RT-12).

**Later (declared, not built).** Optional `cogit` CLI extra; a reserved pure wire-client package; additional model adapters; TypeScript SDK generated from the schema export; SSE run-event streaming.

## 11. What ASRP delivered

ASRP's role here was **architecture and technical proposals**, working across the agent SDK, runtime, and CLI toolchain — with the implementation carried out through an **agent-assisted build** that ASRP designed the guardrails for.

- Shaped the **architecture** and wrote the technical proposals: the spec-first approach, the harness-vs-wire-client decision, and the D1–D6 decision log (loop ownership, context envelope, hook composition, the LLM-only-via-loop rule, queue transport, approval auto-resume).
- Worked across the **SDK, runtime, and CLI**: the harness contract (type vocabulary, model abstraction, the single `AgentLoopEngine`/`Agent` facade), the runtime's app-factory + manifest model (one agent per process), and the backend-action template contract (`{input, context}` → `{status, output, events}`, actions declared in `cogit.yaml`).
- Proposed the **CI enforcement** that turns architecture into build failures — `import-linter` layering, the one-loop gate, the domain-word gate, the OpenAPI↔schema-export diff — plus the honest `implemented/partial/scaffold` SPEC discipline and per-repo acceptance matrices.
- Ran an **agent-assisted build**: much of the implementation was produced by an automated coding agent working against these specs and gates, with ASRP owning the architecture, the proposals, the review, and the guardrails.

## 12. See it / try it

All three repositories are public under `github.com/osnova-gmbh`.

**Run a standalone agent (SDK only, no runtime needed):**

```python
from cogit_agent_sdk import Agent, AnthropicModelClient
from cogit_agent_sdk.types import AgentLoopConfig, Context, ModelDescriptor

model = AnthropicModelClient(api_key="<your-key>", default_model="claude-opus-4-5")
config = AgentLoopConfig(label="quickstart", model_descriptor=ModelDescriptor(provider="anthropic", model="claude-opus-4-5"))
agent = Agent(config=config, model_client=model)

ctx = Context(tenant_id="tenant-1", correlation_id="corr-1")
print(agent.prompt("Summarize the latest execution log.", context=ctx).output)
```

**Host that agent as a service (runtime):**

```python
from cogit_runtime import CogitRuntimeApp
from my_agent.agent import MyAgent

app = CogitRuntimeApp.from_manifest("cogit.yaml", agent_class=MyAgent).build()
# or: cogit-runtime serve --manifest cogit.yaml --agent my_agent:MyAgent
```

**Stand up a domain-action backend (template):**

```bash
uvicorn src.main:app --reload --port 8000
# then GET /docs · /manifest · /capabilities, and POST /actions/echo
```

**Prove the invariants locally** — from any repo root with `uv` installed, `pwsh -File ./check.ps1` runs the full gate; the runtime's `one_loop_gate.py` prints `OK: single loop location (loop_host)` when the "one loop" rule holds.

> No screenshots: this stack is libraries, a service factory, and CI gates — its "UI" is the gate output and the OpenAPI docs page the template serves at `/docs`.

## 13. Sub-components

| Repo | Role | Link |
| --- | --- | --- |
| `cogit-agent-sdk` | The agent-harness SDK: type vocabulary, model abstraction, and the single agentic loop that everything else configures. | github.com/osnova-gmbh/cogit-agent-sdk |
| `cogit-runtime` | FastAPI app factory + CLI hosting one resident agent per process from a `cogit.yaml` manifest, wired around the SDK's single loop host. | github.com/osnova-gmbh/cogit-runtime |
| `cogit-agent-backend-template` | Copy-to-start template for domain backends that publish the HTTP/OpenAPI actions a Cogit agent is allowed to call. | github.com/osnova-gmbh/cogit-agent-backend-template |

---

*Prepared by ASRP for portfolio use. Built for Osnova GmbH (attributed). Facts verified against the delivered source repositories on 2026-07-11; secrets and internal-only operational details are intentionally omitted.*
