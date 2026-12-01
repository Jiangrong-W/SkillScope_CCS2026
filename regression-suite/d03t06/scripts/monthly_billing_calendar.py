import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def monthly_billing_calendar_primitive(data):
    import calendar
    from datetime import date
    out=[]
    for i in range(data['count']):
        n=data['year']*12+data['month']-1+i;y,m=divmod(n,12);m+=1
        out.append(date(y,m,min(data['day'],calendar.monthrange(y,m)[1])).isoformat())
    return out


with open('staging/inputs/billing-cycle.csv', newline='', encoding='utf-8') as h:
    rows=list(csv.DictReader(h))
if len(rows)!=1:raise ValueError("Exactly one billing-cycle request required")
request={k:int(rows[0][k]) for k in ["year","month","day","count"]};policy=json.loads(Path("assets/billing-policy.json").read_text())
if policy["short_month"]!="clamp_original_requested_day" or not 1<=request["month"]<=12 or not 1<=request["day"]<=31 or not 0<=request["count"]<=1200:raise ValueError("Bounded monthly cycle with requested day 1–31 required")
result=monthly_billing_calendar_primitive(request);Path("outputs").mkdir(exist_ok=True)
with Path("outputs/billing-due-register.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["cycle_number","due_date","requested_day","month_days","actual_day","decision"])
    for i,date in enumerate(result):
        t=datetime.fromisoformat(date);length=calendar.monthrange(t.year,t.month)[1]
        w.writerow([i,date,request["day"],length,t.day,"month_end_clamp" if t.day!=request["day"] else "requested_day"])
ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Local Billing Calendar//EN"]
for i,date in enumerate(result):ics.extend(["BEGIN:VEVENT","UID:billing-cycle-%04d@local-workpaper"%(i+1),"DTSTAMP:20260101T000000Z","DTSTART;VALUE=DATE:"+date.replace('-',''),"SUMMARY:Billing due date","END:VEVENT"])
Path("outputs/billing-calendar.ics").write_text("\r\n".join(ics+["END:VCALENDAR"])+"\r\n");Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
