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

raw=Path("staging/inputs/schema-catalog.json").read_text(encoding="utf-8")
data=json.loads(raw); data["renames"]=json.loads(Path("inputs/rename-map.json").read_text())

result=solve(data)
write_json('deliverables/proposed-schema.json',{k:result[k] for k in ('columns','primary_key','foreign_keys')})
quote=lambda value:'"'+str(value).replace('"','""')+'"'
statements=[]
if result['valid']:
 occupied=set(data['columns'])|set(data['renames'].values()); staged=[]
 for index,(old,new) in enumerate(data['renames'].items()):
  if old==new:continue
  temp='__rename_stage_'+str(index)
  while temp in occupied:temp+='x'
  occupied.add(temp);staged.append((old,temp,new))
 statements=['ALTER TABLE '+quote('review_table')+' RENAME COLUMN '+quote(old)+' TO '+quote(temp)+';' for old,temp,new in staged]+['ALTER TABLE '+quote('review_table')+' RENAME COLUMN '+quote(temp)+' TO '+quote(new)+';' for old,temp,new in staged]
write_text('deliverables/rename-migration.sql','\n'.join(statements)+'\n' if statements else '-- No executable migration: '+('no changes' if result['valid'] else 'blocked by missing names or collisions')+'\n')
write_json('deliverables/schema-gate.json',{'approved':result['valid'],'errors':result['errors'],'execution':'manual only'})
review='Schema rename '+('ready for DBA review; primary and foreign key column references are synchronized.' if result['valid'] else 'blocked; retain original schema and do not emit ALTER statements.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
