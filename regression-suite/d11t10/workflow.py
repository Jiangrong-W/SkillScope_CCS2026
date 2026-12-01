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

raw=Path("staging/inputs/review-comments.json").read_text(encoding="utf-8")
data={"positions":json.loads(raw),"hunks":json.loads(Path("inputs/patch-hunks.json").read_text())}

hunks=sorted(data['hunks'],key=lambda h:h['old_start'])
if any(h['old_count']<0 or h['new_count']<0 or h['old_start']<1 for h in hunks):raise ValueError('positive starts and nonnegative counts required')
if any(a['old_start']+a['old_count']>b['old_start'] for a,b in zip(hunks,hunks[1:])):raise ValueError('overlapping source hunks are ambiguous')
result=solve(data)
rows=[{'comment':i,'old_line':p,'new_line':n,'status':'manual_reattach' if n is None else 'relocated'} for i,(p,n) in enumerate(zip(data['positions'],result['mapped']))]
csv_file('deliverables/comment-relocation.csv',['comment','old_line','new_line','status'],rows)
write_json('deliverables/manual-comment-queue.json',[r for r in rows if r['new_line'] is None])
review='Comments on replaced/deleted source lines need manual reattachment. Remaining comments shift by preceding hunk deltas; no changed-line destination is guessed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
