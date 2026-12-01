import csv
import json
import math
import calendar
from datetime import datetime,timedelta,timezone
from pathlib import Path

def working_time_service_deadline_primitive(data):
    from datetime import datetime,timedelta
    now=datetime.fromisoformat(data['start']);remaining=data['minutes'];op,cl=data['open_hour'],data['close_hour']
    while True:
        if now.weekday()>=5 or now.hour>=cl:
            now=(now+timedelta(days=1)).replace(hour=op,minute=0,second=0,microsecond=0);continue
        if now.hour<op:now=now.replace(hour=op,minute=0,second=0,microsecond=0)
        closing=now.replace(hour=cl,minute=0,second=0,microsecond=0);available=(closing-now).total_seconds()/60
        if remaining<=available:now+=timedelta(minutes=remaining);break
        remaining-=available;now=(now+timedelta(days=1)).replace(hour=op,minute=0,second=0,microsecond=0)
    return now.isoformat(timespec='minutes')


with Path("staging/inputs/service-request.csv").open(newline="",encoding="utf-8") as h:
    rows=list(csv.DictReader(h))
if len(rows)!=1:raise ValueError("Exactly one service request required")
r=rows[0];request={"start":r["start"],"minutes":int(r["minutes"]),"open_hour":int(r["open_hour"]),"close_hour":int(r["close_hour"])}
now=datetime.fromisoformat(request["start"]);op,cl=request["open_hour"],request["close_hour"];remaining=request["minutes"]
if now.tzinfo is not None or now.second or now.microsecond or remaining<0 or not 0<=op<cl<=23:raise ValueError("Naive minute clock, nonnegative effort and bounded opening hours required")
result=working_time_service_deadline_primitive(request);work=[];skipped=[]
while True:
    if now.weekday()>=5 or now.hour>=cl:
        next_day=(now+timedelta(days=1)).replace(hour=op,minute=0,second=0,microsecond=0);skipped.append([now.isoformat(timespec='minutes'),next_day.isoformat(timespec='minutes'),"weekend" if now.weekday()>=5 else "after_closing"]);now=next_day;continue
    if now.hour<op:
        opening=now.replace(hour=op,minute=0);skipped.append([now.isoformat(timespec='minutes'),opening.isoformat(timespec='minutes'),"before_opening"]);now=opening
    closing=now.replace(hour=cl,minute=0);available=int((closing-now).total_seconds()/60);consumed=min(remaining,available);finish=now+timedelta(minutes=consumed)
    work.append([now.isoformat(timespec='minutes'),finish.isoformat(timespec='minutes'),consumed]);remaining-=consumed
    if not remaining:now=finish;break
    next_open=(now+timedelta(days=1)).replace(hour=op,minute=0)
    skipped.append([closing.isoformat(timespec='minutes'),next_open.isoformat(timespec='minutes'),"overnight_closed"])
    now=next_open
if now.isoformat(timespec='minutes')!=result or sum(row[2] for row in work)!=request["minutes"]:raise ValueError("Working-minute ledger did not reconcile")
Path("outputs").mkdir(exist_ok=True)
for file,header,records in [("outputs/work-consumption.csv",["work_start","work_end","minutes"],work),("outputs/closed-periods.csv",["from_clock","next_clock","reason"],skipped)]:
    with Path(file).open("w",newline="",encoding="utf-8") as h:w=csv.writer(h);w.writerow(header);w.writerows(records)
Path("outputs/deadline-handoff.txt").write_text("Local-clock deadline: "+result+"\nRequested working minutes: "+str(request["minutes"])+"\nOpening window: "+str(op)+":00–"+str(cl)+":00 Monday–Friday\nTimezone and holidays are outside this request.\n")
Path("result.json").write_text(json.dumps(result)+"\n")
