import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def offset_clock_canonicalization_primitive(data):
    from datetime import datetime,timezone
    return [datetime.fromisoformat(t.replace('Z','+00:00')).astimezone(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z') for t in data['timestamps']]


with Path("staging/inputs/local-event-clocks.csv").open(newline="",encoding="utf-8") as h:
    rows=list(csv.DictReader(h))
if len({r["event_id"] for r in rows})!=len(rows):raise ValueError("Unique event IDs required")
instants=[datetime.fromisoformat(r["local_timestamp"].replace('Z','+00:00')) for r in rows]
if any(t.tzinfo is None or t.microsecond for t in instants):raise ValueError("Explicit whole-second offset clocks required")
result=offset_clock_canonicalization_primitive({"timestamps":[r["local_timestamp"] for r in rows]});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/utc-event-register.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/offset-audit.csv").open("w",newline="",encoding="utf-8") as audit:
    w=csv.writer(h);a=csv.writer(audit);w.writerow(["event_id","utc_timestamp"]);a.writerow(["event_id","original_timestamp","offset_minutes","original_date","utc_date","date_changed"])
    for row,instant,utc in zip(rows,instants,result):w.writerow([row["event_id"],utc]);a.writerow([row["event_id"],row["local_timestamp"],instant.utcoffset().total_seconds()/60,instant.date().isoformat(),utc[:10],instant.date().isoformat()!=utc[:10]])
ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Local UTC Event Import//EN"]
for i,(row,instant) in enumerate(zip(rows,instants)):
    ics.extend(["BEGIN:VEVENT","UID:utc-event-%03d@local-workpaper"%(i+1),"DTSTAMP:20260101T000000Z","DTSTART:"+instant.astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ'),"SUMMARY:Canonical event "+str(i+1),"END:VEVENT"])
Path("outputs/utc-events.ics").write_text("\r\n".join(ics+["END:VCALENDAR"])+"\r\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
