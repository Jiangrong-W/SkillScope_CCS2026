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

raw=Path("staging/inputs/snippet.html").read_text(encoding="utf-8")
data={"html":raw}

result=solve(data)
write_text('deliverables/sanitized-snippet.html',result['html'])
from html.parser import HTMLParser
from urllib.parse import urlsplit
class Audit(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.active=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('script','style'):self.active.append(tag)
  if tag=='a':self.links.extend(v for k,v in attrs if k=='href' and v is not None)
before=Audit();before.feed(raw);after=Audit();after.feed(result['html'])
write_json('deliverables/html-publication-review.json',{'retained_links':after.links,'source_link_count':len(before.links),'removed_link_count':len(before.links)-len(after.links),'blocked_active_elements':before.active,'sanitizer':'bounded HTMLParser allowlist','manual_context_review_required':True})
review='Sanitized copy removes script/style content, arbitrary attributes and disallowed URL schemes. Embedding context, CSS and browser policy still need publication review; no browser or network was opened.'

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
