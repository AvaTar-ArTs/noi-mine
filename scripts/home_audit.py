#!/usr/bin/env python3
"""Read-only metadata-first home directory audit."""
from __future__ import annotations
import csv, hashlib, json, os, re, stat, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home().resolve()
OUT = Path('/Users/steven/noi-mine/docs')
RUN = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
CSV_PATH = OUT / f'home-audit-index-{RUN}.csv'
JSON_PATH = OUT / f'home-audit-summary-{RUN}.json'
MD_PATH = OUT / f'home-audit-report-{RUN}.md'

# High-volume or runtime trees: path metadata remains represented at the pruned root.
PRUNE_NAMES = {
    '.git', '.hg', '.svn', 'node_modules', 'bower_components', '.venv', 'venv',
    '__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache', '.tox',
    '.cache', 'Caches', 'cache', 'Cache', 'DerivedData', 'build', 'dist',
    'Library',
    'target', '.gradle', '.npm', '.yarn', '.pnpm-store', '.cargo/registry',
}
# Never read these contents. We still record their path-level existence.
SENSITIVE_NAMES = {
    '.env', '.env.local', '.env.production', '.env.development', '.envrc',
    '.ssh', '.gnupg', '.aws', '.azure', '.config/gcloud', '.kube',
    'Cookies', 'Login Data', 'Web Data', 'History', 'Cookies-journal',
}
SENSITIVE_DIRS = {
    '.ssh', '.gnupg', '.aws', '.azure', '.kube', 'Application Support',
    'Mail', 'Messages', 'Safari', 'Google', 'Firefox', 'Chrome',
}
TEXT_EXTS = {'.md','.markdown','.txt','.rst','.json','.jsonl','.yaml','.yml','.toml','.ini','.cfg','.conf','.py','.js','.ts','.tsx','.jsx','.sh','.bash','.zsh','.fish','.css','.html','.htm','.sql','.csv','.xml','.swift','.go','.rs','.java','.kt','.rb','.php','.ipynb'}
TERM_GROUPS = {
    'noi': re.compile(r'noi|continuity|conversation|threadport|chat.?export', re.I),
    'agent': re.compile(r'agent|skill|hermes|codex|claude|cursor|gemini|qwen|opencode', re.I),
    'mcp': re.compile(r'\bmcp\b|model.?context|tool.?server', re.I),
    'memory_rag': re.compile(r'memory|rag|retriev|embedding|knowledge.?base|vector', re.I),
    'creative': re.compile(r'creativeos|ideomine|avatar|art|image|video|music|suno|comfy|prompt', re.I),
    'provenance': re.compile(r'provenance|lineage|evidence|audit|receipt|trace|eval', re.I),
    'automation': re.compile(r'automation|workflow|hook|webhook|cron|schedule|n8n|task', re.I),
    'product': re.compile(r'product|market|fiverr|gumroad|offer|proposal|portfolio|pricing', re.I),
}

def rel(p: Path) -> str:
    try: return str(p.relative_to(HOME)) or '.'
    except ValueError: return str(p)

def classify(path: Path, is_dir=False):
    s = rel(path)
    name = path.name
    role = 'directory' if is_dir else 'file'
    if name.startswith('.'):
        role = 'hidden-' + role
    if any(x in s.lower() for x in ('library/application support/noi', 'browser', 'cookies', 'login data', 'history')):
        role = 'private-runtime-path'
    elif name in SENSITIVE_NAMES or any(part in SENSITIVE_DIRS for part in path.parts):
        role = 'sensitive-path'
    elif name in {'.git','.venv','node_modules','.cache','__pycache__'}:
        role = 'generated-or-runtime'
    elif path.suffix.lower() in TEXT_EXTS:
        role = 'authored-or-text'
    elif path.suffix.lower() in {'.png','.jpg','.jpeg','.gif','.webp','.svg','.mp4','.mov','.mkv','.wav','.mp3','.flac'}:
        role = 'media'
    elif path.suffix.lower() in {'.zip','.tar','.gz','.7z','.rar','.dmg','.iso'}:
        role = 'archive-or-installer'
    return role

def sha_prefix(path: Path, max_bytes=1024*1024):
    # Hash only small/ordinary files; never hash sensitive paths or large files.
    if any(part in SENSITIVE_DIRS for part in path.parts) or path.name in SENSITIVE_NAMES:
        return ''
    try:
        st = path.stat()
        if st.st_size > max_bytes: return ''
        h = hashlib.sha256()
        with path.open('rb') as f: h.update(f.read(max_bytes))
        return h.hexdigest()[:16]
    except Exception: return ''

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows=[]; counts=Counter(); ext=Counter(); term_counts=Counter(); top=Counter(); errors=[]; pruned=[]
    for root, dirs, files in os.walk(HOME, topdown=True, followlinks=False):
        rootp=Path(root)
        # Preserve path-level metadata for pruned directories, then do not recurse.
        kept=[]
        for d in dirs:
            dp=rootp/d
            if d in PRUNE_NAMES or d.startswith('.git'):
                try: st=dp.lstat(); pruned.append({'path':rel(dp),'reason':d})
                except OSError: pass
            else: kept.append(d)
        dirs[:] = sorted(kept)
        try: st=rootp.lstat()
        except OSError as e: errors.append(f'{root}: {e}'); continue
        row={'path':rel(rootp),'kind':'dir','role':classify(rootp,True),'size_bytes':int(st.st_size),'mtime':datetime.fromtimestamp(st.st_mtime,timezone.utc).isoformat(),'mode':stat.filemode(st.st_mode),'sha256_prefix':'','extension':'','term_groups':''}
        rows.append(row); counts[row['role']]+=1; top[rootp.parts[1] if len(rootp.parts)>1 else '.']+=1
        for fn in sorted(files):
            p=rootp/fn
            try: st=p.lstat()
            except OSError as e: errors.append(f'{p}: {e}'); continue
            role=classify(p)
            suffix=p.suffix.lower() if p.is_file() else ''
            groups=[k for k,v in TERM_GROUPS.items() if v.search(str(p))]
            # Broad scan is metadata-only: hashing is deferred to selected artifacts.
            r={'path':rel(p),'kind':'symlink' if p.is_symlink() else 'file','role':role,'size_bytes':int(st.st_size),'mtime':datetime.fromtimestamp(st.st_mtime,timezone.utc).isoformat(),'mode':stat.filemode(st.st_mode),'sha256_prefix':'','extension':suffix,'term_groups':';'.join(groups)}
            rows.append(r); counts[role]+=1; ext[suffix or '[none]']+=1
            for g in groups: term_counts[g]+=1
            top[rootp.parts[1] if len(rootp.parts)>1 else '.']+=1
    with CSV_PATH.open('w',newline='',encoding='utf-8') as f:
        fields=['path','kind','role','size_bytes','mtime','mode','sha256_prefix','extension','term_groups']
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    summary={'generated_utc':RUN,'home':str(HOME),'rows':len(rows),'files':sum(r['kind'] in ('file','symlink') for r in rows),'directories':sum(r['kind']=='dir' for r in rows),'pruned_roots':len(pruned),'errors':len(errors),'role_counts':dict(counts),'term_group_counts':dict(term_counts),'top_level_counts':dict(top),'extensions':dict(ext),'pruned_sample':pruned[:500],'error_sample':errors[:100],'scope':{'read_content':False,'read_sensitive_content':False,'follow_symlinks':False,'recursive_prunes':sorted(PRUNE_NAMES),'path_only_sensitive_names':sorted(SENSITIVE_NAMES)}}
    JSON_PATH.write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    with MD_PATH.open('w',encoding='utf-8') as f:
        f.write(f'# Home Audit and Index ({RUN})\n\n')
        f.write('## Scope\n\nRead-only metadata inventory of `~/`, including hidden files and folders. File contents were not read by the broad scan. Sensitive/runtime paths were represented at path level only. Symlinks were not followed.\n\n')
        f.write('## Coverage\n\n')
        f.write(f'- Inventory rows: {len(rows):,}\n- Files/symlinks: {summary["files"]:,}\n- Directories: {summary["directories"]:,}\n- Pruned recursive roots: {len(pruned):,}\n- Scan errors: {len(errors):,}\n\n')
        f.write('## Provisional role counts\n\n```text\n')
        for k,v in sorted(counts.items(),key=lambda x:(-x[1],x[0])): f.write(f'{k}: {v:,}\n')
        f.write('```\n\n## Term-group path counts\n\n```text\n')
        for k,v in sorted(term_counts.items(),key=lambda x:(-x[1],x[0])): f.write(f'{k}: {v:,}\n')
        f.write('```\n\n## Top-level path counts\n\n```text\n')
        for k,v in sorted(top.items(),key=lambda x:(-x[1],x[0])): f.write(f'{k}: {v:,}\n')
        f.write('```\n\n## Limitations\n\nThis is an inventory, not a semantic audit of every file. Path names, timestamps, sizes, and hashes do not prove ownership, purpose, currentness, activation, duplication, or runtime capability. Generated trees and caches were pruned recursively to keep the index useful; their prune roots are listed in the JSON summary. Sensitive/runtime contents were not inspected.\n')
    print(json.dumps({'csv':str(CSV_PATH),'summary':str(JSON_PATH),'report':str(MD_PATH),'rows':len(rows),'files':summary['files'],'directories':summary['directories'],'pruned_roots':len(pruned),'errors':len(errors)},indent=2))
if __name__=='__main__': main()
