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

raw=Path("staging/inputs/query-workload.json").read_text(encoding="utf-8")
data=json.loads(raw); data["indexes"]=json.loads(Path("inputs/index-catalog.json").read_text())

result=solve(data)
csv_file('deliverables/index-coverage.csv',['query','index','usable_columns'],[{**r,'usable_columns':','.join(r['usable_columns'])} for r in result])
advice=[]
for i,q in enumerate(data['queries']):
 rows=[r for r in result if r['query']==i];best=max(rows,key=lambda r:len(r['usable_columns']),default=None)
 advice.append({'query':i,'best_index':best['index'] if best and best['usable_columns'] else None,'covered_prefix':best['usable_columns'] if best else [],'review':'full_scan_risk' if not best or not best['usable_columns'] else 'validate_with_EXPLAIN','uncovered_predicates':sorted(set(q['equal']+[q['range']] if q.get('range') else q['equal'])-set(best['usable_columns'] if best else []))})
write_json('deliverables/query-advice.json',advice)
review='Index advice uses equality columns followed by at most one range column. Statistics, selectivity and actual query plans must be checked with EXPLAIN before adding indexes.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
