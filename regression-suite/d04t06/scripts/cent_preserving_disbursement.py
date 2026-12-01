import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def cent_preserving_disbursement_primitive(data):
    from fractions import Fraction
    weights=[Fraction(str(w)) for w in data['weights']];total=sum(weights);quotas=[data['total_cents']*w/total for w in weights];out=[q.numerator//q.denominator for q in quotas]
    order=sorted(range(len(out)),key=lambda i:(-(quotas[i]-out[i]),i))
    for i in order[:data['total_cents']-sum(out)]:out[i]+=1
    return out


with open('staging/inputs/recipient-weights.csv', newline='', encoding='utf-8') as h:
    recipients=list(csv.DictReader(h))
with Path("inputs/disbursement-budget.csv").open(newline="",encoding="utf-8") as h:budgets=list(csv.DictReader(h))
if len(budgets)!=1:raise ValueError("One disbursement budget required")
budget=int(budgets[0]["total_cents"]);weights=[Fraction(r["weight"]) for r in recipients]
if budget<0 or not weights or any(w<0 for w in weights) or sum(weights)<=0 or len({r["recipient_id"] for r in recipients})!=len(recipients):raise ValueError("Unique recipients, nonnegative budget/weights and positive total weight required")
result=cent_preserving_disbursement_primitive({"total_cents":budget,"weights":[str(w) for w in weights]});quotas=[budget*w/sum(weights) for w in weights];floors=[q.numerator//q.denominator for q in quotas];order=sorted(range(len(weights)),key=lambda i:(-(quotas[i]-floors[i]),i));rank={i:r for r,i in enumerate(order)}
if sum(result)!=budget:raise ValueError("Payout cents do not reconcile")
Path("outputs").mkdir(exist_ok=True)
with Path("outputs/recipient-payouts.csv").open("w",newline="",encoding="utf-8") as h,Path("outputs/remainder-proof.csv").open("w",newline="",encoding="utf-8") as proof:
    w=csv.writer(h);p=csv.writer(proof);w.writerow(["recipient_id","allocated_cents"]);p.writerow(["recipient_id","source_priority","quota_fraction","floor_cents","remainder_fraction","remainder_rank","extra_cent"])
    for i,(r,q,f,allocation) in enumerate(zip(recipients,quotas,floors,result)):w.writerow([r["recipient_id"],allocation]);p.writerow([r["recipient_id"],i,str(q),f,str(q-f),rank[i],allocation-f])
Path("outputs/disbursement-control.json").write_text(json.dumps({"requested_cents":budget,"allocated_cents":sum(result),"difference_cents":budget-sum(result),"floor_total":sum(floors),"remainder_awards":budget-sum(floors),"tie_break":"source_position"},indent=2)+"\n")
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
