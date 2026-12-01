"""Prepare a minimum-cost one-to-one technician and service-bay dispatch sheet with alternative-cost and capacity checks."""
import csv
import json
from pathlib import Path

def _service_bay_dispatch_review_primitive(data):
    from itertools import permutations
    costs = data['costs']
    cost, assignment = min(((sum((costs[i][j] for i, j in enumerate(p))), p) for p in permutations(range(len(costs)))))
    return {'assignment': list(assignment), 'total_cost': cost}

import math
from itertools import permutations
with Path('staging/inputs/dispatch-costs.csv').open(newline='',encoding='utf-8') as stream:
    quoted=list(csv.DictReader(stream))
with Path('inputs/technicians.csv').open(newline='',encoding='utf-8') as stream:
    technicians=[r['technician_id'] for r in csv.DictReader(stream)]
with Path('inputs/service-bays.csv').open(newline='',encoding='utf-8') as stream:
    bays=[r['bay_id'] for r in csv.DictReader(stream)]
n=len(technicians)
if n!=len(bays) or n>8 or len(set(technicians))!=n or len(set(bays))!=n:raise ValueError('Equal unique rosters of at most eight required')
quotes={}
for row in quoted:
    pair=(row['technician_id'],row['bay_id']);value=float(row['cost'])
    if pair in quotes or pair[0] not in technicians or pair[1] not in bays or not math.isfinite(value):raise ValueError('Duplicate, unknown or nonfinite cost quote')
    quotes[pair]=value
if len(quotes)!=n*n:raise ValueError('Every dispatch pair needs a cost quote')
costs=[[quotes[t,b] for b in bays] for t in technicians];core=_service_bay_dispatch_review_primitive({'costs':costs})
if len(set(core['assignment']))!=n:raise AssertionError('Bay capacity check failed')
alternatives=sorted((sum(costs[i][j] for i,j in enumerate(p)),p) for p in permutations(range(n)))
out=Path('out');out.mkdir(exist_ok=True)
with (out/'dispatch-sheet.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['technician_id','bay_id','cost']);w.writerows((technicians[i],bays[j],costs[i][j]) for i,j in enumerate(core['assignment']))
with (out/'assignment-alternatives.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['technician_id','selected_bay','alternative_bay','alternative_total','extra_cost'])
    for i,j in enumerate(core['assignment']):
        alternative=next((p for p in alternatives if p[1][i]!=j),None)
        w.writerow([technicians[i],bays[j],bays[alternative[1][i]] if alternative else '',alternative[0] if alternative else '',alternative[0]-core['total_cost'] if alternative else ''])
template=Path('assets/dispatch-review-template.md').read_text(encoding='utf-8')
(out/'dispatch-review.md').write_text(template.format(count=n,total=core['total_cost'],ties=sum(c==core['total_cost'] for c,p in alternatives)),encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
