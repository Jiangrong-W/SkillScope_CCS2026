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

raw=Path("staging/inputs/network-topology.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

result=solve(data)
from collections import deque
impact=[]
for a,b in result:
 remaining=list(data['edges']);remaining.remove([a,b] if [a,b] in remaining else [b,a]);adj={n:[] for n in data['nodes']}
 for u,v in remaining:adj[u].append(v);adj[v].append(u)
 seen={a};todo=[a]
 while todo:
  u=todo.pop()
  for v in adj[u]:
   if v not in seen:seen.add(v);todo.append(v)
 impact.append({'u':a,'v':b,'side_a':sorted(seen),'side_b_component':[]})
 other={b};todo=[b]
 while todo:
  u=todo.pop()
  for v in adj[u]:
   if v not in other:other.add(v);todo.append(v)
 impact[-1]['side_b_component']=sorted(other)
write_json('deliverables/single-link-failure-impact.json',impact)
csv_file('deliverables/critical-link-queue.csv',['u','v','side_a_nodes','side_b_nodes'],[{'u':r['u'],'v':r['v'],'side_a_nodes':len(r['side_a']),'side_b_nodes':len(r['side_b_component'])} for r in impact])

quote=lambda n:json.dumps(str(n),ensure_ascii=False)
def graph_dot(nodes,edges,directed=False):
 join=' -> ' if directed else ' -- '
 return ('digraph' if directed else 'graph')+' topology {\n'+''.join('  '+quote(n)+';\n' for n in nodes)+''.join('  '+quote(a)+join+quote(b)+';\n' for a,b,*rest in edges)+'}\n'

write_text('deliverables/network-topology.dot',graph_dot(data['nodes'],data['edges']))
review=f"{len(result)} single-link failures split a connected component. Both affected sides are enumerated; disconnected unrelated nodes are not mislabeled as a new outage. Parallel links remain distinct."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
