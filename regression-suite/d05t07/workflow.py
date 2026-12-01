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

raw=Path("staging/inputs/shipping-capacities.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['nodes']))!=len(data['nodes']) or any(a not in data['nodes'] or b not in data['nodes'] for a,b,*rest in data['edges']):raise ValueError('unique registered graph nodes and known edge endpoints required')

if data['source']==data['sink'] or data['source'] not in data['nodes'] or data['sink'] not in data['nodes'] or any(c<0 for a,b,c in data['edges']):raise ValueError('distinct registered terminals and nonnegative capacities required')
result=solve(data)
from collections import defaultdict
caps=defaultdict(int);flows={(r['u'],r['v']):r['flow'] for r in result['edge_flows']}
for a,b,c in data['edges']:caps[a,b]+=c
balance=defaultdict(int);res=defaultdict(dict)
for (a,b),cap in caps.items():
 flow=flows[a,b]
 if not 0<=flow<=cap:raise ValueError('allocation exceeds capacity')
 balance[a]-=flow;balance[b]+=flow
 res[a][b]=res[a].get(b,0)+cap-flow;res[b][a]=res[b].get(a,0)+flow
if any(balance[n]!=0 for n in data['nodes'] if n not in (data['source'],data['sink'])) or balance[data['sink']]!=result['max_flow'] or balance[data['source']]!=-result['max_flow']:raise ValueError('flow conservation failed')
reachable={data['source']};todo=list(reachable)
while todo:
 a=todo.pop()
 for b,c in res[a].items():
  if c>0 and b not in reachable:reachable.add(b);todo.append(b)
cut=[{'u':a,'v':b,'capacity':c} for (a,b),c in sorted(caps.items()) if a in reachable and b not in reachable]
if sum(r['capacity'] for r in cut)!=result['max_flow']:raise ValueError('allocation lacks a matching minimum cut')
csv_file('deliverables/shipment-allocation.csv',['u','v','flow','capacity','unused'],[{**r,'capacity':caps[r['u'],r['v']],'unused':caps[r['u'],r['v']]-r['flow']} for r in result['edge_flows']])
write_json('deliverables/bottleneck-certificate.json',{'source_side':sorted(reachable),'sink_side':sorted(set(data['nodes'])-reachable),'cut_edges':cut,'cut_capacity':sum(r['capacity'] for r in cut),'allocated_total':result['max_flow'],'conservation_verified':True})
review='Shipment allocation passes per-link capacity and intermediate-node conservation checks. The cut capacity equals allocated flow; opposing circulation is removed and repeated link capacities are summed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
