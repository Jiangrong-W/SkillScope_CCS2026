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

raw=Path("staging/inputs/print-layout.json").read_text(encoding="utf-8")
data=json.loads(raw); data["paragraphs"]=json.loads(Path("inputs/paragraphs.json").read_text())

if not isinstance(data['width'],int) or data['width']<1 or not isinstance(data['page_lines'],int) or data['page_lines']<1:raise ValueError('positive integer width and page_lines required')
result=solve(data)
proof=''.join('\n'.join(page) for page in result['pages'])
write_text('deliverables/print-proof.txt',proof)
write_json('deliverables/page-manifest.json',{'width':data['width'],'page_lines':data['page_lines'],'pages':[{'number':i+1,'lines':len(p),'partial_page':len(p)<data['page_lines']} for i,p in enumerate(result['pages'])],'total_lines':result['line_count']})
review=f"{len(result['pages'])} pages prepared at {data['width']} characters by {data['page_lines']} lines. Form feeds separate pages; empty paragraphs preserve a blank line."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
