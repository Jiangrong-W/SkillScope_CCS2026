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

raw=Path("staging/inputs/transaction-register.json").read_text(encoding="utf-8")
data=json.loads(raw)

txs=data['transactions']
if len({t['id'] for t in txs})!=len(txs) or any(t['start']>t['commit'] for t in txs):raise ValueError('unique transaction IDs and start <= commit required')
result=solve(data)
csv_file('deliverables/write-conflicts.csv',['transaction','against','keys'],[{**r,'keys':','.join(r['keys'])} for r in result['conflicts']])
blocked=sorted({r['transaction'] for r in result['conflicts']})
write_json('deliverables/retry-plan.json',{'retry_after_fresh_snapshot':blocked,'uncontested':[t['id'] for t in sorted(txs,key=lambda t:t['id']) if t['id'] not in blocked],'automatic_abort':False})
review='Transactions that observed an overlapping commit in their open interval need a fresh-snapshot retry review. Equal boundary timestamps are excluded by the declared strict timing contract.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
