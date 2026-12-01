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

raw=Path("staging/inputs/dispatch-network.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

if data['source'] not in data['nodes'] or any(w<0 for a,b,w in data['edges']):raise ValueError('registered source and nonnegative route costs required')
result=solve(data)
rows=[{'destination':n,'cost':result['distances'].get(n),'route':' -> '.join(map(str,result['paths'].get(n,[]))),'status':'reachable' if n in result['paths'] else 'manual_alternate_transport'} for n in sorted(data['nodes'])]
csv_file('deliverables/dispatch-route-sheet.csv',['destination','cost','route','status'],rows)
write_json('deliverables/unreachable-destinations.json',[n for n in sorted(data['nodes']) if n not in result['paths']])

quote=lambda n:json.dumps(str(n),ensure_ascii=False)
def graph_dot(nodes,edges,directed=False):
 join=' -> ' if directed else ' -- '
 return ('digraph' if directed else 'graph')+' topology {\n'+''.join('  '+quote(n)+';\n' for n in nodes)+''.join('  '+quote(a)+join+quote(b)+';\n' for a,b,*rest in edges)+'}\n'

write_text('deliverables/dispatch-topology.dot',graph_dot(data['nodes'],data['edges'],True))
review='Routes use directed nonnegative cost edges. Equal-cost routes choose lexicographically smaller simple paths; unreachable destinations remain a manual transport queue.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
