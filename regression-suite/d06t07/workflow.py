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

raw=Path("staging/inputs/build-variables.json").read_text(encoding="utf-8")
data=json.loads(raw)

result=solve(data)
csv_file('deliverables/expanded-variables.csv',['variable','value'],[{'variable':k,'value':v} for k,v in result['values'].items()])
write_json('deliverables/variable-release-gate.json',{'ready':not result['errors'],'blocked_variables':result['errors'],'requested':data['requested'],'shell_evaluated':False})
write_json('deliverables/expanded-build-config.json',result['values'])
review='Only ${IDENTIFIER} references expand recursively. Cycles and undefined names are isolated by requested variable; successful variables remain available but any error holds the full configuration release.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
