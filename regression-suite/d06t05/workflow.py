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

raw=Path("staging/inputs/build-manifest.json").read_text(encoding="utf-8")

data=json.loads(raw)
for target in data['targets'].values():
 path=Path(target.pop('source_path'))
 if not path.is_relative_to('inputs/sources') or '..' in path.parts:raise ValueError('source path outside provided source collection')
 target['source']=path.read_text(encoding='utf-8')


result=solve(data)
groups={}
for target,key in result.items():groups.setdefault(key,[]).append(target)
write_json('deliverables/cache-upload-manifest.json',{'targets':[{'target':n,'key':k,'source_sha256':hashlib.sha256(data['targets'][n]['source'].encode()).hexdigest(),'flags':data['targets'][n]['flags'],'dependency_keys':[result[d] for d in data['targets'][n]['deps']]} for n,k in result.items()],'upload_performed':False})
write_json('deliverables/reuse-review.json',[{'key':key,'identical_signature_targets':names,'share_candidate':len(names)>1} for key,names in sorted(groups.items())])
review='Keys bind actual source contents, flag order and dependency key order using the retained canonical JSON contract. Identical signatures are reuse candidates, not proof that undeclared environment inputs are irrelevant.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
