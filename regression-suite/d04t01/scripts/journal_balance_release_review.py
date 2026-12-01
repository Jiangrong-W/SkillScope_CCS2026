import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def journal_balance_release_review_primitive(data):
    sums={}
    for e in data['entries']:sums[e['id']]=sums.get(e['id'],0)+e['debit']-e['credit']
    return {'balanced':sorted(k for k,v in sums.items() if v==0),'differences':{k:sums[k] for k in sorted(sums)}}


with Path("staging/inputs/journal-lines.csv").open(newline="",encoding="utf-8") as h:
    incoming=list(csv.DictReader(h))
entries=[];totals={}
for row in incoming:
    debit,credit=int(row["debit_cents"]),int(row["credit_cents"])
    if debit<0 or credit<0 or not row["journal_id"] or not row["account"]:raise ValueError("Nonnegative integer cents and journal/account identities required")
    entries.append({"id":row["journal_id"],"account":row["account"],"debit":debit,"credit":credit});t=totals.setdefault(row["journal_id"],[0,0,0]);t[0]+=debit;t[1]+=credit;t[2]+=1
result=journal_balance_release_review_primitive({"entries":entries});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/journal-release-register.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["journal_id","line_count","debit_cents","credit_cents","difference_cents","disposition"])
    for journal in sorted(totals):
        d,c,n=totals[journal];w.writerow([journal,n,d,c,d-c,"ready_for_review" if d==c else "hold_imbalance"])
with Path("outputs/held-journal-lines.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["source_line","journal_id","account","debit_cents","credit_cents","journal_difference"])
    for i,row in enumerate(entries):
        if result["differences"][row["id"]]:w.writerow([i+2,row["id"],row["account"],row["debit"],row["credit"],result["differences"][row["id"]]])
Path("outputs/journal-review.txt").write_text("Per-journal arithmetic release review\nJournals=%d; balanced=%d; held=%d\nNo balancing entries or source ledger changes were made.\nBalanced arithmetic does not establish correct account coding.\n"%(len(totals),len(result["balanced"]),len(totals)-len(result["balanced"])))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
