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

raw=Path("staging/inputs/document.xml").read_text(encoding="utf-8")
data={"xml":raw}

if '<!DOCTYPE' in raw.upper() or '<!ENTITY' in raw.upper():raise ValueError('DTD/entity declarations are not accepted')
result=solve(data)
write_text('deliverables/document-text.txt','\n'.join(p['text'] for p in result['paragraphs'])+'\n')
csv_file('deliverables/paragraph-register.csv',['paragraph','style','text'],[{'paragraph':i+1,'style':p['style'] or '', 'text':p['text']} for i,p in enumerate(result['paragraphs'])])
import re
outline=[]
for i,p in enumerate(result['paragraphs']):
 match=re.fullmatch(r'Heading([1-9])',p['style'] or '')
 if match:outline.append({'paragraph':i+1,'level':int(match.group(1)),'title':p['text']})
write_json('deliverables/editorial-outline.json',{'headings':outline,'empty_paragraphs':[i+1 for i,p in enumerate(result['paragraphs']) if not p['text']],'no_heading_styles':not outline})
review='Word paragraphs are flattened across text runs. Heading1–Heading9 styles form the review outline; missing styles require an author to confirm structure.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
