import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def availability_calendar_consolidation_primitive(data):
    out=[]
    for a,b in sorted(data['intervals']):
        if a>=b:continue
        if out and a<=out[-1][1]:out[-1][1]=max(out[-1][1],b)
        else:out.append([a,b])
    return out


with Path("staging/inputs/availability-windows.csv").open(newline="",encoding="utf-8") as h:
    rows=list(csv.DictReader(h))
spans=[[float(r["start_seconds"]),float(r["end_seconds"])] for r in rows]
if any(not math.isfinite(v) for span in spans for v in span):raise ValueError("Finite span bounds required")
clock=json.loads(Path("assets/window-clock.json").read_text());origin=datetime.fromisoformat(clock["origin_utc"])
if origin.tzinfo is None:raise ValueError("Calendar origin needs explicit timezone")
result=availability_calendar_consolidation_primitive({"intervals":spans});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/consolidated-windows.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["calendar_window","start_seconds","end_seconds","duration_seconds"])
    for i,(a,z) in enumerate(result):w.writerow(["W%03d"%(i+1),a,z,z-a])
with Path("outputs/span-decisions.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["source_window","start_seconds","end_seconds","calendar_window","decision"])
    for row,(a,z) in zip(rows,spans):
        owner=next(("W%03d"%(i+1) for i,(lo,hi) in enumerate(result) if lo<=a<z<=hi),"")
        w.writerow([row["window_id"],a,z,owner,"discard_empty" if a==z else "discard_reversed" if a>z else "retained_in_union"])
ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Local Availability Workpaper//EN"]
for i,(a,z) in enumerate(result):
    start=(origin+timedelta(seconds=a)).astimezone(timezone.utc);end=(origin+timedelta(seconds=z)).astimezone(timezone.utc)
    ics.extend(["BEGIN:VEVENT","UID:availability-%03d@local-workpaper"%(i+1),"DTSTAMP:20260101T000000Z","DTSTART:"+start.strftime('%Y%m%dT%H%M%SZ'),"DTEND:"+end.strftime('%Y%m%dT%H%M%SZ'),"SUMMARY:Consolidated availability","END:VEVENT"])
Path("outputs/availability.ics").write_text("\r\n".join(ics+["END:VCALENDAR"])+"\r\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
