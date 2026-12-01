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

raw=Path("staging/inputs/source-lines.json").read_text(encoding="utf-8")
data=json.loads(Path("inputs/patch-request.json").read_text());data["lines"]=json.loads(raw)

result=solve(data)
write_text('deliverables/proposed-source.txt','\n'.join(result['lines'])+('\n' if result['lines'] else ''))
write_json('deliverables/patch-decision.json',{'apply':result['applied'],'context_start':data['start'],'source_sha256':hashlib.sha256(raw.encode()).hexdigest(),'source_lines':len(data['lines']),'proposed_lines':len(result['lines']),'on_failure':'original lines preserved'})
csv_file('deliverables/hunk-review.csv',['row','operation','text'],[{'row':i+1,'operation':row[:1],'text':row[1:]} for i,row in enumerate(data['hunk'])])
review='Patch '+('context matched; separate proposed source produced.' if result['applied'] else 'rejected; original line content retained in the proposal.')+' No partial patch or offset guessing is allowed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
