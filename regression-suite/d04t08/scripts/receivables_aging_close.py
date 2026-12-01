import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def receivables_aging_close_primitive(data):
    from datetime import date
    paid={}
    for p in data['payments']:paid[p['id']]=paid.get(p['id'],0)+p['cents']
    buckets={'not_due':0,'1_30':0,'31_60':0,'61_plus':0};out=[];today=date.fromisoformat(data['as_of'])
    for i in data['invoices']:
        balance=i['cents']-paid.get(i['id'],0)
        if balance<=0:continue
        days=(today-date.fromisoformat(i['due'])).days;b='not_due' if days<=0 else '1_30' if days<=30 else '31_60' if days<=60 else '61_plus'
        buckets[b]+=balance;out.append({'id':i['id'],'balance':balance,'days_overdue':days,'bucket':b})
    return {'outstanding':out,'buckets':buckets}


with Path("staging/inputs/invoice-register.csv").open(newline="",encoding="utf-8") as h:
    invoice_raw=list(csv.DictReader(h))
with Path("inputs/payment-register.csv").open(newline="",encoding="utf-8") as h:payment_raw=list(csv.DictReader(h))
with Path("assets/aging-date.csv").open(newline="",encoding="utf-8") as h:dates=list(csv.DictReader(h))
if len(dates)!=1:raise ValueError("One aging review date required")
as_of=dates[0]["as_of"];date.fromisoformat(as_of);invoices=[{"id":r["id"],"due":r["due"],"cents":int(r["cents"])} for r in invoice_raw];payments=[{"id":r["id"],"cents":int(r["cents"])} for r in payment_raw]
if len({i["id"] for i in invoices})!=len(invoices) or any(i["cents"]<0 for i in invoices+payments):raise ValueError("Unique invoices and nonnegative cent amounts required")
for i in invoices:date.fromisoformat(i["due"])
paid={}
for p in payments:paid[p["id"]]=paid.get(p["id"],0)+p["cents"]
result=receivables_aging_close_primitive({"as_of":as_of,"invoices":invoices,"payments":payments});Path("outputs").mkdir(exist_ok=True);exceptions=[]
with Path("outputs/invoice-balances.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["invoice_id","due","invoice_cents","paid_cents","remaining_cents","disposition"])
    for i in invoices:
        balance=i["cents"]-paid.get(i["id"],0);state="open" if balance>0 else "paid" if not balance else "credit_balance"
        w.writerow([i["id"],i["due"],i["cents"],paid.get(i["id"],0),balance,state])
        if balance<0:exceptions.append([i["id"],-balance,"invoice_overpayment"])
for key,total in paid.items():
    if key not in {i["id"] for i in invoices}:exceptions.append([key,total,"unknown_invoice_payment"])
with Path("outputs/aged-receivables.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["invoice_id","remaining_cents","days_overdue","bucket"])
    for r in result["outstanding"]:w.writerow([r["id"],r["balance"],r["days_overdue"],r["bucket"]])
with Path("outputs/aging-buckets.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["bucket","receivable_cents"]);w.writerows(result["buckets"].items())
with Path("outputs/payment-exceptions.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["invoice_id","exception_cents","reason"]);w.writerows(exceptions)
if sum(result["buckets"].values())!=sum(r["balance"] for r in result["outstanding"]):raise ValueError("Aging bands do not reconcile")
rows=''.join('<tr><td>'+html.escape(key)+'</td><td>'+str(total)+'</td></tr>' for key,total in result["buckets"].items())
Path("outputs/aging-close.html").write_text('<!doctype html><meta charset="utf-8"><title>Receivables aging close</title><h1>Receivables as of '+as_of+'</h1><p>Positive open invoices: '+str(len(result["outstanding"]))+'; payment exceptions: '+str(len(exceptions))+'</p><table><tr><th>Band</th><th>Remaining cents</th></tr>'+rows+'</table><p>Credit balances and unknown-invoice payments are preserved in payment-exceptions.csv, not netted into receivable bands.</p>\n')
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
