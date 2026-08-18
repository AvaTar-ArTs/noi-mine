# Ecosystem Atlas

`ecosystem-atlas.json` is a metadata-only bridge between the home-system research and future `noi-mine` adapters.

Each record preserves:

- exact source path;
- provisional role;
- evidence state;
- concept current;
- relationship to the bridge;
- smallest next verification gate.

It deliberately excludes transcripts, raw message bodies, embedded images, credentials, private database contents, and full source copies.

## Current concept currents

- `encounter-adapter`: Noi as a browser/session/interaction surface.
- `stateful-creative-os`: iDeoMine/CreativeOS as semantic creative workflow and project state.
- `creative-lineage-runtime`: provider-neutral creative adapters, workflows, and provenance.
- `cross-host-capability-control-plane`: `.agent-skills` as a multi-host capability and projection ecosystem.
- `functional-capability-identity`: registries and contracts that distinguish canonical, staged, mirrored, and reference material.
- `conversation-continuity-and-savepoints`: preserving handoffs, checkpoints, and historical intent without importing private conversations.
- `ecosystem-discovery`: bounded search as evidence, not canonical truth.

## CLI

```bash
noi-mine atlas fixtures/ecosystem-atlas.json
```

The command validates the metadata contract and prints deterministic JSON.
