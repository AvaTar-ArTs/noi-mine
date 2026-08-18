# AI Continuity and Evidence Bridge Implementation Plan

> **For Hermes:** Execute this plan task-by-task with strict TDD and verification.

**Goal:** Build a local-first bridge that packages AI conversations, typed continuity, provenance, redaction, capability metadata, and provider-neutral handoffs without becoming another chat UI.

**Architecture:** A pure domain core produces deterministic JSON records. File/CLI adapters handle explicit local input and output. Future Noi, MCP, retrieval, budget, Hermes, and CreativeOS adapters must consume the same contracts rather than importing private runtime state.

**Tech Stack:** Python 3.11+, standard library, SQLite only when persistence is explicitly added, pytest for tests.

---

## Vertical slices

1. Conversation package normalization and validation.
2. Secret-like redaction and provenance gate.
3. Typed continuity records and deterministic context selection.
4. Hermes/CreativeOS intent-envelope adapters.
5. MCP capability registry and approval state.
6. Local CLI import/export and package inspection.
7. SQLite persistence with migrations.
8. Noi CLI/source audit adapter, read-only first.
9. Retrieval evidence manifests and answer traces.
10. Preflight budget policy and evaluation records.

## Non-goals for v0.1

- launching or controlling Noi;
- reading private browser/IndexedDB/database contents;
- provider authentication or publishing;
- automatic ingestion of all home-directory material;
- hidden global memory injection;
- destructive cleanup or synchronization.

## Acceptance gates

- strict tests cover normalization, redaction, provenance, and deterministic serialization;
- no raw secret-like values appear in derived output;
- original input is never overwritten;
- schemas parse as JSON and fixtures round-trip;
- CLI is exercised against temporary files;
- every adapter reports declared/observed/runtime-proven status separately.
