"""Triangulate a supplied simple planar polygon and deliver a source-index mesh with area consistency evidence."""
import csv
import json
from pathlib import Path

def _polygon_mesh_triangulation_handover_primitive(data):
    points = data['polygon']

    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    signed = sum((points[i][0] * points[(i + 1) % len(points)][1] - points[(i + 1) % len(points)][0] * points[i][1] for i in range(len(points))))
    remaining = list(range(len(points))) if signed > 0 else list(reversed(range(len(points))))
    triangles = []
    while len(remaining) > 3:
        for pos, index in enumerate(remaining):
            previous, next_index = (remaining[pos - 1], remaining[(pos + 1) % len(remaining)])
            a, b, c = (points[previous], points[index], points[next_index])
            if cross(a, b, c) <= 0:
                continue
            if any((all((value >= -1e-12 for value in (cross(a, b, points[k]), cross(b, c, points[k]), cross(c, a, points[k])))) for k in remaining if k not in {previous, index, next_index})):
                continue
            triangles.append([previous, index, next_index])
            remaining.pop(pos)
            break
        else:
            raise ValueError('Non-simple or degenerate polygon')
    triangles.append(remaining)
    return {'triangles': triangles, 'total_area': abs(signed) / 2}

import math
with Path('staging/inputs/polygon-vertices.csv').open(newline='',encoding='utf-8') as stream:
    points=[[float(r['x']),float(r['y'])] for r in csv.DictReader(stream)]
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
if not 3<=len(points)<=1000 or not all(math.isfinite(v) for p in points for v in p):raise ValueError('Bounded finite polygon required')
for i,a in enumerate(points):
    b=points[(i+1)%len(points)]
    for j in range(i+1,len(points)):
        if j in {i,(i+1)%len(points)} or (j+1)%len(points)==i:continue
        c,d=points[j],points[(j+1)%len(points)]
        if cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0:raise ValueError('Self-crossing boundary; mesh withheld')
core=_polygon_mesh_triangulation_handover_primitive({'polygon':points})
if core['total_area']==0:raise ValueError('Degenerate zero-area polygon')
out=Path('out');out.mkdir(exist_ok=True);features=[];total=0
with (out/'triangle-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['triangle','source_vertex_indices','area'])
    for index,triangle in enumerate(core['triangles']):
        ring=[points[k] for k in triangle];area=abs(cross(*ring))/2;total+=area;w.writerow([index,json.dumps(triangle),area]);features.append({'type':'Feature','geometry':{'type':'Polygon','coordinates':[ring+ring[:1]]},'properties':{'triangle':index,'source_vertices':triangle,'coordinate_space':'local-planar'}})
if not math.isclose(total,core['total_area'],rel_tol=1e-12,abs_tol=1e-12):raise ValueError('Triangle area mismatch')
(out/'triangle-mesh.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},indent=2),encoding='utf-8')
(out/'mesh-review.md').write_text(f"# Polygon mesh handover\n\nTriangles: {len(core['triangles'])}; polygon area: {core['total_area']}; summed mesh area: {total}\n\nArea consistency checked. Source vertex indices remain in the triangle ledger. No holes or geographic projection were processed.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
