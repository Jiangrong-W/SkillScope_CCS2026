import csv
import json
import math
import html
from pathlib import Path

def logit_probability_handoff_primitive(data):
    import math
    m=max(data['logits']);exps=[math.exp(x-m) for x in data['logits']];s=sum(exps);return [e/s for e in exps]


with Path("staging/inputs/candidate-logits.csv").open(encoding="utf-8",newline="") as h:
    rows=list(csv.DictReader(h))
logits=[float(r["logit"]) for r in rows]
if not logits or any(not math.isfinite(v) for v in logits) or len({r["candidate_id"] for r in rows})!=len(rows):raise ValueError("Unique candidates with finite nonempty logits required")
result=logit_probability_handoff_primitive({"logits":logits});shift=max(logits);denominator=sum(math.exp(v-shift) for v in logits)
if not math.isclose(sum(result),1,abs_tol=1e-12):raise ValueError("Probability normalization failed")
Path("outputs").mkdir(exist_ok=True)
with Path("outputs/candidate-probabilities.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["candidate_id","logit","shifted_weight","probability"])
    for r,v,p in zip(rows,logits,result):w.writerow([r["candidate_id"],v,math.exp(v-shift),p])
audit={"candidate_count":len(rows),"subtracted_maximum":shift,"log_partition":shift+math.log(denominator),"probability_sum":sum(result),"equal_maximum_candidates":[r["candidate_id"] for r,v in zip(rows,logits) if v==shift]}
Path("outputs/normalization-audit.json").write_text(json.dumps(audit,indent=2)+"\n")
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="'+str(50+40*len(rows))+'"><title>Normalized candidate probabilities</title>']
for i,(row,p) in enumerate(zip(rows,result)):
    y=30+40*i;svg.append('<text x="10" y="'+str(y+16)+'">'+html.escape(row["candidate_id"])+'</text><rect x="180" y="'+str(y)+'" width="'+str(540*p)+'" height="22" fill="#176b87"/><text x="730" y="'+str(y+16)+'">'+format(p,'.4f')+'</text>')
Path("outputs/probability-bars.svg").write_text("\n".join(svg)+"</svg>\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
