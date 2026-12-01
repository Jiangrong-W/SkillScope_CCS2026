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

raw=Path("staging/inputs/launcher-command.txt").read_text(encoding="utf-8")
data={"command":raw}

result=solve(data)
operators={'|','||','&&',';','>','>>','<','2>','&'}
flags=[]
if not result['valid']:flags.append('unbalanced_quote')
if not result['tokens']:flags.append('empty_argv')
if any(t in operators for t in result['tokens']):flags.append('shell_operator_requires_manual_review')
if any('\x00' in t for t in result['tokens']):flags.append('NUL_not_launchable')
write_json('deliverables/launcher-contract.json',{'argv':result['tokens'],'executable':result['tokens'][0] if result['tokens'] else None,'ready_for_argv_launch':not flags,'findings':flags,'execute':False})
csv_file('deliverables/argv-review.csv',['index','argument'],[{'index':i,'argument':t} for i,t in enumerate(result['tokens'])])
review='No command was executed. Use the argv contract with shell=False only after approving the executable; literal shell operators trigger review rather than a shell fallback.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
