import csv
import json
import math
import re
from pathlib import Path

def within_group_rank_review_core(data):
    groups={}
    for r in data['rows']:groups.setdefault(r['group'],set()).add(r['value'])
    ranks={g:{v:i+1 for i,v in enumerate(sorted(vals,reverse=data['descending']))} for g,vals in groups.items()}
    return [dict(r,dense_rank=ranks[r['group']][r['value']]) for r in data['rows']]


with Path("staging/inputs/score-register.ndjson").open(encoding="utf-8") as h:
    rows=[json.loads(line) for line in h if line.strip()]
policy=json.loads(Path("assets/rank-policy.json").read_text())
if not isinstance(policy["descending"],bool) or any(not isinstance(r["value"],(int,float)) or not math.isfinite(r["value"]) for r in rows):raise ValueError("Finite scores and Boolean rank direction required")
result=within_group_rank_review_core({"rows":rows,"descending":policy["descending"]});Path("outputs").mkdir(exist_ok=True)
Path("outputs/ranked-register.ndjson").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in result))
levels={}
for r in result:levels.setdefault((r["group"],r["dense_rank"],r["value"]),[]).append(r)
with Path("outputs/score-levels.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["group","dense_rank","score","member_count"])
    for (group,rank,score),members in sorted(levels.items()):w.writerow([group,rank,score,len(members)])
with Path("outputs/tie-review.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["group","dense_rank","score","source_row_numbers","decision"])
    for (group,rank,score),members in sorted(levels.items()):
        if len(members)>1:w.writerow([group,rank,score,";".join(str(i+1) for i,r in enumerate(result) if r["group"]==group and r["value"]==score),"shared_rank_no_tiebreak"])
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
