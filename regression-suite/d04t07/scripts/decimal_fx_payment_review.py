import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def decimal_fx_payment_review_primitive(data):
    from decimal import Decimal,ROUND_HALF_EVEN
    rate=Decimal(data['rate']);return [format((Decimal(x)*rate).quantize(Decimal('.01'),rounding=ROUND_HALF_EVEN),'.2f') for x in data['amounts']]


with open('staging/inputs/payment-amounts.csv', newline='', encoding='utf-8') as h:
    payments=list(csv.DictReader(h))
with Path("assets/fx-rate-sheet.csv").open(newline="",encoding="utf-8") as h:rates=list(csv.DictReader(h))
if len(rates)!=1:raise ValueError("Exactly one supplied FX rate required")
rate=Decimal(rates[0]["rate"]);amounts=[Decimal(r["source_amount"]) for r in payments]
if not rate.is_finite() or rate<=0 or any(not a.is_finite() for a in amounts) or len({r["payment_id"] for r in payments})!=len(payments):raise ValueError("Unique payments with finite decimal amounts and positive finite rate required")
result=decimal_fx_payment_review_primitive({"amounts":[r["source_amount"] for r in payments],"rate":rates[0]["rate"]});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/converted-payments.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/rounding-audit.csv").open("w",newline="",encoding="utf-8") as audit:
    w=csv.writer(h);a=csv.writer(audit);w.writerow(["payment_id","source_amount","target_amount","target_currency"]);a.writerow(["payment_id","exact_product","rounded_amount","rounding_adjustment","halfway_cent","policy"])
    for row,amount,converted in zip(payments,amounts,result):
        product=amount*rate;adjustment=Decimal(converted)-product;tie=abs((product*100)%1)==Decimal('.5')
        w.writerow([row["payment_id"],row["source_amount"],converted,rates[0]["target_currency"]]);a.writerow([row["payment_id"],str(product),converted,str(adjustment),tie,"ROUND_HALF_EVEN"])
Path("outputs/rate-handoff.txt").write_text("Supplied decimal FX rate: "+rates[0]["rate"]+" "+rates[0]["target_currency"]+" per "+rates[0]["source_currency"]+"\nRounded individually to cents, half-even; reversals retained. No rate retrieval or payment execution.\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
