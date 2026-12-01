"""Prepare a capped service-budget allocation with marginal-utility and unused-budget checks for the supplied service queues."""
import csv
import json
from pathlib import Path

def _capped_service_budget_review_primitive(data):
    import math
    weights, caps, budget = (data['weights'], data['caps'], data['budget'])
    if budget >= sum(caps):
        allocations = list(caps)
    elif budget <= 0:
        allocations = [0.0] * len(caps)
    else:
        lower, upper = (0.0, max(weights) + 1)
        for _ in range(100):
            marginal = (lower + upper) / 2
            values = [min(cap, max(0, weight / marginal - 1)) for weight, cap in zip(weights, caps)]
            if sum(values) > budget:
                lower = marginal
            else:
                upper = marginal
        allocations = [min(cap, max(0, weight / upper - 1)) for weight, cap in zip(weights, caps)]
    return {'allocations': allocations, 'utility': sum((weight * math.log1p(value) for weight, value in zip(weights, allocations)))}

import math
with Path('staging/inputs/service-queues.csv').open(newline='',encoding='utf-8') as stream:
    queues=list(csv.DictReader(stream))
weights=[float(r['priority_weight']) for r in queues];caps=[float(r['max_budget']) for r in queues];budget=float(Path('inputs/available-budget.txt').read_text(encoding='utf-8'))
if not math.isfinite(budget) or budget<0 or len({r['queue_id'] for r in queues})!=len(queues) or any(not math.isfinite(v) or v<=0 for v in weights) or any(not math.isfinite(v) or v<0 for v in caps):raise ValueError('Finite nonnegative budget/caps and positive weights required')
core=_capped_service_budget_review_primitive({'weights':weights,'caps':caps,'budget':budget});out=Path('out');out.mkdir(exist_ok=True);used=sum(core['allocations']);tolerance=1e-9*max(1,budget,sum(caps))
if used>budget+tolerance or any(v<0 or v>cap+tolerance for v,cap in zip(core['allocations'],caps)):raise AssertionError('Allocation balance/cap violation')
decision='ZERO BUDGET' if budget==0 else 'ALL QUEUES SATURATED' if budget>=sum(caps) else 'MARGINAL-UTILITY ALLOCATION'
with (out/'allocation-proposal.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['queue_id','weight','cap','proposed_allocation','marginal_utility','cap_status'])
    w.writerows((r['queue_id'],weight,cap,value,weight/(1+value),'AT CAP' if abs(value-cap)<=tolerance else 'ZERO' if value<=tolerance else 'INTERIOR') for r,weight,cap,value in zip(queues,weights,caps,core['allocations']))
with (out/'budget-balance.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['available','allocated','unused','sum_caps','utility','decision']);w.writerow([budget,used,max(0,budget-used),sum(caps),core['utility'],decision])
(out/'allocation-review.md').write_text(f"# Service budget allocation review\n\nDecision: {decision}\n\nBudget: {budget}; allocated: {used}; unused: {max(0,budget-used)}; model utility: {core['utility']}.\n\nEvery queue respects its supplied cap. Interior allocations share a marginal utility; zero and capped queues sit at constraints. Confirm the priority model before using this financial proposal.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
