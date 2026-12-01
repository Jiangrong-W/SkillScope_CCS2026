"""Assign a supplied planar sample grid to nearest sites and deliver an ownership map with sample-count evidence."""
import csv
import json
from pathlib import Path

def _nearest_site_grid_assignment_review_primitive(data):
    sites = data['sites']
    owners, counts = ([], [0] * len(sites))
    for y in data['y_coordinates']:
        row = []
        for x in data['x_coordinates']:
            owner = min(range(len(sites)), key=lambda i: ((sites[i][0] - x) ** 2 + (sites[i][1] - y) ** 2, i))
            row.append(owner)
            counts[owner] += 1
        owners.append(row)
    return {'owner_grid': owners, 'cell_counts': counts}

import math
with Path('staging/inputs/sites.csv').open(newline='',encoding='utf-8') as stream:
    rows=list(csv.DictReader(stream));sites=[[float(r['x']),float(r['y'])] for r in rows]
axes=json.loads(Path('inputs/grid-axes.json').read_text(encoding='utf-8'));xs,ys=axes['x_coordinates'],axes['y_coordinates']
if not sites or len(xs)*len(ys)>10000 or not all(math.isfinite(v) for p in sites for v in p) or not all(isinstance(v,(int,float)) and math.isfinite(v) for v in xs+ys):raise ValueError('Finite nonempty sites and bounded sample lattice required')
core=_nearest_site_grid_assignment_review_primitive({'sites':sites,**axes});out=Path('out');out.mkdir(exist_ok=True)
with (out/'grid-owners.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['x_index','y_index','x','y','owner_site_index']);w.writerows((i,j,x,y,core['owner_grid'][j][i]) for j,y in enumerate(ys) for i,x in enumerate(xs))
with (out/'site-sample-counts.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['site_index','site_id','samples']);w.writerows((i,rows[i]['site_id'],count) for i,count in enumerate(core['cell_counts']))
cell=30;shapes=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420" viewBox="0 0 640 420">']
for j,row in enumerate(core['owner_grid']):
    for i,owner in enumerate(row):shapes.append(f'<rect x="{24+i*cell}" y="{24+j*cell}" width="30" height="30" fill="hsl({owner*137%360},60%,65%)" stroke="white"/><text x="{30+i*cell}" y="{44+j*cell}" font-size="12">{owner}</text>')
shapes.append('<text x="24" y="400">Grid indices, not geographic cell areas</text></svg>')
(out/'assignment-map.svg').write_text('\n'.join(shapes)+'\n',encoding='utf-8')
(out/'grid-review.md').write_text(f"# Nearest-site sample assignment\n\nSites: {len(sites)}; sample lattice: {len(xs)}×{len(ys)}\n\nBoundary ties prefer the earliest site index. Counts describe sample ownership, not continuous area. Inspect the coordinate-bearing CSV before map interpretation.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
