# Home Audit and Index — Synthesis

Generated: 2026-08-18

## Scope

A complete recursive metadata-only traversal of `/Users/steven` was completed, including dotfolders, runtime trees, caches, dependencies, archives, and user folders. Symlinks were not followed. No file contents were read by the complete traversal. The audit created a second, categorized metadata index with high-volume generated/runtime trees pruned for semantic discovery.

## Complete recursive coverage

- Entries: 2,448,167
- Files: 2,097,365
- Directories: 350,739
- Other filesystem entries: 63
- Entries containing hidden path components: 1,044,387
- Sensitive-name flags: 23,666
- Filesystem errors: 0

Sensitive-name flags are only triage signals. No secrets, credentials, cookies, private databases, browser histories, or conversation bodies were opened.

Complete compressed manifest:

`/Users/steven/noi-mine/docs/home-recursive-manifest-20260818T075859Z.tsv.gz`

Summary:

`/Users/steven/noi-mine/docs/home-recursive-manifest-summary-20260818T075859Z.json`

## Largest top-level subtrees

The largest areas by entry count are:

- `Library`: 445,220 — macOS application/runtime data; not semantically inspected.
- `CoX-mod-Adventure`: 377,506 — large authored/project tree; requires separate bounded review.
- `.npm`: 123,625 — package/runtime content.
- `github`: 107,339 — repositories and related material.
- `.cache`: 99,523 — generated/cache content.
- `.local`: 98,216 — mixed tool/runtime/user content.
- `.npm-global`: 97,195 — installed tooling.
- `skills.sh`: 82,361 — skill ecosystem content.
- `iterm2`: 69,459 — authored ecosystem and tooling content.
- `.rustup`: 67,280 — toolchain content.
- `Pictures`: 66,789 — media/content area.
- `.hermes`: 56,576 — Hermes runtime/configuration/skill-related content.
- `.vscode`: 39,558 — editor/runtime content.
- `.cursor`: 33,051 — editor/runtime/content and possible private history.
- `AVATARARTS`: 25,762 — creative/project content.
- `.specstory`: 24,737 — session/history-shaped content; not opened.
- `.claude`: 22,798 — agent runtime/content; not semantically audited.
- `diGiTaLdiVe`: 18,682 — ecosystem/project content.
- `.codex`: 18,253 — canonical Codex runtime and project context.
- `.gemini`: 17,577 — agent runtime/content.
- `ESO`: 17,116 — creative/game/avatar content.
- `ideo-mcp`: 13,982 — CreativeOS/iDeoMine content.
- `.agent-skills`: 10,540 — canonical shared skills source.
- `.agent-skills-backup-2026-08-18`: 10,503 — backup/lineage-sensitive skills tree.
- `fiverr`: 5,610 — product/service material.
- `NotebookLM`: 5,343 — knowledge/research material.
- `create-mcp-to-sell`: 4,068 — MCP/product material.

These counts establish volume only. They do not establish canonicality, duplication, activity, ownership, or product readiness.

## Categorized semantic-discovery index

The bounded categorized index contains 1,208,850 metadata rows after pruning high-volume recursive trees such as `Library`, caches, dependency trees, VCS internals, and virtual environments.

Provisional roles:

- authored/text-like: 722,794
- directories: 189,459
- ordinary files: 153,761
- media: 118,776
- private/runtime paths: 15,105
- hidden files: 5,514
- hidden directories: 1,937
- archives/installers: 1,418
- sensitive paths: 75

Term-group path signals:

- agent/host ecosystem: 164,962
- creative/media/prompt: 154,311
- product/market/offer: 44,160
- automation/workflow: 19,371
- memory/RAG/embedding: 11,901
- MCP/tool server: 9,934
- provenance/evidence/audit/evaluation: 5,204
- Noi/continuity/export: 3,017

Categorized index:

`/Users/steven/noi-mine/docs/home-audit-index-20260818T074409Z.csv`

## High-signal ecosystem currents found by path metadata

These are discovery currents, not validated capabilities:

1. Cross-host agent and skill ecosystem
   - `.agent-skills`
   - `.agent-skills-backup-2026-08-18`
   - `.hermes`
   - `.codex`
   - `.claude`
   - `.gemini`
   - `.cursor`
   - `skills.sh`
   - `.qwen`

2. Creative and asset ecosystem
   - `AVATARARTS`
   - `avatararts.org`
   - `avatararts-story-smith`
   - `ideo-mcp`
   - `diGiTaLdiVe`
   - `ESO`
   - `Pictures`
   - `Music`
   - `Movies`

3. Product and service material
   - `fiverr`
   - `ai-for-market`
   - `PYTHON_MARKETPLACE_MASTER`
   - `toolnavs.com`
   - `vibehackers.io`
   - `create-mcp-to-sell`
   - `portfolio-intell`
   - `make-monies`

4. Research, continuity, and session evidence
   - `.specstory`
   - `NotebookLM`
   - `Documents`
   - `tmp`
   - `.hermes`
   - `.cursor`
   - `.claude`
   - `.qwen_conversations_index.json`

5. Large project currents requiring independent bounded inquiries
   - `CoX-mod-Adventure`
   - `github`
   - `iterm2`
   - `pythons`
   - `Development`
   - `Steven-Chaplinski-Pro`

## Lineage and safety findings

- The home tree contains both canonical-looking roots and explicit backups, including `.agent-skills` and `.agent-skills-backup-2026-08-18`. These must not be called duplicates from path metadata alone.
- The tree contains a large amount of generated/toolchain/runtime content. Volume is not evidence of authored capability.
- Session/history-shaped locations are present, especially `.specstory`, `.cursor`, `.claude`, `.hermes`, `.gemini`, and `.qwen`; their existence does not authorize reading private conversation or runtime content.
- `Library` is the largest subtree and was included in the complete metadata manifest but not content-inspected.
- `CoX-mod-Adventure` is the largest clearly named project-like subtree outside macOS/runtime/toolchain areas and deserves a separate bounded inquiry rather than an immediate classification.
- The complete scan found no filesystem errors, but no claim is made about content integrity, executable safety, licenses, or current runtime behavior.

## Audit status by evidence level

### Observed

- Paths, file/directory kinds, hidden components, sizes, modification timestamps, child counts, and symlink status were observed.
- Complete recursive traversal finished with zero filesystem errors.
- Metadata indexes and summaries were written under `noi-mine/docs`.

### Declared or inherited

- Any purpose inferred from names such as `fiverr`, `avatararts`, `agent`, `mcp`, `product`, or `archive` remains declared/inherited until the primary source is read.
- Historical reports, backups, exports, and generated indexes remain lineage evidence, not current runtime proof.

### Unknown

- Which projects are canonical versus mirrored.
- Which capabilities are currently loadable or invoked.
- Which files are exact or semantic duplicates.
- Which product/service assets are current, licensable, or reproducible.
- Which runtime stores contain private histories or credentials.
- Which unfinished projects contain the strongest reusable implementation.

## Audit artifacts

The first full-manifest attempt timed out and left an incomplete checkpoint at `/Users/steven/noi-mine/docs/home-recursive-manifest-20260818T075027Z.tsv.gz`; it is retained as lineage evidence but is not a valid complete manifest. The later manifest below completed and passed record-count validation.

- `/Users/steven/noi-mine/docs/home-recursive-manifest-20260818T075859Z.tsv.gz`
- `/Users/steven/noi-mine/docs/home-recursive-manifest-summary-20260818T075859Z.json`
- `/Users/steven/noi-mine/docs/home-recursive-manifest-report-20260818T075859Z.md`
- `/Users/steven/noi-mine/docs/home-audit-index-20260818T074409Z.csv`
- `/Users/steven/noi-mine/docs/home-audit-summary-20260818T074409Z.json`
- `/Users/steven/noi-mine/docs/home-audit-report-20260818T074409Z.md`
- `/Users/steven/noi-mine/scripts/home_recursive_manifest.py`
- `/Users/steven/noi-mine/scripts/home_audit.py`

## Boundary

This is a complete metadata index plus a bounded semantic-discovery index. It is not a content audit, deduplication report, security scan, code-quality review, capability activation audit, or cleanup authorization. No files outside the newly created audit artifacts were modified.
