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

raw=Path("staging/inputs/source-copy.txt").read_text(encoding="utf-8")
data={"left":raw,"right":Path("inputs/revised-copy.txt").read_text(encoding="utf-8")}

a,b=data['left'],data['right']
if len(a)*len(b)>2000000:raise ValueError('edit proposal exceeds offline size cap')
result=solve(data);dp=[list(range(len(b)+1))]+[[i]+[0]*len(b) for i in range(1,len(a)+1)]
for i,x in enumerate(a,1):
 for j,y in enumerate(b,1):dp[i][j]=min(dp[i-1][j]+1,dp[i][j-1]+1,dp[i-1][j-1]+(x!=y))
i,j=len(a),len(b);edits=[]
while i or j:
 if i and j and dp[i][j]==dp[i-1][j-1]+(a[i-1]!=b[j-1]):
  edits.append({'op':'keep' if a[i-1]==b[j-1] else 'replace','source_offset':i-1,'before':a[i-1],'after':b[j-1]});i-=1;j-=1
 elif i and dp[i][j]==dp[i-1][j]+1:edits.append({'op':'delete','source_offset':i-1,'before':a[i-1],'after':''});i-=1
 else:edits.append({'op':'insert','source_offset':i,'before':'','after':b[j-1]});j-=1
edits.reverse()
if ''.join(e['after'] for e in edits)!=b or sum(e['op']!='keep' for e in edits)!=result['distance']:raise ValueError('edit proposal failed reconstruction')
write_json('deliverables/edit-proposal.json',{'distance':result['distance'],'steps':edits,'reconstructed':True})
write_text('deliverables/proposed-copy.txt',b)
review=f"Proposal has {result['distance']} insert/delete/replace edits. Ties prefer a diagonal match/replacement, then deletion; original text remains unchanged."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
