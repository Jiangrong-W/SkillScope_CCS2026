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

raw=Path("staging/inputs/vendor-tree-code.json").read_text(encoding="utf-8")
data=json.loads(raw)

if isinstance(data['n'],bool) or data['n']<2 or len(data['sequence'])!=data['n']-2 or any(isinstance(x,bool) or not isinstance(x,int) or not 0<=x<data['n'] for x in data['sequence']):raise ValueError('tree code requires n>=2 and exactly n-2 registered integer labels')
result=solve(data)
from collections import Counter
degrees=Counter(n for edge in result for n in edge)
csv_file('deliverables/imported-tree-links.csv',['u','v'],[{'u':a,'v':b} for a,b in result])
write_json('deliverables/topology-import-register.json',{'node_count':data['n'],'link_count':len(result),'nodes':[{'node':n,'degree':degrees[n],'role':'leaf' if degrees[n]==1 else 'junction'} for n in range(data['n'])],'connected_tree_expected':len(result)==data['n']-1})

quote=lambda n:json.dumps(str(n),ensure_ascii=False)
def graph_dot(nodes,edges,directed=False):
 join=' -> ' if directed else ' -- '
 return ('digraph' if directed else 'graph')+' topology {\n'+''.join('  '+quote(n)+';\n' for n in nodes)+''.join('  '+quote(a)+join+quote(b)+';\n' for a,b,*rest in edges)+'}\n'

write_text('deliverables/imported-tree.dot',graph_dot(list(range(data['n'])),result))
review='The compact Prüfer code expands to a labeled tree with n-1 links. Degree/leaf roles and a native DOT diagram support import review; no device configuration is generated.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
