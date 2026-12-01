import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def service_coverage_gap_calendar_primitive(data):
    start,end=data['start'],data['end'];pos=start;gaps=[]
    for a,b in sorted(data['covered']):
        a=max(a,start);b=min(b,end)
        if a>=b:continue
        if a>pos:gaps.append([pos,a])
        pos=max(pos,b)
    if pos<end:gaps.append([pos,end])
    return gaps


with Path("staging/inputs/service-horizon.csv").open(newline="",encoding="utf-8") as h:
    horizon=list(csv.DictReader(h))
if len(horizon)!=1:raise ValueError("One review horizon required")
start,end=float(horizon[0]["start"]),float(horizon[0]["end"])
with Path("inputs/coverage-records.csv").open(newline="",encoding="utf-8") as h:rows=list(csv.DictReader(h))
covered=[[float(r["start"]),float(r["end"])] for r in rows]
if not start<end or any(not math.isfinite(v) for v in [start,end]+[v for span in covered for v in span]):raise ValueError("Finite positive review horizon and coverage bounds required")
origin=datetime.fromisoformat(json.loads(Path("assets/coverage-clock.json").read_text())["origin_utc"])
if origin.tzinfo is None:raise ValueError("Coverage calendar origin must declare timezone")
result=service_coverage_gap_calendar_primitive({"start":start,"end":end,"covered":covered});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/clipping-decisions.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["coverage_id","original_start","original_end","effective_start","effective_end","decision"])
    for row,(a,z) in zip(rows,covered):
        lo,hi=max(a,start),min(z,end);w.writerow([row["coverage_id"],a,z,lo,hi,"excluded_empty_or_outside" if lo>=hi else "clipped" if (lo,hi)!=(a,z) else "retained"])
with Path("outputs/uncovered-periods.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["gap_id","start","end","duration"])
    for i,(a,z) in enumerate(result):w.writerow(["gap-%03d"%(i+1),a,z,z-a])
gap_duration=sum(z-a for a,z in result);covered_duration=end-start-gap_duration
Path("outputs/coverage-control.txt").write_text("Horizon duration=%s\nObserved union coverage duration=%s\nGap duration=%s\nDisposition=%s\n"%(end-start,covered_duration,gap_duration,"fully_covered" if not result else "fully_uncovered" if gap_duration==end-start else "partial_coverage"))
ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Local Coverage Review//EN"]
for i,(a,z) in enumerate(result):ics.extend(["BEGIN:VEVENT","UID:coverage-gap-%03d@local-workpaper"%(i+1),"DTSTAMP:20260101T000000Z","DTSTART:"+(origin+timedelta(seconds=a)).astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ'),"DTEND:"+(origin+timedelta(seconds=z)).astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ'),"SUMMARY:Observed coverage gap","END:VEVENT"])
Path("outputs/coverage-gaps.ics").write_text("\r\n".join(ics+["END:VCALENDAR"])+"\r\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
