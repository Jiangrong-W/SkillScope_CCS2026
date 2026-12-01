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

raw=Path("staging/inputs/resource-quota.csv").read_text(encoding="utf-8")
data={"values":list(csv.DictReader(io.StringIO(raw)))}

if any(set(r)!={'kind','value'} for r in data['values']): raise ValueError('CSV must have kind,value headers')
result=solve(data)
accepted=[]; rejected=[]
for i,(source,item) in enumerate(zip(data['values'],result)):
 if 'error' in item: rejected.append({'row':i+2,**item})
 else: accepted.append({'row':i+2,'kind':item['kind'],'value':item['value'],'canonical_unit':'ms' if item['kind']=='duration' else 'B','negative_review':item['value']<0})
csv_file('deliverables/canonical-quotas.csv',['row','kind','value','canonical_unit','negative_review'],accepted)
write_json('deliverables/rejected-quotas.json',rejected)
write_json('deliverables/quota-decision.json',{'ready':not rejected and not any(r['negative_review'] for r in accepted),'valid_rows':len(accepted),'invalid_rows':len(rejected)})
review='Canonical milliseconds and bytes use decimal arithmetic. Fractional canonical units, unknown units and negative limits require review before rollout.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
