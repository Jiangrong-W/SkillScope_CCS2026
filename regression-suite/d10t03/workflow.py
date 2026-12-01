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

raw=Path("staging/inputs/manuscript.md").read_text(encoding="utf-8")
data={"markdown":raw}

result=solve(data)
import re
keys=re.findall(r'^\[\^([^\]]+)\]:',raw,re.M);duplicates=sorted(k for k in set(keys) if keys.count(k)>1)
write_text('deliverables/manuscript-inline.md',result['text'])
write_json('deliverables/footnote-publication-gate.json',{'ready':not result['unresolved'] and not duplicates,'unresolved':result['unresolved'],'duplicate_definitions':duplicates,'duplicate_policy':'last definition wins in preview; manual review before publishing'})
review='Footnote publication '+('held: unresolved references or duplicate definitions need author review.' if result['unresolved'] or duplicates else 'ready: references expanded into parenthesized text in a separate copy.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
