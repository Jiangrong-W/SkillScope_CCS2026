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

raw=Path("staging/inputs/package.gitignore").read_text(encoding="utf-8")
data={"patterns":raw.splitlines(),"paths":json.loads(Path("inputs/package-paths.json").read_text())}

result=solve(data)
unsafe=[p for p in data['paths'] if Path(p).is_absolute() or '..' in Path(p).parts]
write_text('deliverables/included-files.txt','\n'.join(result['included'])+('\n' if result['included'] else ''))
write_text('deliverables/ignored-files.txt','\n'.join(result['ignored'])+('\n' if result['ignored'] else ''))
write_json('deliverables/package-gate.json',{'ready':not unsafe,'unsafe_manifest_paths':unsafe,'included_count':len(result['included']),'ignored_count':len(result['ignored']),'archive_created':False})
review='Last matching rule wins, including ! re-inclusion. Only path strings are reviewed; unsafe absolute/parent paths hold a future archive operation.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
