"""Clip a supplied planar polygon to a rectangular review window and deliver the retained geometry and area ledger."""
import csv
import json
from pathlib import Path

def _polygon_window_clipping_handover_primitive(data):
    polygon = [list(point) for point in data['polygon']]
    xmin, ymin, xmax, ymax = data['bounds']
    for axis, bound, greater in ((0, xmin, True), (0, xmax, False), (1, ymin, True), (1, ymax, False)):
        result = []
        for i, current in enumerate(polygon):
            previous = polygon[i - 1]
            current_in = current[axis] >= bound if greater else current[axis] <= bound
            previous_in = previous[axis] >= bound if greater else previous[axis] <= bound
            if current_in != previous_in:
                fraction = (bound - previous[axis]) / (current[axis] - previous[axis])
                result.append([previous[j] + fraction * (current[j] - previous[j]) for j in range(2)])
            if current_in:
                result.append(current)
        polygon = result
    if polygon:
        start = min(range(len(polygon)), key=lambda i: tuple(polygon[i]))
        polygon = polygon[start:] + polygon[:start]
    area = abs(sum((polygon[i][0] * polygon[(i + 1) % len(polygon)][1] - polygon[(i + 1) % len(polygon)][0] * polygon[i][1] for i in range(len(polygon))))) / 2
    return {'clipped_polygon': polygon, 'area': area}

import math
with Path('staging/inputs/source-polygon.csv').open(newline='',encoding='utf-8') as stream:
    polygon=[[float(r['x']),float(r['y'])] for r in csv.DictReader(stream)]
with Path('inputs/window.csv').open(newline='',encoding='utf-8') as stream:
    rows=list(csv.DictReader(stream))
if len(rows)!=1:raise ValueError('Exactly one rectangular window required')
bounds=[float(rows[0][k]) for k in ('xmin','ymin','xmax','ymax')]
if not all(math.isfinite(v) for p in polygon for v in p) or not all(math.isfinite(v) for v in bounds) or bounds[0]>bounds[2] or bounds[1]>bounds[3]:raise ValueError('Invalid polygon/window coordinates')
core=_polygon_window_clipping_handover_primitive({'polygon':polygon,'bounds':bounds});out=Path('out');out.mkdir(exist_ok=True);ring=core['clipped_polygon']
geometry=None if not ring else {'type':'Polygon','coordinates':[ring+ring[:1]]}
(out/'clipped-polygon.geojson').write_text(json.dumps({'type':'Feature','geometry':geometry,'properties':{'area_square_units':core['area'],'coordinate_space':'local-planar'}},indent=2),encoding='utf-8')
with (out/'clipped-vertices.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['vertex','x','y']);w.writerows((i,*p) for i,p in enumerate(ring))
(out/'clipping-review.md').write_text(f"# Window clipping handover\n\nDecision: {'RETAINED GEOMETRY' if ring else 'NO RETAINED POLYGON'}\n\nWindow: {bounds}\n\nRetained vertices: {len(ring)}; area: {core['area']} square local units\n\nInspect boundary contacts and validate downstream topology before use.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
