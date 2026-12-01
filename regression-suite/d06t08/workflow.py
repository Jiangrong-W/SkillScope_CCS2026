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

raw=Path("staging/inputs/package-exports.json").read_text(encoding="utf-8")
data=json.loads(raw);data.update(json.loads(Path("inputs/consumer-request.json").read_text()))

result=solve(data)
rows=[]
for path,target in zip(data['subpaths'],result):
 unsafe=target is not None and (not target.startswith('./') or '..' in Path(target).parts)
 rows.append({'subpath':path,'target':target,'decision':'unresolved' if target is None else 'unsafe_target_review' if unsafe else 'resolved'})
csv_file('deliverables/consumer-export-map.csv',['subpath','target','decision'],rows)
write_json('deliverables/package-consumer-gate.json',{'ready':all(r['decision']=='resolved' for r in rows),'conditions':data['conditions'],'issues':[r for r in rows if r['decision']!='resolved'],'targets_imported':False})
review='Exact subpaths win, then the most specific wildcard prefix/suffix; condition priority is explicit with default last. Unresolved or escaping target paths hold consumption, and no module is imported.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
