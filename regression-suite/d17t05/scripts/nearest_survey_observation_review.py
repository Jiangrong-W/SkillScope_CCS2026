"""Find the nearest pair in a supplied survey observation register and issue an ID-linked spacing review."""
import csv
import json
from pathlib import Path

def _nearest_survey_observation_review_primitive(data):
    import math
    points = sorted(((p[0], p[1], i) for i, p in enumerate(data['points'])))

    def distance(a, b):
        return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2, tuple(sorted((a[2], b[2]))))

    def closest(values):
        if len(values) <= 3:
            return min((distance(a, b) for i, a in enumerate(values) for b in values[i + 1:]), default=(float('inf'), ()))
        mid = len(values) // 2
        best = min(closest(values[:mid]), closest(values[mid:]))
        split_x = values[mid][0]
        strip = sorted((p for p in values if (p[0] - split_x) ** 2 <= best[0]), key=lambda p: p[1])
        for i, a in enumerate(strip):
            for b in strip[i + 1:]:
                if (b[1] - a[1]) ** 2 > best[0]:
                    break
                best = min(best, distance(a, b))
        return best
    squared, pair = closest(points)
    return {'pair_indices': list(pair), 'distance': math.sqrt(squared)}

import math
with Path('staging/inputs/observations.csv').open(newline='',encoding='utf-8') as stream:
    rows=list(csv.DictReader(stream))
points=[[float(r['x']),float(r['y'])] for r in rows]
if len(points)<2 or len({r['observation_id'] for r in rows})!=len(rows) or not all(math.isfinite(v) for p in points for v in p):raise ValueError('Supply at least two uniquely identified finite observations')
core=_nearest_survey_observation_review_primitive({'points':points});out=Path('out');out.mkdir(exist_ok=True);pair=core['pair_indices']
with (out/'nearest-pair.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['source_row','observation_id','x','y']);w.writerows((i,rows[i]['observation_id'],*points[i]) for i in pair)
(out/'nearest-pair.geojson').write_text(json.dumps({'type':'Feature','geometry':{'type':'LineString','coordinates':[points[i] for i in pair]},'properties':{'distance_local_units':core['distance'],'coordinate_space':'local-planar'}},indent=2),encoding='utf-8')
(out/'spacing-review.md').write_text(f"# Survey spacing review\n\nClosest source rows: {pair}; spacing: {core['distance']} local units\n\nDecision: {'REVIEW COINCIDENT OBSERVATIONS' if core['distance']==0 else 'NEAREST SPACING IDENTIFIED'}\n\nCheck observation identity before deduplication or engineering interpretation.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
