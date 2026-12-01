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
rows=[{**r,'risk':'literal_code_review' if r['literal'] else 'dynamic_input_review','source':source_lines[r['line']-1]} for r in result['calls']]
csv_file('deliverables/dynamic-code-calls.csv',['name','line','literal','risk','source'],rows)
write_json('deliverables/evaluation-remediation.json',{'calls':rows,'release_review_required':bool(rows),'guidance':'Prefer JSON or ast.literal_eval for data only; literal eval/exec still requires manual code review.'})
review='Direct name calls to eval/exec are classified by whether the first argument is a literal string. Literal code is not marked safe; aliases and attribute calls are explicitly outside this detector.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
