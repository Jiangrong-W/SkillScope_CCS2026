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

raw=Path("staging/inputs/rebase-todo.txt").read_text(encoding="utf-8")

todo=[]
for line in raw.splitlines():
 if not line.strip() or line.lstrip().startswith('#'):continue
 parts=line.split()
 if len(parts)!=2:raise ValueError('each todo row requires action and commit ID')
 todo.append({'action':parts[0],'commit':parts[1]})
data={'todo':todo,'messages':json.loads(Path('inputs/commit-messages.json').read_text())}


result=solve(data)
write_text('deliverables/rehearsed-history.txt','\n\n'.join('Commit group: '+', '.join(c['ids'])+'\n'+c['message'] for c in result['commits'])+'\n')
write_json('deliverables/rebase-gate.json',{'ready':not result['errors'],'invalid_todo_rows':[i+1 for i in result['errors']],'resulting_commits':len(result['commits']),'git_mutated':False})
csv_file('deliverables/commit-origin-map.csv',['group','original_commit'],[{'group':i+1,'original_commit':cid} for i,c in enumerate(result['commits']) for cid in c['ids']])
review='Rebase '+('held for invalid commands, unknown IDs or a squash without a prior pick.' if result['errors'] else 'rehearsal ready for review.')+' Squashed messages retain original text; no Git commands were executed.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
