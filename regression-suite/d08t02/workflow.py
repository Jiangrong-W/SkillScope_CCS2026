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

raw=Path("staging/inputs/source-records.jsonl").read_text(encoding="utf-8")
data={"records":[json.loads(line) for line in raw.splitlines() if line.strip()],"types":json.loads(Path("inputs/migration-types.json").read_text())}

result=solve(data)
failed={e['row'] for e in result['errors']}
write_text('deliverables/accepted-records.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for i,r in enumerate(result['records']) if i not in failed))
write_text('deliverables/quarantined-records.jsonl',''.join(json.dumps({'source_row':i+1,'source':data['records'][i],'converted':r},ensure_ascii=False)+'\n' for i,r in enumerate(result['records']) if i in failed))
csv_file('deliverables/conversion-errors.csv',['row','field'],[{'row':e['row']+1,'field':e['field']} for e in result['errors']])
review=f"{len(result['records'])-len(failed)} records accepted; {len(failed)} quarantined. Null and missing fields remain unchanged; rejected conversions retain their original values."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
