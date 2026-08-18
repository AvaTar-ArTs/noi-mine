# Home Audit and Index (20260818T074409Z)

## Scope

Read-only metadata inventory of `~/`, including hidden files and folders. File contents were not read by the broad scan. Sensitive/runtime paths were represented at path level only. Symlinks were not followed.

## Coverage

- Inventory rows: 1,208,850
- Files/symlinks: 1,015,223
- Directories: 193,627
- Pruned recursive roots: 4,418
- Scan errors: 0

## Provisional role counts

```text
authored-or-text: 722,794
directory: 189,459
file: 153,761
media: 118,776
private-runtime-path: 15,105
hidden-file: 5,514
hidden-directory: 1,937
archive-or-installer: 1,418
sensitive-path: 75
generated-or-runtime: 11
```

## Term-group path counts

```text
agent: 164,962
creative: 154,311
product: 44,160
automation: 19,371
memory_rag: 11,901
mcp: 9,934
provenance: 5,204
noi: 3,017
```

## Top-level path counts

```text
Users: 1,208,850
```

## Limitations

This is an inventory, not a semantic audit of every file. Path names, timestamps, sizes, and hashes do not prove ownership, purpose, currentness, activation, duplication, or runtime capability. Generated trees and caches were pruned recursively to keep the index useful; their prune roots are listed in the JSON summary. Sensitive/runtime contents were not inspected.
