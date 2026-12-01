"""Review declared branch outcomes against observed test traces and prepare a targeted missing-outcome test backlog."""
import csv
import json
from pathlib import Path

def _branch_outcome_test_gap_review_primitive(data):
    branches = list(dict.fromkeys(data['branches']))
    observed = {(x['branch'], x['outcome']) for x in data['observations']}
    missing = []
    for branch in branches:
        for outcome in (False, True):
            if (branch, outcome) not in observed:
                missing.append({'branch': branch, 'outcome': outcome})
    total = 2 * len(branches)
    return {'covered': total - len(missing), 'total': total, 'missing': missing}

catalog = Path('staging/inputs/branch-catalog.txt').read_text(encoding='utf-8').splitlines()
branches=[x for x in catalog if x]
observations=[]
with Path('inputs/branch-outcomes.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['branch','outcome']:raise ValueError('Expected branch,outcome columns')
    for row in reader:
        if row['outcome'] not in {'true','false'}:raise ValueError('Unknown boolean outcome')
        observations.append({'branch':row['branch'],'outcome':row['outcome']=='true'})
core=_branch_outcome_test_gap_review_primitive({'branches':branches,'observations':observations})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'missing-outcomes.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['branch','required_outcome','test_objective'])
    w.writerows((r['branch'],str(r['outcome']).lower(),'Exercise this branch direction') for r in core['missing'])
unmapped=[r for r in observations if r['branch'] not in set(branches)]
with (out/'unmapped-observations.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['branch','outcome']);w.writerows((r['branch'],r['outcome']) for r in unmapped)
decision='NO REQUIREMENTS' if not core['total'] else 'ADD TESTS' if core['missing'] else 'DECLARED OUTCOMES COVERED'
(out/'coverage-review.md').write_text(f"# Branch-outcome review\n\nDecision: {decision}\n\nCovered: {core['covered']}/{core['total']}\n\nUnmapped observations: {len(unmapped)}\n\nRepeated catalog entries: {len(branches)-len(set(branches))}\n\nReview missing-outcomes.csv for test additions. Observed outcomes do not establish path coverage.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
