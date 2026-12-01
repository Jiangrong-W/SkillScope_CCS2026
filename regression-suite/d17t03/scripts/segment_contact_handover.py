"""Review two planar segments and deliver point-contact, overlap or no-contact geometry with an interpretation handover."""
import csv
import json
from pathlib import Path

def _segment_contact_handover_primitive(data):
    a, b = data['segment_a']
    c, d = data['segment_b']

    def cross(x, y):
        return x[0] * y[1] - x[1] * y[0]
    r, s = ([b[i] - a[i] for i in range(2)], [d[i] - c[i] for i in range(2)])
    q = [c[i] - a[i] for i in range(2)]
    denominator = cross(r, s)
    if denominator:
        t, u = (cross(q, s) / denominator, cross(q, r) / denominator)
        if 0 <= t <= 1 and 0 <= u <= 1:
            return {'kind': 'point', 'point': [a[i] + t * r[i] for i in range(2)]}
        return {'kind': 'none'}
    if cross(q, r):
        return {'kind': 'none'}
    if r == [0, 0]:
        if cross([a[i] - c[i] for i in range(2)], s) == 0 and min(c[0], d[0]) <= a[0] <= max(c[0], d[0]) and (min(c[1], d[1]) <= a[1] <= max(c[1], d[1])):
            return {'kind': 'point', 'point': a}
        return {'kind': 'none'}
    axis = 0 if abs(r[0]) >= abs(r[1]) else 1
    ts = [(c[axis] - a[axis]) / r[axis], (d[axis] - a[axis]) / r[axis]]
    lower, upper = (max(0, min(ts)), min(1, max(ts)))
    if lower > upper:
        return {'kind': 'none'}
    points = [[a[i] + t * r[i] for i in range(2)] for t in (lower, upper)]
    return {'kind': 'point', 'point': points[0]} if lower == upper else {'kind': 'overlap', 'segment': points}

import math
delivery = json.loads(Path('staging/inputs/segment-pair.geojson').read_text(encoding='utf-8'))
features=delivery.get('features',[])
if len(features)!=2:raise ValueError('Exactly two segments required')
segments=[f['geometry']['coordinates'] for f in features]
if any(len(s)!=2 or any(len(p)!=2 or any(not isinstance(v,(int,float)) or not math.isfinite(v) for v in p) for p in s) for s in segments):raise ValueError('Finite planar endpoints required')
core=_segment_contact_handover_primitive({'segment_a':segments[0],'segment_b':segments[1]});out=Path('out');out.mkdir(exist_ok=True)
geometry={'type':'Point','coordinates':core['point']} if core['kind']=='point' else {'type':'LineString','coordinates':core['segment']} if core['kind']=='overlap' else None
(out/'contact.geojson').write_text(json.dumps({'type':'Feature','geometry':geometry,'properties':{'contact_kind':core['kind'],'coordinate_space':'local-planar'}},indent=2),encoding='utf-8')
with (out/'segment-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['segment','start_x','start_y','end_x','end_y','degenerate']);w.writerows((i,*s[0],*s[1],s[0]==s[1]) for i,s in enumerate(segments))
(out/'contact-review.md').write_text(f"# Segment contact handover\n\nRelation: {core['kind']}\n\n{'Overlap is an interval requiring caller interpretation.' if core['kind']=='overlap' else 'Contact geometry is available in contact.geojson.'}\n\nExact arithmetic was used without snapping. Geometric contact does not establish network connectivity.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
