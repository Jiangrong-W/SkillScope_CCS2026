"""Rank declared statements from pass/fail coverage evidence and produce a bounded fault-investigation queue."""
import csv
import json
from pathlib import Path

def _failure_spectrum_investigation_ranking_primitive(data):
    import math
    failed = sum((not test['passed'] for test in data['tests']))
    ranking = []
    for statement in set(data['statements']):
        ef = sum((not test['passed'] and statement in test['covered'] for test in data['tests']))
        ep = sum((test['passed'] and statement in test['covered'] for test in data['tests']))
        denom = failed * (ef + ep)
        score = ef / math.sqrt(denom) if denom else 0.0
        ranking.append({'statement': statement, 'score': score})
    return {'ranking': sorted(ranking, key=lambda r: (-r['score'], r['statement']))}

tests=[]
with Path('staging/inputs/coverage-spectrum.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['test_id','passed','covered_json']:raise ValueError('Coverage spectrum schema mismatch')
    for row in reader:
        if row['passed'] not in {'true','false'}:raise ValueError('Invalid test outcome')
        covered=json.loads(row['covered_json'])
        if not isinstance(covered,list) or any(not isinstance(x,str) for x in covered):raise ValueError('Coverage IDs must be strings')
        tests.append({'passed':row['passed']=='true','covered':covered})
statements=[s for s in Path('inputs/statement-catalog.txt').read_text(encoding='utf-8').splitlines() if s]
core=_failure_spectrum_investigation_ranking_primitive({'tests':tests,'statements':statements})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'investigation-ranking.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['rank','statement','ochiai','interpretation']);w.writerows((i,r['statement'],r['score'],'association-only') for i,r in enumerate(core['ranking'],1))
failed=sum(not t['passed'] for t in tests);unknown=sorted({s for t in tests for s in t['covered']}-set(statements))
(out/'spectrum-review.md').write_text(f"# Failure-spectrum review\n\nFailing test observations: {failed}\n\nDecision: {'NO FAILURE SIGNAL' if not failed else 'INVESTIGATE RANKED ASSOCIATIONS'}\n\nUndeclared covered statements: {unknown}\n\nUse investigation-ranking.csv to prioritize reading; no ranked statement is confirmed faulty by this evidence alone.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
