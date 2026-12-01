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

raw=Path("staging/inputs/bisect-session.json").read_text(encoding="utf-8")
data=json.loads(raw)

if len(set(data['commits']))!=len(data['commits']) or set(data['good'])&set(data['bad']):raise ValueError('unique commits and noncontradictory verdicts required')
result=solve(data)
lo,hi=result['interval'];unknown=[c for c in data['commits'][lo+1:hi] if c not in set(data['good']+data['bad']+data['skip'])]
status='boundary_located' if result['resolved'] else 'test_next' if result['next'] else 'blocked_by_skipped_or_contradictory_interval'
write_json('deliverables/next-test-request.json',{'status':status,'commit':result['next'],'remaining_candidates':unknown,'earliest_bad':data['commits'][hi] if 0<=hi<len(data['commits']) else None,'execute':False})
csv_file('deliverables/bisect-register.csv',['ordinal','commit','verdict'],[{'ordinal':i,'commit':c,'verdict':'good' if c in data['good'] else 'bad' if c in data['bad'] else 'skip' if c in data['skip'] else 'untested'} for i,c in enumerate(data['commits'])])
review='Bisect status: '+status+'. The next untested commit is nearest the current midpoint; a skipped interval remains unresolved instead of inventing a culprit.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
