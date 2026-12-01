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
data={"source":raw};data.update(json.loads(Path("inputs/package-context.json").read_text()))
result=solve(data)
source_lines=raw.splitlines()
csv_file('deliverables/import-resolution.csv',['line','module','valid'],result['imports'])
write_json('deliverables/package-import-gate.json',{'package':data['package'],'ready':all(r['valid'] for r in result['imports']),'invalid_lines':[r['line'] for r in result['imports'] if not r['valid']],'resolved_modules':sorted(set(r['module'] for r in result['imports'] if r['module']))})
review='Relative levels are resolved against the supplied package components. Excessive parent levels hold packaging; resolved names are not imported or checked against installed dependencies.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
