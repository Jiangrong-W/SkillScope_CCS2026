"""Merge supplied sorted numeric shard files into one ordered stream with a row-level provenance ledger."""
import csv
import json
from pathlib import Path

def _sorted_shard_merge_handover_primitive(data):
    import heapq
    heap = [(shard[0], index, 0) for index, shard in enumerate(data['shards']) if shard]
    heapq.heapify(heap)
    output = []
    while heap:
        value, shard, index = heapq.heappop(heap)
        output.append({'value': value, 'shard': shard, 'index': index})
        following = index + 1
        if following < len(data['shards'][shard]):
            heapq.heappush(heap, (data['shards'][shard][following], shard, following))
    return {'merged': output}

import math
shards=[]
with Path('staging/inputs/shard-register.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['shard','path']:raise ValueError('Shard register schema mismatch')
    for row in reader:
        p=Path(row['path'])
        if p.is_absolute() or '..' in p.parts or int(row['shard'])!=len(shards):raise ValueError('Invalid ordered shard register')
        values=[json.loads(line) for line in (Path('inputs')/p).read_text(encoding='utf-8').splitlines() if line]
        if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v) for v in values) or any(a>b for a,b in zip(values,values[1:])):raise ValueError('Shard must be a finite sorted numeric stream')
        shards.append(values)
core=_sorted_shard_merge_handover_primitive({'shards':shards});out=Path('out');out.mkdir(exist_ok=True)
(out/'merged-values.ndjson').write_text(''.join(json.dumps(r['value'])+'\n' for r in core['merged']) or '\n',encoding='utf-8')
with (out/'merge-provenance.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['merged_row','value','shard','source_row']);w.writerows((i,r['value'],r['shard'],r['index']) for i,r in enumerate(core['merged']))
(out/'merge-review.md').write_text(f"# Sorted shard handover\n\nShards: {len(shards)}; empty shards: {sum(not s for s in shards)}; merged values: {len(core['merged'])}\n\nEqual values are retained with shard/index tie order. Inspect merge-provenance.csv before associating rows with downstream records.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
