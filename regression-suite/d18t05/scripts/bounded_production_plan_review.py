"""Produce an integer batch-production proposal with resource slack and an explicit infeasibility handover."""
import csv
import json
from pathlib import Path

def _bounded_production_plan_review_primitive(data):
    from itertools import product
    options = []
    for variables in product(*(range(lo, hi + 1) for lo, hi in data['bounds'])):
        if all((sum((a * x for a, x in zip(rule['coefficients'], variables))) <= rule['max'] for rule in data['constraints'])):
            objective = sum((a * x for a, x in zip(data['objective'], variables)))
            options.append((-objective, variables))
    if not options:
        return {'feasible': False, 'variables': None, 'objective_value': None}
    negative, variables = min(options)
    return {'feasible': True, 'variables': list(variables), 'objective_value': -negative}

import math
with Path('staging/inputs/products.csv').open(newline='',encoding='utf-8') as stream:
    products=list(csv.DictReader(stream))
ids=[r['product_id'] for r in products];bounds=[(int(r['min_batches']),int(r['max_batches'])) for r in products];profits=[float(r['profit_per_batch']) for r in products]
resources=[json.loads(line) for line in Path('inputs/resource-limits.ndjson').read_text(encoding='utf-8').splitlines() if line.strip()]
if len(ids)>8 or len(set(ids))!=len(ids) or any(lo>hi or lo<0 for lo,hi in bounds) or math.prod(hi-lo+1 for lo,hi in bounds)>200000 or not all(math.isfinite(v) for v in profits):raise ValueError('Invalid or unbounded production catalog')
constraints=[]
if len({r['resource_id'] for r in resources})!=len(resources):raise ValueError('Resource IDs must be unique')
for r in resources:
    if set(r['coefficients'])!=set(ids):raise ValueError('Each resource needs every product coefficient')
    values=[float(r['coefficients'][key]) for key in ids];limit=float(r['limit'])
    if not all(math.isfinite(v) for v in values+[limit]):raise ValueError('Finite resource model required')
    constraints.append({'coefficients':values,'max':limit})
core=_bounded_production_plan_review_primitive({'bounds':bounds,'objective':profits,'constraints':constraints});out=Path('out');out.mkdir(exist_ok=True)
diagnostic=core['variables'] if core['feasible'] else [lo for lo,hi in bounds]
with (out/'production-proposal.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['product_id','approved_proposal_batches','profit_per_batch','decision'])
    w.writerows((key,core['variables'][i] if core['feasible'] else '',profits[i],'PROPOSED' if core['feasible'] else 'WITHHELD') for i,key in enumerate(ids))
with (out/'resource-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['resource_id','evaluated_vector','load','limit','slack','within_limit'])
    for r,rule in zip(resources,constraints):
        load=sum(a*x for a,x in zip(rule['coefficients'],diagnostic));w.writerow([r['resource_id'],'PROPOSAL' if core['feasible'] else 'LOWER-BOUND DIAGNOSTIC',load,rule['max'],rule['max']-load,load<=rule['max']])
(out/'production-review.md').write_text(f"# Production plan review\n\nDecision: {'FEASIBLE PROPOSAL' if core['feasible'] else 'WITHHOLD: NO FEASIBLE BATCH VECTOR'}\n\nObjective: {core['objective_value']}; combinations reviewed: {math.prod(hi-lo+1 for lo,hi in bounds)}.\n\nEqual objective values use the earliest batch vector. A withheld case shows lower-bound loads only as a diagnostic. Validate all supplied coefficients before production approval.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
