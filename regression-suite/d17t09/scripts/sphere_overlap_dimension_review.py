"""Review two sphere dimensions and deliver intersection-volume evidence with a labeled cross-section schematic."""
import csv
import json
from pathlib import Path

def _sphere_overlap_dimension_review_primitive(data):
    import math
    a, b, d = (data['radius_a'], data['radius_b'], data['center_distance'])
    if d >= a + b:
        return {'relation': 'disjoint', 'intersection_volume': 0.0}
    if d <= abs(a - b):
        return {'relation': 'contained', 'intersection_volume': 4 * math.pi * min(a, b) ** 3 / 3}
    volume = math.pi * (a + b - d) ** 2 * (d * d + 2 * d * (a + b) - 3 * (a - b) ** 2) / (12 * d)
    return {'relation': 'overlap', 'intersection_volume': volume}

import math
with Path('staging/inputs/sphere-dimensions.csv').open(newline='',encoding='utf-8') as stream:
    rows=list(csv.DictReader(stream))
if len(rows)!=1:raise ValueError('One sphere dimension scenario required')
data={k:float(rows[0][k]) for k in ('radius_a','radius_b','center_distance')}
if not all(math.isfinite(v) and v>=0 for v in data.values()):raise ValueError('Finite nonnegative dimensions required')
core=_sphere_overlap_dimension_review_primitive(data);out=Path('out');out.mkdir(exist_ok=True)
with (out/'overlap-metrics.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['relation','intersection_volume_cubic_units','radius_a','radius_b','center_distance']);w.writerow([core['relation'],core['intersection_volume'],*data.values()])
a,b,d=data.values();scale=450/max(a+b+d,1);ca=60+a*scale;cb=ca+d*scale
(out/'cross-section.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="420"><circle cx="{ca}" cy="190" r="{a*scale}" fill="#0f766e" fill-opacity="0.25" stroke="#0f766e"/><circle cx="{cb}" cy="190" r="{b*scale}" fill="#2563eb" fill-opacity="0.25" stroke="#2563eb"/><text x="24" y="400">Sphere center-plane cross-section; schematic only</text></svg>\n',encoding='utf-8')
(out/'sphere-review.md').write_text(f"# Sphere dimension review\n\nRelation: {core['relation']}\n\nIntersection volume: {core['intersection_volume']} cubic input units\n\nThe SVG is a center-plane schematic, not a volume rendering. Review dimensions and physical-model assumptions before interpretation.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
