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

raw=Path("staging/inputs/query.sql").read_text(encoding="utf-8")
data={"sql":raw,"parameters":json.loads(Path("inputs/bindings.json").read_text())}

result=solve(data)
write_json('deliverables/bind-contract.json',{'ready':not result['missing'],'required':result['required'],'missing':result['missing'],'unused':result['unused'],'bound_values':{k:data['parameters'][k] for k in result['required'] if k in data['parameters']}})
write_text('deliverables/review-query.sql',data['sql'])
csv_file('deliverables/binding-review.csv',['parameter','status'],[{'parameter':k,'status':'missing' if k in result['missing'] else 'bound'} for k in result['required']]+[{'parameter':k,'status':'unused'} for k in result['unused']])
review='SQL '+('held because required values are absent.' if result['missing'] else 'has a complete named binding set; unused keys should be removed for clarity.')+' Values remain parameter data and are never interpolated into SQL.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
