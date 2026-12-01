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

raw=Path("staging/inputs/review-module.py").read_text(encoding="utf-8")
data={"source":raw}
result=solve(data)
source_lines=raw.splitlines()
parts=['# Public Python interface\n']
for f in result['functions']:
 parts.extend(['## '+f['name']+'\n','Return: `'+str(f['returns'])+'`\n','| Parameter | Kind | Annotation |\n|---|---|---|\n'])
 for p in f['parameters']:parts.append('| '+p['name']+' | '+p['kind']+' | '+str(p['annotation'])+' |\n')
write_text('deliverables/public-api.md','\n'.join(parts))
write_json('deliverables/interface-gaps.json',[{'function':f['name'],'missing_parameter_annotations':[p['name'] for p in f['parameters'] if p['annotation'] is None],'missing_return_annotation':f['returns'] is None} for f in result['functions']])
review='Only public top-level functions are exported. Parameter kinds remain explicit, including positional-only and keyword-only contracts; missing annotations are documentation gaps, not inferred types.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
