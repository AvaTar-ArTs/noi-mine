# Beyond the Current Noi-Mine Creations: Research Brief

Date: 2026-08-18

## Question

What else could `noi-mine` create beyond the current conversation package, redaction gate, intent envelope, capability metadata, and ecosystem atlas?

## Evidence boundary

Local evidence was reviewed from:

- `/Users/steven/noi-mine/docs/PROJECT-INVENTORY.md`
- `/Users/steven/noi-mine/docs/ATLAS.md`
- `/Users/steven/noi-mine/docs/home-topic-search-2026-08-18.md`
- `/Users/steven/ideo-mcp/iDeoMine-Handoff.md`
- `/Users/steven/ideo-mcp/CreativeOS-MCP/HANDOFF.md`
- `/Users/steven/.agent-skills/ECOSYSTEM.md`
- `/Users/steven/diGiTaLdiVe/my-supremepowers/docs/CAPABILITY_REGISTRY.md`
- `/Users/steven/iterm2/content-universe-audit/docs/CONVERSATION_SAVEPOINT_AUDIT.md`

Public evidence was taken from first-party documentation for Langfuse, LiteLLM, MLflow, n8n, and Open WebUI. The configured page extractor was unavailable, so direct first-party HTTP retrieval was used as a documented fallback. Search snippets were treated only as discovery leads, not as proof.

## What already exists locally

`noi-mine` already has a small contract layer for packages, metadata-only intent, redaction, capability approval, and atlas records. The surrounding ecosystem already contains partial versions of memory, SQLite provenance, CreativeOS workflows, capability registries, hooks, skill/agent projections, savepoint audits, and evaluation/evolution plans.

Therefore, the next useful creations should not simply duplicate “memory,” “MCP,” “CreativeOS,” or “agent registry” as isolated features. They should connect their evidence, lifecycle, and approval boundaries.

## Research findings from adjacent systems

1. Langfuse documents an evaluation loop that scores live traces, turns examples into datasets, runs experiments across prompts/models/code variants, and uses manual or automated evaluators.[1] Its prompt-management documentation makes prompts operational assets rather than unversioned text.[2]

2. LiteLLM documents provider/model/tag budgets and routing decisions that skip providers exceeding configured limits.[3] Its spend-tracking documentation covers attribution for keys, users, teams, and request tags.[4]

3. MLflow documents traces as a way to inspect agent behavior, collect human feedback attached to traces, build evaluation datasets, and reuse traces for evaluation to reduce repeated computation and cost.[5]

4. n8n documents tool-level human approval: a workflow pauses, shows the requested tool and parameters, and allows approve or deny before execution.[6]

5. Open WebUI documents model-dependent memory quality and an extensibility surface involving Python tools, pipelines, MCP, and OpenAPI servers.[7][8]

These systems prove that the individual categories are real, supported engineering concerns. They do not prove that `noi-mine` should clone any one product.

## Additional creations worth considering

### 1. Run ledger and replay engine — highest-value gap

**Create:** `run-ledger`

A durable record of every meaningful bridge run:

- requested intent;
- selected capability;
- input record IDs;
- policy/approval decisions;
- tool and model calls;
- outputs and artifact IDs;
- predicted versus actual cost;
- evidence and confidence;
- failure/retry state;
- human intervention;
- continuation checkpoint.

**Why research supports it:** Langfuse and MLflow both treat traces as the substrate for evaluation, debugging, feedback, and dataset creation.[1][5]

**Why it fits your system:** it connects Noi encounters, Hermes delegations, CreativeOS jobs, MCP actions, and self-evolution without making any one UI canonical.

**Proof gate:** provider-free JSONL ledger plus deterministic replay of a fixture. No live provider call.

### 2. Evidence-backed replay and incident debugger

**Create:** `run-replay`

A tool that replays a past run in dry-run mode and shows where behavior diverged:

- changed prompt/skill version;
- changed capability resolution;
- changed provider/model;
- changed retrieved evidence;
- changed approval state;
- changed output hash.

**Why research supports it:** MLflow explicitly positions traces as a way to debug agent behavior and reuse collected traces for evaluation.[5]

**Why it is different from ordinary logs:** it compares intent, evidence, policy, and outputs—not just timestamps and stack traces.

**Proof gate:** replay one local fixture across two synthetic versions.

### 3. Evaluation laboratory for skills, prompts, and routing

**Create:** `eval-lab`

A local evaluation harness for:

- skill selection;
- prompt revisions;
- capability routing;
- redaction behavior;
- evidence citation quality;
- CreativeOS semantic invariants;
- human approval decisions.

**Why research supports it:** Langfuse documents online/offline evaluation, datasets, experiments, and evaluators.[1] MLflow documents evaluation of traces and human feedback.[5]

**Why it fits your ecosystem:** your self-evolution plans already describe measured, reversible evolution; this would turn those declarations into a shared fixture format.

**Proof gate:** three fixed fixtures, one score schema, one before/after comparison, no model call required initially.

### 4. Preflight budget and route policy engine

**Create:** `policy-engine`

Before any expensive action, calculate:

- estimated provider/model cost;
- current project/session budget;
- risk class;
- retry allowance;
- fallback routes;
- approval requirement;
- deny/allow/escalate result.

**Why research supports it:** LiteLLM documents provider, model, and tag budgets plus routing away from over-budget providers.[3] It also documents spend attribution across keys, users, teams, and tags.[4]

**Why it fits your ecosystem:** it adds missing control before Hermes, MCP, CreativeOS, or a future Noi adapter invokes anything.

**Proof gate:** deterministic policy evaluation against synthetic usage records.

### 5. Approval inbox and decision receipts

**Create:** `approval-inbox`

A local queue for actions requiring human review:

- action summary;
- tool/capability identity;
- parameters, redacted where needed;
- source evidence;
- risk explanation;
- approve/deny/edit;
- signer and timestamp;
- resulting execution receipt.

**Why research supports it:** n8n documents pausing workflows for tool-specific human approval and showing the proposed parameters before execution.[6]

**Why it fits your ecosystem:** your local documents repeatedly emphasize approval gates, human review, and no-auto-import/no-auto-execution boundaries.

**Proof gate:** local JSON queue with approve/deny transitions and no execution backend.

### 6. Capability resolver and activation-drift auditor

**Create:** `resolver-audit`

Compare capability states across:

- canonical source;
- Hermes loadability;
- `.agent-skills` path resolution;
- Claude/Codex/Cursor/Gemini/Qwen projections;
- declared versus invoked versus runtime-proven status;
- version and contract parity.

**Why local research supports it:** `.agent-skills` declares a canonical shared ecosystem with multiple host projections, while the capability registry explicitly warns against automatic imports and hook activation.

**Why it is distinct from the current atlas:** the atlas records source relationships; this would test resolver behavior and activation state.

**Proof gate:** read-only comparison of five named capabilities across two host paths.

### 7. Creative provenance and rights manifest

**Create:** `asset-trust`

A provider-neutral manifest for creative assets:

- source asset and parent IDs;
- prompt manifest reference;
- provider/model/backend;
- operation semantic type;
- input references;
- dataset/style/model references;
- rights/licensing status;
- human approvals;
- evaluation results;
- export/disclosure status.

**Why local research supports it:** iDeoMine explicitly defines parent-child lineage, collections, datasets, models, prompts, approvals, and semantic operation boundaries. CreativeOS describes SQLite provenance and project state.

**Why it is distinct from ordinary asset storage:** it preserves why an asset exists and what transformations are permitted.

**Proof gate:** one metadata-only asset family with generate → edit → derivative relations and no media ingestion.

### 8. Context compaction and continuation compiler

**Create:** `continuation-compiler`

Turn a long or fragmented encounter into a reviewable continuation packet:

- decisions;
- current project state;
- unresolved questions;
- source references;
- active constraints;
- rejected alternatives;
- next approved action;
- redaction and omission report.

**Why local research supports it:** the Content Universe savepoint audit explicitly distinguishes what was said, discovered, built, lost, partially represented, and must not be forgotten.

**Why it differs from memory:** it is a checkpoint artifact with provenance and uncertainty, not a silent permanent memory injection.

**Proof gate:** compile one existing audit document into metadata-only continuation output.

### 9. Provider and host migration kit

**Create:** `migration-kit`

Convert approved records between:

- Noi;
- Hermes;
- CreativeOS;
- Chatbox/Cherry-style packages;
- local Markdown/JSON;
- future MCP clients.

The key feature is not format conversion alone. It should produce a migration report:

- preserved fields;
- dropped fields;
- semantic mismatches;
- redactions;
- unresolved provider-specific behavior;
- post-import verification requirements.

**Why research supports it:** the adjacent ecosystem shows multiple provider/workspace surfaces, while Open WebUI documents its own memory and extensibility model.[7][8]

**Proof gate:** round-trip the current safe conversation fixture through two internal representations.

### 10. Local system health and provenance dashboard

**Create:** `system-atlas-ui`

Not a generic chat UI. A read-only dashboard showing:

- source roots;
- capability resolution;
- atlas records;
- active/dormant/declared/runtime-proven states;
- pending approvals;
- failed runs;
- lineage gaps;
- evidence quality;
- budget status;
- next gates.

**Why it fits local research:** the search found large overlapping ecosystems and many staging/reference/generated surfaces. The problem is orientation and lifecycle truth, not lack of more agents.

**Proof gate:** static HTML or local CLI report rendered from the atlas and run ledger fixtures.

## Recommended ranking after research

These are recommendations, not current capabilities:

1. `run-ledger` — connects every other subsystem.
2. `resolver-audit` — addresses the biggest local ecosystem truth problem.
3. `eval-lab` — makes self-evolution measurable.
4. `continuation-compiler` — turns history into controlled handoffs.
5. `approval-inbox` — makes governance executable.
6. `policy-engine` — controls cost and risk before execution.
7. `asset-trust` — joins CreativeOS lineage with cross-system evidence.
8. `run-replay` — enables debugging and regression analysis.
9. `migration-kit` — makes provider/workspace portability verifiable.
10. `system-atlas-ui` — presents the system after its underlying records exist.

## What I would not suggest yet

- Another generic chat interface.
- Wholesale import of Noi databases or conversation histories.
- Automatic activation of all discovered skills or hooks.
- A broad vector/RAG ingestion pass over `~/*`.
- A provider-specific creative wrapper duplicating iDeoMine.
- A dashboard before run, capability, approval, and provenance records exist.
- Claims of market demand based only on search-result snippets.

## Conclusion

The most valuable “beyond” creations are not more frontends or more agents. They are missing connective tissues:

```text
run ledger
  → replay and evaluation
  → resolver and activation truth
  → approval and policy enforcement
  → continuation and migration
  → creative asset trust
  → system-level observability
```

These candidates are grounded in the local system’s documented gaps and in first-party documentation showing that tracing, evaluation, cost controls, human approval, extensibility, and memory quality are real operational concerns.[1][3][5][6][7][8]

## Sources

[1] https://langfuse.com/docs/evaluation/overview
[2] https://langfuse.com/docs/prompt-management/get-started
[3] https://docs.litellm.ai/docs/proxy/provider_budget_routing
[4] https://docs.litellm.ai/docs/proxy/cost_tracking
[5] https://mlflow.org/docs/latest/genai/tracing
[6] https://docs.n8n.io/build/integrate-ai/ai-examples/human-in-the-loop-for-tools
[7] https://docs.openwebui.com/features/chat-conversations/memory
[8] https://docs.openwebui.com/features
