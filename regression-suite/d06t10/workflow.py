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

raw=Path("staging/inputs/component-register.json").read_text(encoding="utf-8")
data=json.loads(raw)

packages=data['packages']
if len({p['id'] for p in packages})!=len(packages) or any(a not in {p['id'] for p in packages} or b not in {p['id'] for p in packages} for a,b in data['edges']):raise ValueError('unique source component IDs and known dependency endpoints required')
result=solve(data)
components=[{'type':'library','bom-ref':p['coordinate'],'name':p['name'],'version':p['version']} for p in result['packages']]
deps=[{'ref':p['coordinate'],'dependsOn':[b for a,b in result['edges'] if a==p['coordinate']]} for p in result['packages']]
write_json('deliverables/bom.cdx.json',{'bomFormat':'CycloneDX','specVersion':'1.5','version':1,'components':components,'dependencies':deps})
csv_file('deliverables/component-provenance.csv',['source_id','coordinate'],[{'source_id':p['id'],'coordinate':p['name']+'@'+p['version']} for p in packages])
write_json('deliverables/sbom-review.json',{'source_components':len(packages),'unique_coordinates':len(result['packages']),'deduplicated':len(packages)-len(result['packages']),'dependency_edges':len(result['edges']),'validation':'bounded CycloneDX-shaped offline inventory; no registry or vulnerability lookup'})
review='Duplicate source IDs for the same coordinate collapse into one component while the provenance CSV retains every original ID. Distinct versions remain separate; dependency edges are deduplicated.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
