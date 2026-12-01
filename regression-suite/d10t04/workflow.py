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

raw=Path("staging/inputs/table.md").read_text(encoding="utf-8")
data={"table":raw}

rows=[[c.strip() for c in line.strip().strip('|').split('|')] for line in raw.splitlines() if line.strip()]
if len(rows)<2 or any(len(r)!=len(rows[0]) for r in rows):raise ValueError('rectangular header/separator/body required')
import re
if any(not re.fullmatch(r':?-+:?',m) for m in rows[1]):raise ValueError('invalid Markdown alignment separator')
result=solve(data)
write_text('deliverables/aligned-table.md',result['table']+'\n')
with Path('deliverables/table-data.csv').open('w',encoding='utf-8',newline='') as file:
 writer=csv.writer(file);writer.writerow(rows[0]);writer.writerows(rows[2:])
write_json('deliverables/table-layout.json',{'columns':[{'name':name,'width':width,'alignment':'center' if marker.startswith(':') and marker.endswith(':') else 'right' if marker.endswith(':') else 'left'} for name,width,marker in zip(rows[0],result['widths'],rows[1])],'body_rows':len(rows)-2})
review='Table is rectangular and preserves cells. Alignment markers determine left/right/center rendering; widths count characters rather than display cells.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
