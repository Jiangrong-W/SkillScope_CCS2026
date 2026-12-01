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

raw=Path("staging/inputs/base-lines.json").read_text(encoding="utf-8")
data={"base":json.loads(raw),"left":json.loads(Path("inputs/left-lines.json").read_text()),"right":json.loads(Path("inputs/right-lines.json").read_text())}

result=solve(data)
write_text('deliverables/merge-preview.txt','\n'.join(result['lines'])+'\n')
conflicts=[{'line':i+1,'base':data['base'][i],'left':data['left'][i],'right':data['right'][i]} for i in result['conflicts']]
write_json('deliverables/manual-conflicts.json',conflicts)
write_json('deliverables/merge-gate.json',{'ready':not conflicts,'conflict_count':len(conflicts),'conflict_preview_policy':'retain base until resolved'})
review='Equal changes or one-sided changes merge automatically. Conflicting edits retain the base in the preview and enter the manual queue; no winner is silently selected.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
