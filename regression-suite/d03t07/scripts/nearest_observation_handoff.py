import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def nearest_observation_handoff_primitive(data):
    obs=data['observations'];out=[]
    for q in data['queries']:
        if not obs:out.append(None);continue
        i=min(range(len(obs)),key=lambda i:(abs(q-obs[i]['time']),obs[i]['time'],i))
        out.append(obs[i]['value'] if abs(q-obs[i]['time'])<=data['tolerance'] else None)
    return out


with open('staging/inputs/requested-times.csv', newline='', encoding='utf-8') as h:
    requests=list(csv.DictReader(h))
queries=[float(r["time"]) for r in requests];obs=[json.loads(line) for line in Path("inputs/observations.ndjson").read_text().splitlines() if line.strip()];tolerance=float(json.loads(Path("assets/match-tolerance.json").read_text())["seconds"])
if tolerance<0 or any(not math.isfinite(v) for v in queries+[tolerance]) or any(not isinstance(o["time"],(int,float)) or not math.isfinite(o["time"]) for o in obs):raise ValueError("Finite times and nonnegative tolerance required")
result=nearest_observation_handoff_primitive({"queries":queries,"observations":obs,"tolerance":tolerance});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/time-match-register.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/match-provenance.csv").open("w",newline="",encoding="utf-8") as provenance,Path("outputs/unmatched-requests.csv").open("w",newline="",encoding="utf-8") as unmatched:
    w=csv.writer(h);p=csv.writer(provenance);u=csv.writer(unmatched);w.writerow(["request_id","query_time","matched_value","status"]);p.writerow(["request_id","observation_position","observation_time","absolute_delta","equal_distance_candidates","decision"]);u.writerow(["request_id","query_time","reason"])
    for r,q,value in zip(requests,queries,result):
        index=min(range(len(obs)),key=lambda i:(abs(q-obs[i]["time"]),obs[i]["time"],i)) if obs else None
        delta=abs(q-obs[index]["time"]) if index is not None else None;matched=index is not None and delta<=tolerance
        w.writerow([r["request_id"],q,json.dumps(value),"matched" if matched else "unmatched"])
        p.writerow([r["request_id"],index if matched else "",obs[index]["time"] if matched else "",delta if delta is not None else "",sum(abs(q-o["time"])==delta for o in obs) if obs else 0,"nearest_then_earlier_then_source_position" if matched else "no_observations" if not obs else "outside_tolerance"])
        if not matched:u.writerow([r["request_id"],q,"no_observations" if not obs else "outside_tolerance"])
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
