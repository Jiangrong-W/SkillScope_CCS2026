"""Review a supplied multi-step privacy parameter ledger and calculate its advanced-composition bound for integration review."""
import csv
import json
from pathlib import Path

def _privacy_budget_composition_review_primitive(data):
    import math
    epsilons = data['epsilons']
    slack = data['slack_delta']
    epsilon = math.sqrt(2 * math.log(1 / slack) * sum((value * value for value in epsilons)))
    epsilon += sum((value * math.expm1(value) for value in epsilons))
    return {'epsilon_total': epsilon, 'delta_total': slack + sum(data['per_step_deltas'])}

import math
steps=[]
with Path('staging/inputs/mechanism-steps.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['step','epsilon','delta']:raise ValueError('Composition ledger schema mismatch')
    for r in reader:
        e,d=float(r['epsilon']),float(r['delta'])
        if not math.isfinite(e) or not math.isfinite(d) or e<0 or not 0<=d<1:raise ValueError('Invalid declared mechanism parameters')
        steps.append((r['step'],e,d))
slack=float(Path('inputs/slack-delta.txt').read_text(encoding='utf-8'))
if not 0<slack<1:raise ValueError('Slack must be in (0,1)')
core=_privacy_budget_composition_review_primitive({'epsilons':[r[1] for r in steps],'per_step_deltas':[r[2] for r in steps],'slack_delta':slack});out=Path('out');out.mkdir(exist_ok=True)
with (out/'composition-steps.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['step','epsilon','delta','epsilon_squared','epsilon_expm1']);w.writerows((i,e,d,e*e,e*math.expm1(e)) for i,e,d in steps)
(out/'composition-review.md').write_text(f"# Privacy parameter composition review\n\nDeclared steps: {len(steps)}\n\nAdvanced-composition epsilon: {core['epsilon_total']}\n\nTotal delta: {core['delta_total']}\n\nDecision: {'BOUND OUTSIDE USEFUL PROBABILITY RANGE' if core['delta_total']>=1 else 'PARAMETER BOUND CALCULATED'}\n\nVerify each mechanism contract and the intended accounting model before release-system integration.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
