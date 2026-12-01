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

raw=Path("staging/inputs/document-catalog.json").read_text(encoding="utf-8")

catalog=json.loads(raw);documents={}
for item in catalog['documents']:
 path=Path(item['path'])
 if not path.is_relative_to('inputs/documents') or '..' in path.parts or item['id'] in documents:raise ValueError('safe unique document catalog required')
 documents[item['id']]=path.read_text(encoding='utf-8')
data={'documents':documents}


result=solve(data)
csv_file('deliverables/search-vocabulary.csv',['term','document_frequency','occurrences'],[{'term':t,'document_frequency':len(refs),'occurrences':sum(map(len,refs.values()))} for t,refs in result.items()])
write_json('deliverables/document-search-register.json',{'documents':[{'id':k,'characters':len(v),'indexed_terms':sum(1 for refs in result.values() if k in refs)} for k,v in sorted(documents.items())],'index_format':'lowercase ASCII-alphanumeric terms -> document -> character starts','case_sensitive':False})
review=f"Indexed {len(documents)} documents and {len(result)} terms. Positions are character offsets in original text; punctuation and non-ASCII words are outside the bounded tokenizer."

write_json("result.json",result)
write_text("deliverables/workflow-review.md","# Workflow decision\n\n"+review+"\n")
print(json.dumps(result,ensure_ascii=False,allow_nan=False))
