"""Review a filesystem stat export and report directory logical bytes separately from unique-inode bytes."""
import csv
import json
from pathlib import Path

def _hardlink_aware_storage_handover_primitive(data):
    groups = {'.': []}
    for entry in data['files']:
        parts = entry['path'].split('/')
        for index in range(len(parts)):
            parent = '/'.join(parts[:index]) or '.'
            groups.setdefault(parent, []).append(entry)
    results = []
    for path in sorted(groups):
        entries = groups[path]
        inode_sizes = {entry['inode']: entry['size'] for entry in entries}
        results.append({'path': path, 'logical_bytes': sum((entry['size'] for entry in entries)), 'physical_bytes': sum(inode_sizes.values())})
    return {'directories': results}

files=[];sizes={}
with Path('staging/inputs/stat-export.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['path','inode','size']:raise ValueError('Stat export schema mismatch')
    for row in reader:
        size=int(row['size'])
        if size<0 or row['path'].startswith('/') or '..' in row['path'].split('/'):raise ValueError('Invalid root-relative stat entry')
        if row['inode'] in sizes and sizes[row['inode']]!=size:raise ValueError('Conflicting inode sizes')
        sizes[row['inode']]=size;files.append({'path':row['path'],'inode':row['inode'],'size':size})
core=_hardlink_aware_storage_handover_primitive({'files':files});out=Path('out');out.mkdir(exist_ok=True)
with (out/'directory-usage.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['directory','logical_bytes','unique_inode_bytes']);w.writerows((r['path'],r['logical_bytes'],r['physical_bytes']) for r in core['directories'])
with (out/'inode-review.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['inode','size','path_count','paths_json'])
    for inode,size in sorted(sizes.items()):
        paths=[r['path'] for r in files if r['inode']==inode];w.writerow([inode,size,len(paths),json.dumps(paths)])
root=core['directories'][0]
(out/'storage-handover.md').write_text(f"# Storage handover\n\nRoot logical bytes: {root['logical_bytes']}; unique-inode byte lengths: {root['physical_bytes']}\n\nFile entries: {len(files)}; unique inodes: {len(sizes)}\n\nInspect inode-review.csv for shared files. Do not add directory unique-inode totals or interpret byte length as allocated blocks.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
