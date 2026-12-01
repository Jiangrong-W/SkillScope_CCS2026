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

raw=Path("staging/inputs/package-request.json").read_text(encoding="utf-8")
data=json.loads(raw);data["packages"]=json.loads(Path("inputs/package-catalog.json").read_text())

import re
for name,versions in data['packages'].items():
 if len({p['version'] for p in versions})!=len(versions) or any(not re.fullmatch(r'\d+\.\d+\.\d+',p['version']) for p in versions):raise ValueError('unique numeric three-part versions required')
for constraint in list(data['roots'].values())+[c for versions in data['packages'].values() for p in versions for c in p.get('deps',{}).values()]:
 if not constraint.strip() or re.sub(r'(>=|<=|==|>|<|=)?\s*\d+\.\d+\.\d+','',constraint).strip():raise ValueError('unsupported or empty version constraint')
result=solve(data)
selected=[]
if result:
 for name,version in result.items():
  p=next(p for p in data['packages'][name] if p['version']==version);selected.append({'name':name,'version':version,'dependencies':p.get('deps',{})})
write_json('deliverables/dependency-lock.json',{'lockfile_version':1,'resolved':result is not None,'packages':selected,'offline':True})
write_json('deliverables/dependency-release-gate.json',{'ready':result is not None,'roots':data['roots'],'decision':'review locked catalog versions' if result is not None else 'hold; supplied catalog cannot satisfy all root/transitive constraints','installed':False})
review='Resolution uses the newest viable numeric version per package with backtracking when transitive requirements conflict. Nothing was downloaded or installed; an unsatisfied catalog emits no approved lock.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
