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

raw=Path("staging/inputs/master-data.jsonl").read_text(encoding="utf-8")
data=json.loads(Path("inputs/dependency-rule.json").read_text()); data["records"]=[json.loads(l) for l in raw.splitlines() if l.strip()]

result=solve(data)
bad=set(x for pair in result['violating_pairs'] for x in pair)
write_text('deliverables/accepted-master-data.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for i,r in enumerate(data['records']) if i not in bad))
write_json('deliverables/quarantine-groups.json',[{'rows':[i+1,j+1],'left':data['records'][i],'right':data['records'][j],'determinant_values':{k:data['records'][i].get(k) for k in data['determinants']}} for i,j in result['violating_pairs']])
review=f"{len(bad)} rows quarantined by conflicts; {len(data['records'])-len(bad)} accepted. No winner is guessed when one determinant maps to different dependent values."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
