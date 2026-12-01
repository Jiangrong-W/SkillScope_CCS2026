"""Audit a mutation-testing ledger and produce a survivor backlog with explicit equivalent and invalid exclusions."""
import csv
import json
from pathlib import Path

def _mutation_survivor_review_primitive(data):
    killed = survived = excluded = 0
    for mutant in data['mutants']:
        if mutant['equivalent'] or mutant['status'] == 'invalid':
            excluded += 1
        elif mutant['status'] == 'killed':
            killed += 1
        elif mutant['status'] == 'survived':
            survived += 1
        else:
            raise ValueError('Unknown mutation status')
    total = killed + survived
    return {'killed': killed, 'survived': survived, 'excluded': excluded, 'score': killed / total if total else None}

mutants=[];ids=set()
with Path('staging/inputs/mutants.csv').open(newline='',encoding='utf-8') as stream:
    reader=csv.DictReader(stream)
    if reader.fieldnames!=['id','status','equivalent']:raise ValueError('Mutation schema mismatch')
    for row in reader:
        if row['id'] in ids or row['status'] not in {'killed','survived','invalid'} or row['equivalent'] not in {'true','false'}:raise ValueError('Invalid mutation record')
        ids.add(row['id']);mutants.append({'id':row['id'],'status':row['status'],'equivalent':row['equivalent']=='true'})
core=_mutation_survivor_review_primitive({'mutants':mutants})
out=Path('out');out.mkdir(exist_ok=True)
with (out/'mutation-ledger.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['id','status','denominator','reason'])
    w.writerows((r['id'],r['status'],not(r['equivalent'] or r['status']=='invalid'),'equivalent' if r['equivalent'] else 'invalid' if r['status']=='invalid' else 'eligible') for r in mutants)
with (out/'survivor-backlog.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['mutant','next_action']);w.writerows((r['id'],'Design a discriminating test after reviewing the mutation') for r in mutants if r['status']=='survived' and not r['equivalent'])
decision='INSUFFICIENT ELIGIBLE EVIDENCE' if core['score'] is None else 'SURVIVORS REQUIRE REVIEW' if core['survived'] else 'ALL ELIGIBLE MUTANTS KILLED'
(out/'mutation-review.md').write_text(f"# Mutation review\n\n{decision}\n\nKilled: {core['killed']}; survived: {core['survived']}; excluded: {core['excluded']}; score: {core['score']}\n\nCheck exclusion evidence in mutation-ledger.csv before comparing scores across runs.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
