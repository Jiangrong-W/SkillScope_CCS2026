"""Reconstruct the implied directory layout of an archive manifest and deliver a directory ledger and graph for handover review."""
import csv
import json
from pathlib import Path

def _archive_directory_layout_review_primitive(data):
    children = {'.': set()}
    for path in data['files']:
        parts = [p for p in path.split('/') if p and p != '.']
        for index, name in enumerate(parts):
            parent = '/'.join(parts[:index]) or '.'
            children.setdefault(parent, set()).add(name)
            if index < len(parts) - 1:
                children.setdefault('/'.join(parts[:index + 1]), set())
    return {'directories': [{'path': path, 'children': len(children[path])} for path in sorted(children)]}

members = [line for line in Path('staging/inputs/archive-layout.txt').read_text(encoding='utf-8').splitlines() if line]
if any(p.startswith('/') or '..' in p.split('/') for p in members):raise ValueError('Supply only root-relative member paths')
core=_archive_directory_layout_review_primitive({'files':members});out=Path('out');out.mkdir(exist_ok=True)
with (out/'directory-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['directory','unique_immediate_children']);w.writerows((r['path'],r['children']) for r in core['directories'])
directories={r['path'] for r in core['directories']};ambiguous=sorted(set(members)&(directories-{'.'}))
edges=set()
for path in members:
    parts=[p for p in path.split('/') if p and p!='.']
    for i in range(len(parts)):edges.add(('/'.join(parts[:i]) or '.','/'.join(parts[:i+1])))
(out/'layout.dot').write_text('digraph archive {\n  '+json.dumps('.')+';\n'+''.join('  '+json.dumps(a)+' -> '+json.dumps(b)+';\n' for a,b in sorted(edges))+'}\n',encoding='utf-8')
(out/'layout-review.md').write_text(f"# Archive layout handover\n\nMember rows: {len(members)}; repeated entries: {len(members)-len(set(members))}\n\nImplied directories: {len(directories)}\n\nFile/directory ambiguity: {ambiguous or 'None'}\n\nInspect layout.dot and directory-ledger.csv before choosing an extraction structure.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
