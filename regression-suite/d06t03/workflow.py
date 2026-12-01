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

raw=Path("staging/inputs/build-timing.json").read_text(encoding="utf-8")
data=json.loads(raw)

if any(v<0 for v in data['durations'].values()) or any(d not in data['durations'] for deps in data['dependencies'].values() for d in deps):raise ValueError('nonnegative durations and measured prerequisite targets required')
result=solve(data)
rows=[]
for n,finish in result['finish_times'].items():
 start=finish-data['durations'][n];slack=min([result['finish_times'][p]-data['durations'][p]-finish for p,deps in data['dependencies'].items() if n in deps] or [result['makespan']-finish])
 rows.append({'target':n,'earliest_start':start,'earliest_finish':finish,'duration':data['durations'][n],'on_selected_critical_path':n in result['critical_path']})
csv_file('deliverables/build-timing-plan.csv',['target','earliest_start','earliest_finish','duration','on_selected_critical_path'],rows)
write_json('deliverables/critical-path-review.json',{'makespan':result['makespan'],'targets':result['critical_path'],'optimization_queue':[{'target':n,'duration':data['durations'][n]} for n in result['critical_path']],'assumption':'unlimited parallel workers; measured target duration stable'})
review='The selected longest prerequisite chain determines an unlimited-worker lower bound. Equal-length paths use lexicographic tie-breaking; finite-worker contention is not hidden inside this timing estimate.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
