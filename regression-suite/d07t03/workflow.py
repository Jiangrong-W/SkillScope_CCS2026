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

raw=Path("staging/inputs/access-change.json").read_text(encoding="utf-8")
data = json.loads(raw)

if data['default'] not in ('allow','deny') or any(r['action'] not in ('allow','deny') for r in data['rules']): raise ValueError('actions must be allow or deny')
result=solve(data)
import ipaddress
networks=[ipaddress.ip_network(r['cidr'],strict=False) for r in data['rules']]
shadow=[]
for i,n in enumerate(networks):
 for j,p in enumerate(networks[:i]):
  if n.version==p.version and n.subnet_of(p): shadow.append({'rule':i,'shadowed_by':j}); break
csv_file('deliverables/address-decisions.csv',['address','decision','rule_index'],result)
write_json('deliverables/rule-audit.json',{'shadowed_rules':shadow,'fallback_addresses':[r['address'] for r in result if r['rule_index'] is None], 'deploy':'hold' if shadow else 'review'})
review=f"{len(result)} addresses rehearsed. {len(shadow)} fully shadowed rules require ordering review. Default: {data['default']}. No firewall changed."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
