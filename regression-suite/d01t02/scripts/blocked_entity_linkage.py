import csv
import json
import math
import re
from pathlib import Path



with Path("staging/inputs/contact-register.csv").open(encoding="utf-8", newline="") as handle:
    rows = list(csv.DictReader(handle))
policy = json.loads(Path("assets/linkage-policy.json").read_text())
threshold = float(policy["minimum_jaccard"])
if not 0 <= threshold <= 1 or len({r["id"] for r in rows}) != len(rows):
    raise ValueError("Distinct contact identities and threshold in [0,1] are required")
def grams(name):
    name = re.sub(r"\s+", " ", name.lower()).strip()
    return {("  " + name + "  ")[i:i+3] for i in range(len(name)+2)} if name else set()
evidence=[]; parent=list(range(len(rows)))
def root(i):
    while parent[i]!=i:
        parent[i]=parent[parent[i]]; i=parent[i]
    return i
for i,a in enumerate(rows):
    for j,b in enumerate(rows[:i]):
        if a["postcode"] != b["postcode"]: continue
        ga,gb=grams(a["name"]),grams(b["name"])
        score=len(ga&gb)/len(ga|gb) if ga|gb else 1.0
        linked=(not ga)==(not gb) and score>=threshold
        evidence.append([b["id"],a["id"],a["postcode"],score,"link" if linked else "separate","blank_identity_hold" if not ga and not gb else "named_pair"])
        if linked: parent[root(i)]=root(j)
groups={}
for i,row in enumerate(rows): groups.setdefault(root(i),[]).append(row["id"])
result=sorted(sorted(g) for g in groups.values())
Path("outputs").mkdir(exist_ok=True)
with Path("outputs/link-evidence.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["left_id","right_id","postcode","jaccard","decision","review_reason"]);w.writerows(evidence)
byid={r["id"]:r for r in rows}; review=[]
with Path("outputs/entity-groups.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["group_id","member_id","original_name","postcode","review_state"])
    for i,group in enumerate(result):
        hold=any(not grams(byid[n]["name"]) for n in group)
        state="blank_identity_hold" if hold else "linked_review" if len(group)>1 else "independent"
        review.append("Group E%03d: %s; members %s"%(i+1,state,", ".join(group)))
        for n in group:w.writerow(["E%03d"%(i+1),n,byid[n]["name"],byid[n]["postcode"],state])
Path("outputs/merge-review.txt").write_text("Entity review proposals; no contacts were merged.\n"+"\n".join(review)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
