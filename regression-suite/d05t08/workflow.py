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

raw=Path("staging/inputs/redundancy-topology.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

result=solve(data)
protected={frozenset((a,b)) for tri in result['triangles'] for a,b in __import__('itertools').combinations(tri,2)}
queue=[{'u':a,'v':b,'review':'not_in_any_triangle; assess longer cycles before changing links'} for a,b in data['edges'] if frozenset((a,b)) not in protected]
write_json('deliverables/local-redundancy-register.json',{'triangles':result['triangles'],'node_memberships':[{'node':n,'triangle_count':sum(n in t for t in result['triangles'])} for n in sorted(data['nodes'])]})
csv_file('deliverables/link-redundancy-review.csv',['u','v','review'],queue)
review=f"{result['count']} three-node redundant motifs found. A link absent from triangles is only a review candidate, not necessarily a bridge; longer cycles may protect it."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
