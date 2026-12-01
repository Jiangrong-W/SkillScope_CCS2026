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

raw=Path("staging/inputs/cohort-conflicts.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

result=solve(data)
roster=[{'person':n,'cohort':result['colors'].get(n),'status':'assigned' if result['bipartite'] else 'hold_no_approved_roster'} for n in sorted(data['nodes'])]
csv_file('deliverables/cohort-roster.csv',['person','cohort','status'],roster)
write_json('deliverables/roster-gate.json',{'approved':result['bipartite'],'conflicting_pair':result['conflict'],'unassigned':[n for n in data['nodes'] if n not in result['colors']],'do_not_use_partial_coloring':not result['bipartite']})

quote=lambda n:json.dumps(str(n),ensure_ascii=False)
def graph_dot(nodes,edges,directed=False):
 join=' -> ' if directed else ' -- '
 return ('digraph' if directed else 'graph')+' topology {\n'+''.join('  '+quote(n)+';\n' for n in nodes)+''.join('  '+quote(a)+join+quote(b)+';\n' for a,b,*rest in edges)+'}\n'

write_text('deliverables/conflict-topology.dot',graph_dot(data['nodes'],data['edges']))
review='Two-cohort roster '+('feasible: every conflict crosses cohorts.' if result['bipartite'] else 'held: the displayed same-cohort conflict proves the partial coloring cannot be used.')+' Isolated people have cohort zero; actual shift availability is not inferred.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
