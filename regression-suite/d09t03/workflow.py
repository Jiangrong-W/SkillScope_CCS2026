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

raw=Path("staging/inputs/label.txt").read_text(encoding="utf-8")
data={"text":raw}

result=solve(data)
rows=[];offset=0
for i,c in enumerate(result['clusters']):
 rows.append({'cluster':i,'text':c,'character_start':offset,'character_end':offset+len(c),'utf8_bytes':len(c.encode('utf-8'))});offset+=len(c)
csv_file('deliverables/display-clusters.csv',['cluster','text','character_start','character_end','utf8_bytes'],rows)
write_json('deliverables/label-preview.json',{'original':raw,'display_limit':12,'preview':''.join(result['clusters'][:12]),'truncated':result['count']>12,'review_leading_joiner':raw.startswith('‍')})
review='Preview uses at most 12 retained clusters. Combining marks, variation selectors and ZWJ joins remain together; this bounded algorithm does not cover every Unicode grapheme rule.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
