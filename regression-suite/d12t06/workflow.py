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
tree=ast.parse(raw);functions={n.name:n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
queue=[{'functions':names,'locations':[{'name':n,'start':functions[n].lineno,'end':functions[n].end_lineno} for n in names],'decision':'review_shared_helper','automatic_merge':False} for names in result['duplicate_groups']]
write_json('deliverables/refactor-queue.json',queue)
write_text('deliverables/clone-review.md','# Clone refactor discussion\n\n'+(''.join('- '+', '.join(q['functions'])+': inspect names, decorators and external state before extracting a helper.\n' for q in queue) or 'No normalized clone group found.\n'))
review='Local binding names are normalized while external references remain distinct. Clone groups are review suggestions; equivalent syntax does not establish equal side effects or safe automatic extraction.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
