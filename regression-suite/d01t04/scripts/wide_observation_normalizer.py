import csv
import json
import math
import re
from pathlib import Path

def wide_observation_normalizer_core(data):
    out=[]
    for r in data['rows']:
        for c in data['value_columns']:
            item={k:r.get(k) for k in data['id_columns']};item.update(variable=c,value=r.get(c));out.append(item)
    return out


with Path("staging/inputs/observations.ndjson").open(encoding="utf-8") as h:
    rows=[json.loads(line) for line in h if line.strip()]
roles=json.loads(Path("assets/field-roles.json").read_text())
ids,values=roles["identifier_fields"],roles["measurement_fields"]
if len(set(ids+values))!=len(ids+values):raise ValueError("Field roles must be distinct")
result=wide_observation_normalizer_core({"rows":rows,"id_columns":ids,"value_columns":values});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/long-observations.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(ids+["variable","value"])
    for r in result:w.writerow([json.dumps(r[k],ensure_ascii=False) for k in ids]+[r["variable"],json.dumps(r["value"],ensure_ascii=False)])
with Path("outputs/null-provenance.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["source_line","field","state"])
    for i,r in enumerate(rows):
        for field in values:w.writerow([i+1,field,"absent" if field not in r else "explicit_null" if r[field] is None else "present"])
schema={"columns":ids+["variable","value"],"identifier_fields":ids,"measurement_fields":values,"typed_cells":"JSON","source_records":len(rows),"long_records":len(result)}
Path("outputs/import-schema.json").write_text(json.dumps(schema,indent=2)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
