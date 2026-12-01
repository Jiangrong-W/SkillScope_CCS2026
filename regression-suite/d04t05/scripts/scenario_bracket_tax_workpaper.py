import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def scenario_bracket_tax_workpaper_primitive(data):
    income=max(0,data['income']);lower=0;parts=[]
    for i,rate in enumerate(data['rates']):
        upper=data['thresholds'][i] if i<len(data['thresholds']) else income
        amount=max(0,min(income,upper)-lower);parts.append(amount*rate);lower=upper
    return {'tax':sum(parts),'contributions':parts}


with Path("staging/inputs/scenario-income.csv").open(newline="",encoding="utf-8") as h:
    requests=list(csv.DictReader(h))
with Path("assets/scenario-brackets.csv").open(newline="",encoding="utf-8") as h:brackets=list(csv.DictReader(h))
if len(requests)!=1 or not brackets or brackets[-1]["upper_bound"]!="" or any(r["upper_bound"]=="" for r in brackets[:-1]):raise ValueError("One income and a final open bracket required")
income=float(requests[0]["income"]);thresholds=[float(r["upper_bound"]) for r in brackets[:-1]];rates=[float(r["rate"]) for r in brackets]
if any(not math.isfinite(v) for v in [income]+thresholds+rates) or any(r<0 for r in rates) or any(t<0 for t in thresholds) or any(b<=a for a,b in zip(thresholds,thresholds[1:])):raise ValueError("Finite scenario with ascending thresholds and nonnegative rates required")
result=scenario_bracket_tax_workpaper_primitive({"income":income,"thresholds":thresholds,"rates":rates});base=max(0,income);Path("outputs").mkdir(exist_ok=True);lower=0;reached_rate=0
with Path("outputs/bracket-walk.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["bracket","lower_bound","upper_bound","rate","covered_base","tax_contribution","state"])
    for i,(rate,part) in enumerate(zip(rates,result["contributions"])):
        upper=thresholds[i] if i<len(thresholds) else base;covered=max(0,min(base,upper)-lower)
        if covered:reached_rate=rate
        w.writerow([i,lower,thresholds[i] if i<len(thresholds) else "open",rate,covered,part,"reached" if covered else "unused"]);lower=upper
Path("outputs/scenario-tax-note.txt").write_text("Supplied bracket scenario\nIncome=%s; taxable base=%s\nTax=%s; reached marginal rate=%s; effective rate=%s\nNo statutory schedule or additional allowance was inferred.\n"%(income,base,result["tax"],reached_rate,result["tax"]/base if base else "undefined_zero_base"))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
