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

raw=Path("staging/inputs/service-config.json").read_text(encoding="utf-8")
data={"document":json.loads(raw),"schema":json.loads(Path("inputs/service-schema.json").read_text())}

result=solve(data)
issues=[{'pointer':r['pointer'],'rule':r['rule'],'severity':'error'} for r in result]
write_json('deliverables/config-issues.json',{'schema_dialect':'bounded-type-required-enum-range','issues':issues,'release':'hold' if result else 'ready'})
write_json('deliverables/release-config.json',{'approved':not result,'configuration':data['document'] if not result else None})
csv_file('deliverables/issue-locations.csv',['pointer','rule','severity'],issues)
review='Schema release '+('held; repair the listed JSON pointers. No implicit coercion is performed.' if result else 'ready; all supported schema checks passed.')

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
