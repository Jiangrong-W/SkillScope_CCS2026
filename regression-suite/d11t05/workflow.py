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

raw=Path("staging/inputs/file-inventory.json").read_text(encoding="utf-8")
data={"files":json.loads(raw),"changes":json.loads(Path("inputs/change-register.json").read_text())}

result=solve(data)
rows=[]
for name,content in sorted(result['files'].items()):rows.append({'path':name,'utf8_bytes':len(content.encode()),'sha256':hashlib.sha256(content.encode()).hexdigest()})
csv_file('deliverables/release-file-inventory.csv',['path','utf8_bytes','sha256'],rows)
write_json('deliverables/rejected-changes.json',[{'change_index':i,'change':data['changes'][i]} for i in result['errors']])
write_json('deliverables/staged-file-bundle.json',{'files':result['files'],'publish':not result['errors'],'virtual_only':True})
review='File changes are replayed against a virtual inventory. Invalid operations are recorded without aborting subsequent review; any rejection holds publication of the staged bundle.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
