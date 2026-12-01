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

raw=Path("staging/inputs/refinement-contract.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(data['variables'])>16 or len(set(data['variables']))!=len(data['variables']): raise ValueError('unique variables, maximum 16')
result=solve(data)
write_json('deliverables/refinement-certificate.json',{'variables':sorted(data['variables']),'checked_assignments':2**len(data['variables']),'accepted':result['entailed'],'counterexample':result['counterexample']})
if result['counterexample'] is not None:
 csv_file('deliverables/review-assignment.csv',['variable','value'],[{'variable':k,'value':v} for k,v in sorted(result['counterexample'].items())])
else: csv_file('deliverables/review-assignment.csv',['variable','value'],[])
review='Refinement '+('accepted over every Boolean assignment of the declared variables.' if result['entailed'] else 'rejected; the supplied assignment satisfies the premise and violates the required conclusion.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
