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
rows=[{**r,'source':source_lines[r['line']-1]} for r in result['fields']]
csv_file('deliverables/localization-fields.csv',['expression','conversion','format','line','source'],rows)
write_json('deliverables/localization-review.json',{'fields':result['fields'],'manual_review':[r for r in result['fields'] if r['format'] and '{' in r['format']],'expressions_evaluated':False,'guidance':'Preserve conversions, format specifications and nested dynamic width/precision fields when localizing.'})
review='F-string fields are extracted as AST text, including nested format expressions. Nothing is evaluated; localization must preserve conversion and formatting contracts.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
