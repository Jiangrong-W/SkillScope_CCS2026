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

raw=Path("staging/inputs/key-design.json").read_text(encoding="utf-8")
data=json.loads(raw)

result=solve(data)
known=set(data['start']);steps=[]
while True:
 changed=False
 for i,d in enumerate(data['dependencies']):
  if set(d['left'])<=known:
   new=set(d['right'])-known
   if new: steps.append({'rule_index':i,'added':sorted(new),'available_before':sorted(known)});known|=new;changed=True
 if not changed:break
write_json('deliverables/key-derivation.json',{'start':data['start'],'steps':steps,'unreached':sorted(set(data['attributes'])-known),'superkey':result['is_superkey']})
redundant=[]
for attr in data['start']:
 test=dict(data,start=[a for a in data['start'] if a!=attr])
 if solve(test)['is_superkey']:redundant.append(attr)
write_json('deliverables/key-design-advice.json',{'accept_as_superkey':result['is_superkey'],'removable_key_attributes_individually':sorted(redundant),'candidate_key':result['is_superkey'] and not redundant})
review='The derivation records each newly reached attribute. A superkey with individually removable attributes should be minimized before adding a uniqueness constraint.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
