import csv
import json
import math
import html
from pathlib import Path

def calibration_line_review_primitive(data):
    x,y=data['x'],data['y'];mx=sum(x)/len(x);my=sum(y)/len(y)
    slope=sum((a-mx)*(b-my) for a,b in zip(x,y))/sum((a-mx)**2 for a in x)
    intercept=my-slope*mx;sse=sum((b-intercept-slope*a)**2 for a,b in zip(x,y))
    return {'slope':slope,'intercept':intercept,'sse':sse}


with Path("staging/inputs/calibration-pairs.csv").open(encoding="utf-8",newline="") as h:
    rows=list(csv.DictReader(h))
x=[float(r["reference_value"]) for r in rows];y=[float(r["observed_value"]) for r in rows]
units=json.loads(Path("assets/calibration-units.json").read_text())
if len(x)<2 or len(set(x))<2 or any(not math.isfinite(v) for v in x+y):raise ValueError("At least two finite pairs with nonconstant references required")
result=calibration_line_review_primitive({"x":x,"y":y});fitted=[result["intercept"]+result["slope"]*v for v in x];Path("outputs").mkdir(exist_ok=True)
with Path("outputs/calibration-coefficients.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["slope","intercept","sum_squared_residuals","pair_count","reference_unit","observed_unit"]);w.writerow([result["slope"],result["intercept"],result["sse"],len(x),units["reference"],units["observed"]])
with Path("outputs/calibration-residuals.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["pair_number","reference","observed","fitted","residual"])
    for i,(a,v,p) in enumerate(zip(x,y,fitted)):w.writerow([i,a,v,p,v-p])
x0,xspan=min(x),max(x)-min(x);ys=y+fitted;y0,yspan=min(ys),max(ys)-min(ys) or 1
px=lambda a:50+620*(a-x0)/xspan;py=lambda a:280-230*(a-y0)/yspan
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="330"><title>Calibration fit and paired observations</title><rect width="720" height="330" fill="white"/>']
svg.append('<line x1="'+str(px(min(x)))+'" y1="'+str(py(result["intercept"]+result["slope"]*min(x)))+'" x2="'+str(px(max(x)))+'" y2="'+str(py(result["intercept"]+result["slope"]*max(x)))+'" stroke="#176b87" stroke-width="2"/>')
for a,v in zip(x,y):svg.append('<circle cx="'+str(px(a))+'" cy="'+str(py(v))+'" r="5" fill="#c7522a"/>')
svg.append('<text x="40" y="315">Reference '+html.escape(units["reference"])+'; observed '+html.escape(units["observed"])+'. SSE='+str(result["sse"])+'</text></svg>')
Path("outputs/calibration-chart.svg").write_text("\n".join(svg)+"\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
