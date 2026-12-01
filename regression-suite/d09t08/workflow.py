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

raw=Path("staging/inputs/original.txt").read_text(encoding="utf-8")
data={"left":raw,"right":Path("inputs/revised.txt").read_text(encoding="utf-8")}

if len(data['left'])*len(data['right'])>2000000:raise ValueError('alignment exceeds offline matrix limit')
result=solve(data)
a,b=data['left'],data['right'];dp=[[0]*(len(b)+1) for _ in range(len(a)+1)]
for i,x in enumerate(a,1):
 for j,y in enumerate(b,1):dp[i][j]=dp[i-1][j-1]+1 if x==y else max(dp[i-1][j],dp[i][j-1])
i,j=len(a),len(b);witness=[]
while i and j:
 if a[i-1]==b[j-1]:witness.append({'original_offset':i-1,'revised_offset':j-1,'character':a[i-1]});i-=1;j-=1
 elif dp[i-1][j]>=dp[i][j-1]:i-=1
 else:j-=1
witness.reverse()
if len(witness)!=result['length']:raise ValueError('alignment length mismatch')
csv_file('deliverables/retained-character-alignment.csv',['original_offset','revised_offset','character'],witness)
write_json('deliverables/retention-assessment.json',{'retained_characters':result['length'],'original_characters':len(a),'revised_characters':len(b),'retention_ratio':result['length']/len(a) if a else 1,'review':'substantial_revision' if a and result['length']/len(a)<0.8 else 'mostly_retained'})
review='Alignment records one reproducible longest common subsequence. This is a character retention review, not a claim that meaning is preserved.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
