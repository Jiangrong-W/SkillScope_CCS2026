import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def event_window_allocation_primitive(data):
    return [{'id':p['id'],'interval_ids':sorted(i['id'] for i in data['intervals'] if i['start']<=p['time']<i['end'])} for p in data['points']]


with Path("staging/inputs/observed-events.ndjson").open(encoding="utf-8") as h:
    points=[json.loads(line) for line in h if line.strip()]
with Path("inputs/window-register.csv").open(newline="",encoding="utf-8") as h:raw=list(csv.DictReader(h))
intervals=[{"id":r["id"],"start":float(r["start"]),"end":float(r["end"])} for r in raw]
if len({r["id"] for r in intervals})!=len(intervals) or any(not math.isfinite(v) for r in intervals for v in [r["start"],r["end"]]) or any(not isinstance(p["time"],(int,float)) or not math.isfinite(p["time"]) for p in points):raise ValueError("Unique window IDs and finite event/span coordinates required")
result=event_window_allocation_primitive({"points":points,"intervals":intervals});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/event-window-register.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["source_position","event_id","time","window_ids","disposition"])
    for i,(p,r) in enumerate(zip(points,result)):w.writerow([i,json.dumps(p["id"]),p["time"],json.dumps(r["interval_ids"]),"unassigned" if not r["interval_ids"] else "overlap_review" if len(r["interval_ids"])>1 else "single_window"])
Path("outputs/unassigned-events.ndjson").write_text("".join(json.dumps(p)+"\n" for p,r in zip(points,result) if not r["interval_ids"]))
with Path("outputs/window-load.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["window_id","start","end","event_memberships","span_state"])
    for span in intervals:w.writerow([span["id"],span["start"],span["end"],sum(span["id"] in r["interval_ids"] for r in result),"positive" if span["start"]<span["end"] else "empty_or_reversed"])
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
