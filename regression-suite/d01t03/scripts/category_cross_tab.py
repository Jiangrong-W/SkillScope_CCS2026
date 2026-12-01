import csv
import json
import math
import re
from pathlib import Path

def category_cross_tab_core(data):
    rows=data['rows'];gs=sorted({r['group'] for r in rows});cs=sorted({r['category'] for r in rows})
    sums={}
    for r in rows:sums[r['group'],r['category']]=sums.get((r['group'],r['category']),0)+r['value']
    return {'groups':gs,'categories':cs,'matrix':[[sums.get((g,c),0) for c in cs] for g in gs]}


with Path("staging/inputs/contributions.csv").open(encoding="utf-8",newline="") as h:
    incoming=list(csv.DictReader(h))
rows=[];cells={}
for i,r in enumerate(incoming):
    value=float(r["value"])
    if not math.isfinite(value): raise ValueError("Contribution values must be finite")
    item={"group":r["group"],"category":r["category"],"value":value};rows.append(item)
    cells.setdefault((r["group"],r["category"]),[]).append((i,value))
result=category_cross_tab_core({"rows":rows});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/cross-tab.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["group"]+result["categories"])
    for group,values in zip(result["groups"],result["matrix"]):w.writerow([group]+values)
with Path("outputs/cell-lineage.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["group","category","value","source_line_count","source_lines","state"])
    for g,values in zip(result["groups"],result["matrix"]):
        for c,total in zip(result["categories"],values):
            events=cells.get((g,c),[])
            w.writerow([g,c,total,len(events),";".join(str(i+2) for i,v in events),"no_source_lines" if not events else "observed_zero" if total==0 else "observed_amount"])
source_total=sum(r["value"] for r in rows);grid_total=sum(sum(v) for v in result["matrix"])
if not math.isclose(source_total,grid_total,rel_tol=1e-12,abs_tol=1e-9):raise ValueError("Cross-tab control does not reconcile")
Path("outputs/table-control.txt").write_text("Category contribution control\nSource lines: %d\nSource total: %s\nGrid total: %s\nReversal lines: %s\nDisposition: %s\n"%(len(rows),source_total,grid_total,",".join(str(i+2) for i,r in enumerate(rows) if r["value"]<0),"no_data" if not rows else "reconciled"))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
