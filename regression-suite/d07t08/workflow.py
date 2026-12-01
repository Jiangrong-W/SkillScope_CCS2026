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

raw=Path("staging/inputs/policy-register.json").read_text(encoding="utf-8")
data=json.loads(raw)

if any(not isinstance(v,list) for v in data['domains'].values()): raise ValueError('attribute domains must be arrays')
if math.prod(len(v) for v in data['domains'].values())>100000: raise ValueError('finite policy space exceeds 100000 contexts')
result=solve(data)
queue=[]
for i,ctx in enumerate(result):
 match=lambda rule:all(ctx.get(k)==v for k,v in rule.items())
 queue.append({'witness':i,'context':ctx,'allow_rules':[j for j,r in enumerate(data['allow']) if match(r)],'deny_rules':[j for j,r in enumerate(data['deny']) if match(r)]})
write_json('deliverables/resolution-queue.json',queue)
write_json('deliverables/policy-release.json',{'ready':not result,'conflicting_contexts':len(result),'enumerated_contexts':math.prod(len(v) for v in data['domains'].values())})
review='Policy '+('held; each contradictory context lists the exact participating allow and deny rule indexes.' if result else 'has no contradiction in the declared finite attribute domains.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
