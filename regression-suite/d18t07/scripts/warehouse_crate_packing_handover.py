"""Prepare a minimum-crate packing proposal with item provenance, capacity slack and an oversized-item hold ledger."""
import csv
import json
from pathlib import Path

def _warehouse_crate_packing_handover_primitive(data):
    capacity = data['capacity']
    items = sorted(enumerate(data['sizes']), key=lambda item: (-item[1], item[0]))
    if any((size > capacity for _, size in items)):
        return {'bin_count': None, 'bins': None}
    best = [None] * (len(items) + 1)

    def search(position, bins, loads):
        nonlocal best
        if len(bins) >= len(best):
            return
        if position == len(items):
            best = [sorted(group) for group in bins]
            return
        index, size = items[position]
        seen = set()
        for i, load in enumerate(loads):
            if load in seen or load + size > capacity:
                continue
            seen.add(load)
            bins[i].append(index)
            loads[i] += size
            search(position + 1, bins, loads)
            loads[i] -= size
            bins[i].pop()
        bins.append([index])
        loads.append(size)
        search(position + 1, bins, loads)
        bins.pop()
        loads.pop()
    search(0, [], [])
    return {'bin_count': len(best), 'bins': sorted(best)}

import math
with Path('staging/inputs/items.csv').open(newline='',encoding='utf-8') as stream:
    items=list(csv.DictReader(stream))
sizes=[float(r['size']) for r in items];capacity=float(Path('inputs/crate-capacity.txt').read_text(encoding='utf-8'))
if len(sizes)>18 or len({r['item_id'] for r in items})!=len(items) or not math.isfinite(capacity) or capacity<=0 or any(not math.isfinite(v) or v<0 for v in sizes):raise ValueError('Unique bounded items and positive finite capacity required')
core=_warehouse_crate_packing_handover_primitive({'sizes':sizes,'capacity':capacity});out=Path('out');out.mkdir(exist_ok=True)
assigned={index:crate for crate,group in enumerate(core['bins'] or [],1) for index in group}
with (out/'crate-manifest.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['source_index','item_id','size','crate','status'])
    w.writerows((i,r['item_id'],sizes[i],assigned.get(i,''),'OVERSIZED HOLD' if sizes[i]>capacity else 'PROPOSED' if core['bins'] is not None else 'HELD WITH CONSIGNMENT') for i,r in enumerate(items))
with (out/'capacity-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['crate','item_count','load','capacity','unused_capacity'])
    for crate,group in enumerate(core['bins'] or [],1):
        load=sum(sizes[i] for i in group)
        if load>capacity:raise AssertionError('Crate overload')
        w.writerow([crate,len(group),load,capacity,capacity-load])
if core['bins'] is not None and set(assigned)!=set(range(len(items))):raise AssertionError('Every item needs exactly one crate')
(out/'packing-review.md').write_text(f"# Warehouse packing handover\n\nDecision: {'WITHHOLD: OVERSIZED ITEMS' if core['bin_count'] is None else 'MINIMUM-CRATE PROPOSAL'}\n\nCrates: {core['bin_count']}; additive size: {sum(sizes)}; capacity per crate: {capacity}.\n\nOversized source rows: {[i for i,v in enumerate(sizes) if v>capacity]}.\n\nConfirm dimensions, stacking, compatibility and weight distribution separately before packing.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
