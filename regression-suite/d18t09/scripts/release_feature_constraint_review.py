"""Review a release feature configuration from DIMACS constraints and deliver a satisfying proposal or a conflicting-rule handover."""
import csv
import json
from pathlib import Path

def _release_feature_constraint_review_primitive(data):

    def search(clauses, assignment):
        clauses = [list(clause) for clause in clauses]
        while True:
            reduced = []
            for clause in clauses:
                if any((abs(literal) in assignment and assignment[abs(literal)] == (literal > 0) for literal in clause)):
                    continue
                remaining = [literal for literal in clause if abs(literal) not in assignment]
                if not remaining:
                    return None
                reduced.append(remaining)
            clauses = reduced
            if not clauses:
                return assignment
            units = [clause[0] for clause in clauses if len(clause) == 1]
            if not units:
                break
            for literal in units:
                variable, value = (abs(literal), literal > 0)
                if variable in assignment and assignment[variable] != value:
                    return None
                assignment[variable] = value
        variable = min((abs(literal) for clause in clauses for literal in clause))
        for value in (False, True):
            answer = search(clauses, {**assignment, variable: value})
            if answer is not None:
                return answer
        return None
    assignment = search(data['clauses'], {})
    return {'satisfiable': assignment is not None, 'assignment': [assignment.get(i, False) for i in range(1, data['variable_count'] + 1)] if assignment is not None else None}

import re
policy_text = Path('staging/inputs/release-policy.cnf').read_text(encoding='utf-8')
header=None;tokens=[]
for line in policy_text.splitlines():
    line=line.strip()
    if not line or line.startswith('c'):continue
    if line.startswith('p'):
        fields=line.split()
        if header is not None or len(fields)!=4 or fields[:2]!=['p','cnf'] or tokens:raise ValueError('One DIMACS header before clauses required')
        header=(int(fields[2]),int(fields[3]));continue
    if header is None:raise ValueError('DIMACS header missing')
    tokens.extend(int(v) for v in line.split())
if header is None or header[0]<0 or header[0]>18 or header[1]<0 or header[1]>50:raise ValueError('Unsupported DIMACS dimensions')
clauses=[];current=[]
for token in tokens:
    if token==0:clauses.append(current);current=[]
    elif abs(token)>header[0]:raise ValueError('Literal outside variable catalog')
    else:current.append(token)
if current or len(clauses)!=header[1]:raise ValueError('Clause terminator or declared count mismatch')
with Path('inputs/feature-catalog.csv').open(newline='',encoding='utf-8') as stream:
    catalog=list(csv.DictReader(stream))
if [int(r['variable_id']) for r in catalog]!=list(range(1,header[0]+1)) or len({r['feature_name'] for r in catalog})!=len(catalog) or any(not re.fullmatch('[A-Z][A-Z0-9_]*',r['feature_name']) for r in catalog):raise ValueError('Consecutive unique safe feature catalog required')
core=_release_feature_constraint_review_primitive({'variable_count':header[0],'clauses':clauses});conflict=[]
if not core['satisfiable']:
    conflict=list(range(len(clauses)))
    for index in list(conflict):
        remaining=[i for i in conflict if i!=index]
        if not _release_feature_constraint_review_primitive({'variable_count':header[0],'clauses':[clauses[i] for i in remaining]})['satisfiable']:conflict=remaining
out=Path('out');out.mkdir(exist_ok=True)
env='# Offline feature proposal; review before use.\n'
if core['satisfiable']:
    env+=''.join(r['feature_name']+'='+('1' if value else '0')+'\n' for r,value in zip(catalog,core['assignment']))
else:env+='# WITHHELD: no satisfying feature configuration.\n'
(out/'feature-proposal.env').write_text(env,encoding='utf-8')
with (out/'clause-audit.csv').open('w',newline='',encoding='utf-8') as stream:
    w=csv.writer(stream);w.writerow(['rule_index','literals','status','deletion_minimal_conflict_member'])
    for i,clause in enumerate(clauses):
        satisfied=any(core['assignment'][abs(v)-1]==(v>0) for v in clause) if core['satisfiable'] else None
        if core['satisfiable'] and not satisfied:raise AssertionError('Proposed assignment failed clause audit')
        w.writerow([i,' '.join(map(str,clause)),'SATISFIED' if satisfied else 'WITHHELD',i in conflict])
(out/'constraint-review.md').write_text(f"# Release feature constraint review\n\nDecision: {'SATISFYING CONFIGURATION PROPOSED' if core['satisfiable'] else 'WITHHOLD: POLICY CONTRADICTION'}\n\nVariables: {header[0]}; clauses: {header[1]}; deletion-minimal conflicting rule indices: {conflict}.\n\nFalse-first branching gives a deterministic proposal. The exported file is an inert review artifact; consistency alone does not authorize deployment or prove feature compatibility.\n",encoding='utf-8')
Path('result.json').write_text(json.dumps(core,sort_keys=True),encoding='utf-8')
