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

raw=Path("staging/inputs/inspection-links.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

result=solve(data)
from collections import Counter
if result is not None:
 traveled=Counter(tuple(sorted((a,b))) for a,b in zip(result,result[1:]));supplied=Counter(tuple(sorted((a,b))) for a,b in data['edges'])
 if traveled!=supplied:raise ValueError('route does not consume each supplied physical edge exactly once')
steps=[] if result is None else [{'step':i+1,'from':a,'to':b} for i,(a,b) in enumerate(zip(result,result[1:]))]
csv_file('deliverables/inspection-route.csv',['step','from','to'],steps)
degree=Counter(n for edge in data['edges'] for n in edge)
write_json('deliverables/inspection-dispatch.json',{'dispatch':result is not None,'start':result[0] if result else None,'end':result[-1] if result else None,'odd_degree_nodes':sorted(n for n,d in degree.items() if d%2),'edges_to_inspect':len(data['edges']),'reason':'route verified against edge multiset' if result is not None else 'odd degree or disconnected active link components; do not dispatch'})
review='Inspection '+('route verified: the native CSV consumes every physical edge occurrence exactly once.' if result is not None else 'held because a one-pass route is impossible. Repair connectivity or permit repeated travel in a separate route optimization task.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
