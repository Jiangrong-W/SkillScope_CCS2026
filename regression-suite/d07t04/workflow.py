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

raw=Path("staging/inputs/promotion-policy.json").read_text(encoding="utf-8")
data=json.loads(raw); data["base"]=json.loads(Path("inputs/base.json").read_text()); data["override"]=json.loads(Path("inputs/override.json").read_text())

result=solve(data)
blocked=any(result['violations'].values())
write_json('deliverables/promotion-decision.json',{'status':'blocked' if blocked else 'ready_for_approval','violations':result['violations'],'changed_keys':result['changed_keys']})
write_json('deliverables/proposed-config.json',data['base'] if blocked else result['effective'])
changes=[{'key':k,'before':json.dumps(data['base'].get(k),ensure_ascii=False),'after':json.dumps(result['effective'][k],ensure_ascii=False),'forbidden':k in data['forbidden']} for k in result['changed_keys']]
csv_file('deliverables/promotion-diff.csv',['key','before','after','forbidden'],changes)
review='Promotion '+('blocked: retain the baseline; resolve violations before approval.' if blocked else 'ready for approval: proposed config contains the override winners.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
