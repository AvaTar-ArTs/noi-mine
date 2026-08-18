# Project Inventory and Coverage

Updated: 2026-08-18

This file distinguishes what is implemented in `noi-mine` from research and source material that remains outside the project.

## Implemented inside this repository

- Conversation package normalization and deterministic JSON serialization.
- Provider/session source metadata.
- `user`, `assistant`, and `tool` message roles.
- Secret-like redaction.
- Derived-record redaction/provenance gate.
- Provider-neutral intent envelope.
- Capability registry with basic approval decisions.
- `inspect`, `redact`, and `intent` CLI commands.
- JSON schemas and a safe fixture.
- Tests for the above.

## Planned but not implemented yet

- SQLite persistence and migrations.
- Typed continuity-memory records and context selection.
- Actual Hermes adapter.
- Actual CreativeOS/iDeoMine adapter.
- Actual MCP server/client gateway.
- Noi CLI/source audit or capture adapter.
- Retrieval evidence manifests and answer traces.
- Preflight budget policy.
- Evaluation/evolution records.
- Desktop/control dashboard.
- Provider integrations or automatic synchronization.

## Research and audit artifacts outside this repository

These remain at `/Users/steven` and are source/research evidence, not implementation files:

- `/Users/steven/noi-ecosystem-analysis-2026-08-18.md`
- `/Users/steven/noi-ecosystem-analysis-2026-08-18.csv`
- `/Users/steven/noi-deepdive-comparison-evolution-2026-08-18.md`
- `/Users/steven/noi-deepdive-comparison-evolution-2026-08-18.csv`
- `/Users/steven/noi-complaints-demand-gap-bridge-2026-08-18.md`
- `/Users/steven/noi-complaints-demand-gap-bridge-2026-08-18.csv`

The original ecosystem sources also remain in their canonical locations, including:

- `/Applications/Noi.app`
- `/Users/steven/ideo-mcp`
- `/Users/steven/.agent-skills`
- `/Users/steven/iterm2`
- `/Users/steven/hermes-agent-self-evolution`
- `/Users/steven/superpowers-evolved`
- `/Users/steven/diGiTaLdiVe`
- `/Users/steven/AVATARARTS`

They are intentionally not copied wholesale into this project. `noi-mine` should reference them through explicit, redacted evidence records and adapters rather than duplicate private or evolving source trees.

## Verification snapshot

- Test suite: 18 passed.
- Schemas: parsed successfully as JSON.
- CLI: help, inspect, redact, and intent commands exercised.
- Python compilation: passed.
- No private Noi databases or conversation histories inspected.
- No credentials or external provider calls used.
