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

raw=Path("staging/inputs/object-symbol-register.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len({o['name'] for o in data['objects']})!=len(data['objects']):raise ValueError('unique object names required')
result=solve(data)
rows=[{'object':name,'imported_symbol':symbol,'provider':provider} for name,mapping in result['resolved'].items() for symbol,provider in mapping.items()]
csv_file('deliverables/resolved-symbols.csv',['object','imported_symbol','provider'],rows)
write_json('deliverables/link-readiness.json',{'ready':not result['missing'] and not result['ambiguous'],'missing':result['missing'],'multiple_providers':result['ambiguous'],'linker_executed':False})
write_text('deliverables/link-review.txt','Missing symbols: '+', '.join(result['missing'])+'\nAmbiguous providers: '+json.dumps(result['ambiguous'],ensure_ascii=False)+'\n')
review='Exactly one exporting object resolves a symbol; missing and multiple providers hold linking. Self-provided imports are recorded explicitly, and object binaries are not executed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
