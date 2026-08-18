#!/usr/bin/env python3
from __future__ import annotations
import csv, gzip, json, os, re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HOME = Path('/Users/steven').resolve()
OUT = Path('/Users/steven/noi-mine/docs')
OUT.mkdir(parents=True, exist_ok=True)
STAMP = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
MANIFEST = OUT / f'home-recursive-manifest-{STAMP}.tsv.gz'
SUMMARY = OUT / f'home-recursive-manifest-summary-{STAMP}.json'
REPORT = OUT / f'home-recursive-manifest-report-{STAMP}.md'
flag_re = re.compile(r'(credential|secret|token|password|api[-_]?key|oauth|cookie|private|secure|auth|history|session|database|\.env)', re.I)
counts=Counter(); root_counts=Counter(); errors=[]; total=0
with gzip.open(MANIFEST,'wt',newline='',encoding='utf-8') as fh:
    w=csv.writer(fh, delimiter='\t')
    w.writerow(['path','relative_path','kind','hidden_component','sensitive_name_flag','size_bytes','modified','child_count','error'])
    stack=[HOME]
    while stack:
        p=stack.pop()
        try: st=p.lstat()
        except OSError as e: errors.append((str(p),str(e))); continue
        rel=str(p.relative_to(HOME)) if p != HOME else '.'
        hidden=any(part.startswith('.') for part in p.relative_to(HOME).parts)
        sensitive=bool(flag_re.search(p.name))
        if p.is_symlink(): k='symlink'; child=''
        elif p.is_dir():
            k='directory'; child=0
            try:
                entries=list(os.scandir(p)); child=len(entries)
                stack.extend(Path(e.path) for e in entries if not e.is_symlink())
            except OSError as e: errors.append((str(p),str(e)))
        elif p.is_file(): k='file'; child=''
        else: k='other'; child=''
        try: mod=datetime.fromtimestamp(st.st_mtime,timezone.utc).isoformat()
        except Exception: mod=''
        w.writerow([str(p),rel,k,hidden,sensitive,st.st_size if k=='file' else '',mod,child,''])
        total+=1; counts[k]+=1; counts['hidden_components']+=hidden; counts['sensitive_name_flags']+=sensitive
        root=rel.split('/',1)[0] if rel!='.' else '.'; root_counts[root]+=1
        if total%100000==0: print(f'{total} entries indexed', flush=True)
summary={'generated_at':datetime.now(timezone.utc).isoformat(),'home':str(HOME),'scope':'recursive, unlimited depth, metadata-only, symlinks not followed','entries':total,'counts':dict(counts),'top_level_subtree_counts':root_counts.most_common(60),'errors_count':len(errors),'errors_sample':errors[:100],'manifest':str(MANIFEST),'sensitive_flag_regex':flag_re.pattern}
SUMMARY.write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n',encoding='utf-8')
REPORT.write_text('# Complete Recursive Home Metadata Manifest\n\n'+f"Generated: {summary['generated_at']}\n\n"+f"Indexed **{total:,}** entries recursively with no folder-depth limit. Dotfolders and runtime/generated trees were included. This pass read filesystem metadata only, did not follow symlinks, and did not read file contents.\n\n"+f"Files: {counts['file']:,} · directories: {counts['directory']:,} · symlinks: {counts['symlink']:,} · hidden-component entries: {counts['hidden_components']:,} · sensitive-name flags: {counts['sensitive_name_flags']:,} · filesystem errors: {len(errors):,}\n\n"+'## Largest indexed subtrees by entry count\n\n'+''.join(f'- `{k}`: {v:,}\n' for k,v in root_counts.most_common(60))+'\n## Interpretation\n\n- Sensitive-name flags are triage signals; no secret values were inspected.\n- This complete manifest includes caches, generated files, runtime state, dependencies, and archives.\n- The manifest is a path/metadata index, not a code-quality, capability, ownership, or product-readiness score.\n- Use the earlier categorized index for bounded semantic discovery and this manifest for complete path accounting.\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
