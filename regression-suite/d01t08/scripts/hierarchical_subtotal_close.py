import csv
import json
import math
import re
from pathlib import Path

def hierarchical_subtotal_close_core(data):
    dims=data['dimensions'];out=[]
    for n in range(len(dims)+1):
        sums={}
        for r in data['rows']:
            key=tuple(r[k] for k in dims[:n]);sums[key]=sums.get(key,0)+r[data['measure']]
        for key in sorted(sums):out.append({'level':n,'key':list(key),'sum':sums[key]})
    return out


with Path("staging/inputs/hierarchy-contributions.ndjson").open(encoding="utf-8") as h:
    rows=[json.loads(line) for line in h if line.strip()]
plan=json.loads(Path("assets/rollup-plan.json").read_text())
for r in rows:
    if any(k not in r for k in plan["dimensions"]) or not isinstance(r.get(plan["measure"]),(int,float)) or not math.isfinite(r[plan["measure"]]):raise ValueError("Declared dimensions and finite measure are required")
result=hierarchical_subtotal_close_core(dict(plan,rows=rows));Path("outputs").mkdir(exist_ok=True)
with Path("outputs/subtotal-register.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["level","scope","hierarchy_key","subtotal"])
    for r in result:w.writerow([r["level"],"grand_total" if r["level"]==0 else "leaf" if r["level"]==len(plan["dimensions"]) else "subtotal",json.dumps(r["key"]),r["sum"]])
grand=sum(r[plan["measure"]] for r in rows)
with Path("outputs/level-control.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["level","groups","level_total","grand_total","difference"])
    for level in range(len(plan["dimensions"])+1):
        group=[r for r in result if r["level"]==level];total=sum(r["sum"] for r in group)
        if not math.isclose(total,grand,rel_tol=1e-12,abs_tol=1e-9):raise ValueError("Subtotal level does not reconcile")
        w.writerow([level,len(group),total,grand,total-grand])
outline=["Ordered dimensions: "+" → ".join(plan["dimensions"]),"Do not add subtotal rows across levels."]
for r in result:outline.append("  "*r["level"]+("GRAND TOTAL" if not r["key"] else " / ".join(map(str,r["key"])))+": "+str(r["sum"]))
Path("outputs/hierarchy-outline.txt").write_text("\n".join(outline)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
