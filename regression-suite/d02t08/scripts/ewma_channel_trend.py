import csv
import json
import math
import html
from pathlib import Path

def ewma_channel_trend_primitive(data):
    out=[data['values'][0]];a=data['alpha']
    for x in data['values'][1:]:out.append(a*x+(1-a)*out[-1])
    return out


with Path("staging/inputs/ordered-channel.csv").open(encoding="utf-8",newline="") as h:
    rows=list(csv.DictReader(h))
values=[float(r["value"]) for r in rows];alpha=float(json.loads(Path("assets/trend-policy.json").read_text())["alpha"])
if not values or not 0<=alpha<=1 or any(not math.isfinite(v) for v in values) or any(int(r["sequence"])!=i for i,r in enumerate(rows)):raise ValueError("Ordered finite channel and alpha in [0,1] required")
result=ewma_channel_trend_primitive({"values":values,"alpha":alpha});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/state-updates.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["sequence","observation","previous_state","innovation","smoothed_state","update_kind"])
    for i,(x,state) in enumerate(zip(values,result)):
        previous=result[i-1] if i else x;w.writerow([i,x,previous,x-previous,state,"initialize_from_observation" if not i else "recursive_update"])
lo=min(values+result);span=max(values+result)-lo or 1;px=lambda i:40+620*i/max(1,len(values)-1);py=lambda v:250-210*(v-lo)/span
svg='<svg xmlns="http://www.w3.org/2000/svg" width="720" height="300"><title>Observed and EWMA channel</title>'
for trace,color,label in [(values,"#999999","observed"),(result,"#176b87","EWMA")]:svg+='<polyline fill="none" stroke="'+color+'" stroke-width="3" points="'+' '.join(str(px(i))+','+str(py(v)) for i,v in enumerate(trace))+'"/><text x="45" y="'+('278' if label=='observed' else '295')+'" fill="'+color+'">'+label+'</text>'
Path("outputs/channel-trend.svg").write_text(svg+'</svg>\n')
Path("outputs/trend-note.txt").write_text("EWMA alpha=%s; observations=%d\nInitialization: first observed value\nDisposition: %s\nNo anomaly threshold was applied.\n"%(alpha,len(values),"frozen_initial_state" if alpha==0 else "observation_passthrough" if alpha==1 else "recursive_smoothing"))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
