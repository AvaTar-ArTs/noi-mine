# noi-mine

Local-first continuity, evidence, and capability bridge for fragmented AI workspaces.

## Initial scope

`noi-mine` starts as a small, deterministic Python library and CLI rather than another chat UI. It provides:

- portable conversation packages;
- typed continuity records;
- redaction and provenance gates;
- provider-neutral intent envelopes;
- MCP capability metadata and approval state;
- metadata-only ecosystem atlas records;
- provider-neutral envelope primitives for future Hermes and CreativeOS adapters;
- a planned path for Noi capture, retrieval evidence, budgets, and evaluation.

The current implementation is the foundation only. See `docs/PROJECT-INVENTORY.md` for implemented, planned, and external research material.

## Safety boundary

The first release does not launch Noi, read private browser databases, ingest credentials, publish externally, or call providers. Inputs are explicit files or stdin, and outputs are local artifacts.

## Development

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
pytest
noi-mine --help
```

## Project contract

See `docs/plans/2026-08-18-continuity-bridge.md` and `schemas/`.
