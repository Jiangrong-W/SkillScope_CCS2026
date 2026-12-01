import csv
import json
import math
import re
from pathlib import Path

def schema_union_import_core(data):
    rows=[r for table in data['tables'] for r in table];cols=sorted({k for r in rows for k in r})
    return {'columns':cols,'rows':[[r.get(k) for k in cols] for r in rows]}


with open('staging/inputs/import-batches.json', encoding='utf-8') as h:
    manifest=json.load(h)
tables=[];lineage=[];types={};missing=[]
for batch_no,batch in enumerate(manifest["batches"]):
    file=Path(batch["path"])
    if file.is_absolute() or ".." in file.parts or file.parts[:2]!=("inputs","batches"):raise ValueError("Batch path must remain in inputs/batches")
    table=[json.loads(line) for line in file.read_text().splitlines() if line.strip()];tables.append(table)
    for line_no,row in enumerate(table):
        if not isinstance(row,dict):raise ValueError("Each batch row must be an object")
        lineage.append([len(lineage),batch_no,line_no+1,batch["path"]])
        for field,value in row.items():
            if value is not None:types.setdefault(field,set()).add(type(value).__name__)
result=schema_union_import_core({"tables":tables});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/aligned-import.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(result["columns"])
    for row in result["rows"]:w.writerow([json.dumps(value,ensure_ascii=False) for value in row])
with Path("outputs/import-lineage.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["output_row","batch_number","source_line","batch_path"]);w.writerows(lineage)
with Path("outputs/null-fill.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["output_row","column","null_origin"]);index=0
    for table in tables:
        for row in table:
            for column in result["columns"]:
                if column not in row or row[column] is None:w.writerow([index,column,"missing_field" if column not in row else "explicit_null"])
            index+=1
drift={"columns":result["columns"],"observed_types":{k:sorted(v) for k,v in sorted(types.items())},"type_conflicts":sorted(k for k,v in types.items() if len(v)>1),"batch_count":len(tables),"row_count":len(result["rows"])}
Path("outputs/schema-drift.json").write_text(json.dumps(drift,indent=2)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
