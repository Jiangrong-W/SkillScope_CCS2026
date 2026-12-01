from pathlib import Path
import ast,csv,io,json,hashlib,math
from primitive import solve

def write_text(path,text):
 p=Path(path);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding="utf-8")
def write_json(path,value):write_text(path,json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n")
def csv_file(path,headers,rows):
 p=Path(path);p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8',newline='') as f:
  writer=csv.DictWriter(f,fieldnames=headers);writer.writeheader();writer.writerows(rows)

raw=Path("staging/inputs/feature-launch.json").read_text(encoding="utf-8")
data=json.loads(raw)

result=solve(data)
proposed=set(data['enabled']); rounds=[]
for _ in range(100):
 additions=set().union(*(set(data['requires'].get(x,[])) for x in proposed)) if proposed else set()
 additions-=proposed
 if not additions: break
 rounds.append(sorted(additions)); proposed|=additions
else: raise ValueError('dependency closure did not converge')
proposal_conflicts=[sorted([a,b]) for a,b in data['excludes'] if a in proposed and b in proposed]
write_json('deliverables/enablement-proposal.json',{'enabled':sorted(proposed),'dependency_addition_rounds':rounds,'manual_conflicts':proposal_conflicts,'apply_automatically':False})
write_json('deliverables/launch-decision.json',{'ready':not result['missing_requires'] and not result['conflicts'],'original_findings':result})
review='Missing dependencies are proposed transitively, never enabled live. Exclusion conflicts require a product owner to choose which feature remains.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
