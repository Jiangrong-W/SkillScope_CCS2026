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

raw=Path("staging/inputs/handbook.md").read_text(encoding="utf-8")
data={"markdown":raw}

result=solve(data)
csv_file('deliverables/anchor-register.csv',['ordinal','anchor'],[{'ordinal':i+1,'anchor':a} for i,a in enumerate(result['anchors'])])
write_json('deliverables/link-release-gate.json',{'publish':not result['broken_targets'],'repair_targets':result['broken_targets'],'anchors':result['anchors']})
write_text('deliverables/repair-links.md','# Internal link repair queue\n\n'+(''.join('- Missing target: `'+t+'`\n' for t in result['broken_targets']) or 'No missing internal link targets.\n'))
review='Handbook '+('held for internal target repairs.' if result['broken_targets'] else 'passed bounded internal link validation.')+' Fenced examples are ignored and duplicate heading slugs get stable numeric suffixes.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
