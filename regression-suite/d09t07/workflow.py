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

raw=Path("staging/inputs/feed.txt").read_text(encoding="utf-8")
data={"text":raw}

result=solve(data)
expanded=result['unit']*result['repetitions']
if expanded!=raw:raise ValueError('compact feed did not round-trip')
write_text('deliverables/repeat-unit.txt',result['unit'])
write_json('deliverables/feed-storage-plan.json',{'representation':'unit-times-count','unit_sha256':hashlib.sha256(result['unit'].encode()).hexdigest(),'repetitions':result['repetitions'],'original_bytes':len(raw.encode()),'unit_bytes':len(result['unit'].encode()),'deduplicate':result['repetitions']>1,'empty_feed':not raw,'round_trip_verified':True})
review='Repeated feeds can be represented by one minimal unit and a count. Single-occurrence feeds should remain unchanged; the empty feed uses count zero.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
