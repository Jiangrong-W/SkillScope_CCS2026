"""Audit pairwise configuration coverage and deliver missing parameter combinations as a test-design backlog."""
import csv
import json
from pathlib import Path

def _pairwise_configuration_test_backlog_primitive(data):
    import itertools, json
    params = data['parameters']
    names = sorted(params)
    missing = []
    total = covered = 0

    def key(value):
        return json.dumps(value, sort_keys=True, separators=(',', ':'))
    for a, b in itertools.combinations(names, 2):
        observed = {(key(test[a]), key(test[b])) for test in data['tests'] if a in test and b in test}
        for va, vb in itertools.product(params[a], params[b]):
            total += 1
            if (key(va), key(vb)) in observed:
                covered += 1
            else:
                missing.append({'parameters': [a, b], 'values': [va, vb]})
    return {'total_pairs': total, 'covered_pairs': covered, 'missing': missing}

parameters = json.loads(Path('staging/inputs/parameter-domains.json').read_text(encoding='utf-8'))
tests=[json.loads(line) for line in Path('inputs/test-matrix.ndjson').read_text(encoding='utf-8').splitlines() if line]
if not isinstance(parameters,dict) or any(not isinstance(values,list) or any(isinstance(v,(dict,list)) for v in values) for values in parameters.values()):raise ValueError('Domains must be lists of scalar values')
if any(not isinstance(test,dict) for test in tests):raise ValueError('Configuration records must be objects')
core=_pairwise_configuration_test_backlog_primitive({'parameters':parameters,'tests':tests})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'missing-pairs.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['parameter_a','value_a_json','parameter_b','value_b_json'])
    w.writerows((r['parameters'][0],json.dumps(r['values'][0]),r['parameters'][1],json.dumps(r['values'][1])) for r in core['missing'])
decision='NO PAIR UNIVERSE' if core['total_pairs']==0 else 'DESIGN ADDITIONAL TESTS' if core['missing'] else 'DECLARED PAIRS COVERED'
(out/'pairwise-review.md').write_text(f"# Configuration pair review\n\n{decision}\n\nObserved required pairs: {core['covered_pairs']}/{core['total_pairs']}\n\nMissing-pairs.csv contains partial configurations requiring compatibility review. Complete pair coverage does not establish higher-order coverage.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
