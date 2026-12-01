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

raw=Path("staging/inputs/submission.diff").read_text(encoding="utf-8")
data={"patch":raw}

result=solve(data)
csv_file('deliverables/hunk-integrity.csv',['hunk','old_count','new_count','observed_old','observed_new','matches'],[{'hunk':i+1,**h,'matches':h['old_count']==h['observed_old'] and h['new_count']==h['observed_new']} for i,h in enumerate(result['hunks'])])
write_text('deliverables/reviewed-submission.diff',raw)
write_json('deliverables/submission-gate.json',{'structurally_valid':result['valid'],'hunks':len(result['hunks']),'ready_for_context_check':result['valid'] and bool(result['hunks']),'applied':False})
review='Diff '+('ready for a separate context/application check.' if result['valid'] and result['hunks'] else 'held: invalid hunk structure or no actual hunk.')+' Hunk count validation does not prove the patch matches a repository.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
