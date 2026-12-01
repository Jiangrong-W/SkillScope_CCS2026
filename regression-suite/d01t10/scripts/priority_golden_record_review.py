import csv
import json
import math
import re
from pathlib import Path

def priority_golden_record_review_core(data):
    k=data['key'];out={}
    for source in data['sources']:
        for r in source:
            item=out.setdefault(r[k],{k:r[k]})
            for field,value in r.items():
                if field!=k and (field not in item or item[field] is None):item[field]=value
    return [out[key] for key in sorted(out)]


with Path("staging/inputs/source-priority.json").open(encoding="utf-8") as h:
    plan=json.load(h)
sources=[];occurrences={}
for priority,filename in enumerate(plan["sources"]):
    file=Path(filename)
    if file.is_absolute() or ".." in file.parts or file.parts[:2]!=("inputs","entities"):raise ValueError("Priority source must remain local to inputs/entities")
    rows=[json.loads(line) for line in file.read_text().splitlines() if line.strip()];sources.append(rows)
    for line,row in enumerate(rows):
        if plan["key"] not in row:raise ValueError("Entity key missing")
        for field,value in row.items():
            if field!=plan["key"]:occurrences.setdefault((row[plan["key"]],field),[]).append((priority,line+1,filename,value))
result=priority_golden_record_review_core({"sources":sources,"key":plan["key"]});Path("outputs").mkdir(exist_ok=True)
Path("outputs/golden-records.ndjson").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in result))
with Path("outputs/field-ownership.csv").open("w",newline="",encoding="utf-8") as owner,Path("outputs/source-conflicts.csv").open("w",newline="",encoding="utf-8") as conflict:
    ow=csv.writer(owner);cw=csv.writer(conflict)
    ow.writerow(["entity","field","value","source_priority","source_file","source_line","state"]);cw.writerow(["entity","field","selected_value","alternative_value","alternative_source","alternative_line"])
    for r in result:
        for field,value in r.items():
            if field==plan["key"]:continue
            observations=occurrences[(r[plan["key"]],field)];chosen=next((p for p in observations if p[3] is not None),observations[-1])
            ow.writerow([json.dumps(r[plan["key"]]),field,json.dumps(value),chosen[0],chosen[2],chosen[1],"non_null_owner" if value is not None else "unresolved_null"])
            for priority,line,filename,alternative in observations:
                if alternative is not None and alternative!=value:cw.writerow([json.dumps(r[plan["key"]]),field,json.dumps(value),json.dumps(alternative),filename,line])
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
