"""Prepare a minimum-area oriented planar footprint envelope with corners and an extent-review receipt."""
import csv
import json
from pathlib import Path

def _oriented_footprint_envelope_review_primitive(data):
    import math
    points = sorted(set(map(tuple, data['points'])))

    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def chain(sequence):
        result = []
        for p in sequence:
            while len(result) > 1 and cross(result[-2], result[-1], p) <= 0:
                result.pop()
            result.append(p)
        return result
    hull = chain(points)[:-1] + chain(reversed(points))[:-1]
    options = []
    for i, p in enumerate(hull):
        q = hull[(i + 1) % len(hull)]
        angle = math.atan2(q[1] - p[1], q[0] - p[0]) % (math.pi / 2)
        cosine, sine = (math.cos(angle), math.sin(angle))
        projected = [(x * cosine + y * sine, -x * sine + y * cosine) for x, y in points]
        lo_x, hi_x = (min((p[0] for p in projected)), max((p[0] for p in projected)))
        lo_y, hi_y = (min((p[1] for p in projected)), max((p[1] for p in projected)))
        area = (hi_x - lo_x) * (hi_y - lo_y)
        corners = [[round(x * cosine - y * sine, 12), round(x * sine + y * cosine, 12)] for x, y in ((lo_x, lo_y), (hi_x, lo_y), (hi_x, hi_y), (lo_x, hi_y))]
        start = min(range(4), key=lambda j: tuple(corners[j]))
        corners = corners[start:] + corners[:start]
        options.append((round(area, 12), round(math.degrees(angle), 12), corners))
    area, angle, corners = min(options)
    return {'angle': angle, 'area': area, 'rectangle': corners}

import math
with open('staging/inputs/footprint-points.csv', newline='', encoding='utf-8') as stream:
    points=[[float(r['x']),float(r['y'])] for r in csv.DictReader(stream)]
if len(set(map(tuple,points)))<2 or not all(math.isfinite(v) for p in points for v in p):raise ValueError('At least two unique finite footprint points required')
core=_oriented_footprint_envelope_review_primitive({'points':points});out=Path('out');out.mkdir(exist_ok=True)
with (out/'rectangle-corners.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['corner','x','y']);w.writerows((i,*p) for i,p in enumerate(core['rectangle']))
(out/'oriented-envelope.geojson').write_text(json.dumps({'type':'Feature','geometry':{'type':'Polygon','coordinates':[core['rectangle']+core['rectangle'][:1]]},'properties':{'area_square_units':core['area'],'orientation_degrees':core['angle'],'coordinate_space':'local-planar'}},indent=2),encoding='utf-8')
(out/'footprint-review.md').write_text(f"# Oriented footprint review\n\nArea: {core['area']} square local units; orientation: {core['angle']} degrees modulo 90\n\nDecision: {'REVIEW COLLINEAR ENVELOPE' if core['area']==0 else 'ENCLOSING RECTANGLE PREPARED'}\n\nThe rectangle bounds supplied points only. Review local units and unsurveyed gaps before engineering use.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
