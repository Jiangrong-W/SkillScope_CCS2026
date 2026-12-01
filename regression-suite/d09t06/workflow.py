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

raw=Path("staging/inputs/annotation-text.txt").read_text(encoding="utf-8")
data={"text":raw,"positions":json.loads(Path("inputs/annotation-positions.json").read_text())}

if any(isinstance(p,bool) or not isinstance(p,int) for p in data['positions']):raise ValueError('annotation positions must be integer character boundaries')
result=solve(data)
rows=[{'annotation':i,'character_offset':p,'byte_offset':b,'status':'out_of_range' if b is None else 'ready'} for i,(p,b) in enumerate(zip(data['positions'],result['offsets']))]
csv_file('deliverables/annotation-offsets.csv',['annotation','character_offset','byte_offset','status'],rows)
write_json('deliverables/annotation-export.json',{'encoding':'UTF-8','source_sha256':hashlib.sha256(raw.encode()).hexdigest(),'valid_annotations':[r for r in rows if r['byte_offset'] is not None],'rejected_annotations':[r for r in rows if r['byte_offset'] is None],'byte_length':result['byte_length']})
review='Offsets point to code-point boundaries, including the end-of-text boundary. Rejected positions are retained in the queue; normalization would change this mapping and must be done separately.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
