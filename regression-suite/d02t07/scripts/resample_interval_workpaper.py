import csv
import json
import math
import html
from pathlib import Path

def resample_interval_workpaper_primitive(data):
    means=[sum(data['values'][i] for i in indexes)/len(indexes) for indexes in data['resamples']];ordered=sorted(means)
    def quant(p):
        h=(len(ordered)-1)*p;i=int(h);j=min(i+1,len(ordered)-1);return ordered[i]+(h-i)*(ordered[j]-ordered[i])
    a=data['alpha']/2
    return {'bootstrap_means':means,'lower':quant(a),'upper':quant(1-a)}


with open('staging/inputs/study-values.csv', encoding='utf-8', newline='') as h:
    rows=list(csv.DictReader(h))
values=[float(r["value"]) for r in rows];alpha=float(json.loads(Path("assets/interval-policy.json").read_text())["alpha"])
with Path("assets/resample-plan.csv").open(encoding="utf-8",newline="") as h:draws=list(csv.DictReader(h))
resamples=[[int(i) for i in d["indices"].split(";") if i!=""] for d in draws]
if not values or not draws or not 0<alpha<1 or any(not math.isfinite(v) for v in values) or any(not d or any(i<0 or i>=len(values) for i in d) for d in resamples):raise ValueError("Finite study values and nonempty in-range resampling design required")
result=resample_interval_workpaper_primitive({"values":values,"resamples":resamples,"alpha":alpha});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/draw-means.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/draw-lineage.csv").open("w",newline="",encoding="utf-8") as lineage:
    w=csv.writer(h);a=csv.writer(lineage);w.writerow(["draw_id","draw_size","mean"]);a.writerow(["draw_id","draw_position","observation","value"])
    for draw,indexes,mean in zip(draws,resamples,result["bootstrap_means"]):
        w.writerow([draw["draw_id"],len(indexes),mean])
        for position,i in enumerate(indexes):a.writerow([draw["draw_id"],position,rows[i]["observation"],values[i]])
ordered=sorted(enumerate(result["bootstrap_means"]),key=lambda x:(x[1],x[0]))
with Path("outputs/ordered-draws.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["order_index","draw_id","mean"])
    for rank,(i,mean) in enumerate(ordered):w.writerow([rank,draws[i]["draw_id"],mean])
Path("outputs/interval-note.txt").write_text("Declared draw distribution percentile interval\nalpha=%s; draws=%d; draw sizes=%s\nLower=%s; upper=%s\nDisposition=%s\nCoverage was not empirically assessed by this replay.\n"%(alpha,len(draws),sorted({len(d) for d in resamples}),result["lower"],result["upper"],"degenerate" if result["lower"]==result["upper"] else "finite_width"))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
