import csv
import json
import math
import html
from pathlib import Path

def quantile_position_audit_primitive(data):
    v=sorted(data['values']);out=[]
    for p in data['probabilities']:
        h=(len(v)-1)*p;i=int(h);j=min(i+1,len(v)-1);out.append(v[i]+(h-i)*(v[j]-v[i]))
    return out


with Path("staging/inputs/measurement-samples.csv").open(encoding="utf-8",newline="") as h:
    rows=list(csv.DictReader(h))
values=[float(r["value"]) for r in rows]
with Path("assets/requested-quantiles.csv").open(newline="",encoding="utf-8") as h:requests=list(csv.DictReader(h))
probabilities=[float(r["probability"]) for r in requests]
if not values or any(not math.isfinite(x) for x in values) or any(not 0<=p<=1 for p in probabilities):raise ValueError("Finite nonempty samples and probabilities in [0,1] required")
ordered=sorted(enumerate(values),key=lambda x:(x[1],x[0]));result=quantile_position_audit_primitive({"values":values,"probabilities":probabilities});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/order-statistics.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["order_index","source_sample_id","value"])
    for rank,(i,value) in enumerate(ordered):w.writerow([rank,rows[i]["sample_id"],value])
with Path("outputs/quantiles.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/interpolation-positions.csv").open("w",newline="",encoding="utf-8") as audit:
    w=csv.writer(h);a=csv.writer(audit);w.writerow(["request_number","probability","quantile"]);a.writerow(["request_number","position_h","lower_index","upper_index","upper_weight","decision"])
    for i,(p,value) in enumerate(zip(probabilities,result)):
        pos=(len(values)-1)*p;lo=int(pos);hi=min(lo+1,len(values)-1)
        w.writerow([i,p,value]);a.writerow([i,pos,lo,hi,pos-lo,"single_sample" if len(values)==1 else "endpoint" if p in (0,1) else "linear_interpolation"])
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
