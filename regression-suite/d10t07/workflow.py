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

raw=Path("staging/inputs/reference.bib").read_text(encoding="utf-8")
data={"bibtex":raw}

result=solve(data)
required={'article':['title','author','journal','year'],'book':['title','author','publisher','year'],'misc':['title']}.get(result['type'],['title'])
missing=[key for key in required if not result['fields'].get(key)]
write_json('deliverables/bibliography-import.json',{'entry':result,'ready':result['valid'] and not missing,'missing_editorial_fields':missing})
csv_file('deliverables/reference-fields.csv',['field','value'],[{'field':k,'value':v} for k,v in sorted(result['fields'].items())])
write_text('deliverables/citation-preview.txt', ' — '.join(result['fields'].get(k,'[missing '+k+']') for k in ['author','title','year'])+'\n')
review='Bibliography '+('held; complete or repair the record before importing.' if not result['valid'] or missing else 'ready for editorial import.')+' Balanced braces and escaped quotes are parsed; no LaTeX macros are executed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
