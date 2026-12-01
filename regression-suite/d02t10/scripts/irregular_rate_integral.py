import csv
import json
import math
import html
from pathlib import Path

def irregular_rate_integral_primitive(data):
    x,y=data['x'],data['y'];c=[0]
    for i in range(1,len(x)):c.append(c[-1]+(x[i]-x[i-1])*(y[i]+y[i-1])/2)
    return {'area':c[-1],'cumulative':c}


with Path("staging/inputs/rate-observations.csv").open(encoding="utf-8",newline="") as h:
    rows=list(csv.DictReader(h))
x=[float(r["elapsed_seconds"]) for r in rows];y=[float(r["rate"]) for r in rows];units=json.loads(Path("assets/rate-units.json").read_text())
if not x or any(not math.isfinite(v) for v in x+y) or any(b<=a for a,b in zip(x,x[1:])):raise ValueError("Finite rates on a strictly increasing observation horizon required")
result=irregular_rate_integral_primitive({"x":x,"y":y});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/interval-areas.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["interval","start_seconds","end_seconds","width_seconds","start_rate","end_rate","signed_area"])
    for i in range(1,len(x)):w.writerow([i-1,x[i-1],x[i],x[i]-x[i-1],y[i-1],y[i],result["cumulative"][i]-result["cumulative"][i-1]])
with Path("outputs/cumulative-quantity.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["elapsed_seconds","rate","cumulative_quantity"]);w.writerows(zip(x,y,result["cumulative"]))
lo=min(result["cumulative"]+[0]);span=max(result["cumulative"]+[0])-lo or 1;xspan=x[-1]-x[0] or 1
points=' '.join(str(45+620*(t-x[0])/xspan)+','+str(250-210*(v-lo)/span) for t,v in zip(x,result["cumulative"]))
svg='<svg xmlns="http://www.w3.org/2000/svg" width="720" height="310"><title>Cumulative signed quantity</title><polyline fill="none" stroke="#176b87" stroke-width="3" points="'+points+'"/><text x="30" y="290">'+html.escape(units["quantity"])+' over the measured horizon</text></svg>\n'
Path("outputs/accumulation-trace.svg").write_text(svg)
Path("outputs/integration-note.txt").write_text("Piecewise-linear rate integration\nHorizon: %s to %s seconds\nIntervals: %d\nSigned total: %s %s\nNo endpoint extrapolation; negative rates retained.\n"%(x[0],x[-1],max(0,len(x)-1),result["area"],units["quantity"]))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
