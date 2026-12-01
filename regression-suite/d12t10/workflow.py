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

raw=Path("staging/inputs/review-module.py").read_text(encoding="utf-8")
data={"source":raw}
result=solve(data)
source_lines=raw.splitlines()
rows=[{'function':f['name'],'parameter':p,'issue':'missing'} for f in result['functions'] for p in f['missing']]+[{'function':f['name'],'parameter':p,'issue':'unknown'} for f in result['functions'] for p in f['unknown']]
csv_file('deliverables/docstring-corrections.csv',['function','parameter','issue'],rows)
write_text('deliverables/parameter-doc-stubs.rst','\n'.join('.. Function '+f['name']+'\n'+''.join(':param '+p+': TODO describe the actual parameter\n' for p in f['missing']) for f in result['functions']))
write_json('deliverables/documentation-gate.json',{'ready':not rows,'missing_count':sum(len(f['missing']) for f in result['functions']),'unknown_count':sum(len(f['unknown']) for f in result['functions'])})
review='Sphinx :param entries are compared to the function signature. Missing entries receive explicit TODO stubs; unknown names remain a correction queue rather than being silently deleted.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
