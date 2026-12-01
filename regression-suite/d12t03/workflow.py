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
csv_file('deliverables/unreachable-statements.csv',['line','source'],[{'line':i,'source':source_lines[i-1]} for i in result['unreachable_lines']])
write_json('deliverables/dead-code-review.json',{'hold_for_manual_cleanup':bool(result['unreachable_lines']),'unreachable_lines':result['unreachable_lines'],'automatic_deletion':False})
review='Statements after a terminal return/raise/break/continue are queued with exact source excerpts. Nested scopes are analyzed separately; no source lines are automatically removed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
