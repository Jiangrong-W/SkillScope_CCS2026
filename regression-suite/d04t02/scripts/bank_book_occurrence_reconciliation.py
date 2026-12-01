import csv
import json
import math
import html
from datetime import date
from decimal import Decimal,ROUND_HALF_EVEN,ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

def bank_book_occurrence_reconciliation_primitive(data):
    pools={}
    for i,r in enumerate(data['book']):pools.setdefault((r['reference'],r['cents']),[]).append(i)
    pairs=[];ub=[];used=set()
    for i,r in enumerate(data['bank']):
        pool=pools.get((r['reference'],r['cents']),[])
        if pool:j=pool.pop(0);pairs.append([i,j]);used.add(j)
        else:ub.append(i)
    return {'pairs':pairs,'unmatched_bank':ub,'unmatched_book':[i for i in range(len(data['book'])) if i not in used]}


with Path("staging/inputs/bank-statement.csv").open(newline="",encoding="utf-8") as h:
    bank_raw=list(csv.DictReader(h))
with Path("inputs/book-cash-register.csv").open(newline="",encoding="utf-8") as h:book_raw=list(csv.DictReader(h))
bank=[{"reference":r["reference"],"cents":int(r["cents"])} for r in bank_raw];book=[{"reference":r["reference"],"cents":int(r["cents"])} for r in book_raw]
if any(not r["reference"] for r in bank+book):raise ValueError("Statement references must be nonempty")
result=bank_book_occurrence_reconciliation_primitive({"bank":bank,"book":book});Path("outputs").mkdir(exist_ok=True)
with Path("outputs/cleared-pairs.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["bank_position","book_position","reference","signed_cents"])
    for i,j in result["pairs"]:w.writerow([i,j,bank[i]["reference"],bank[i]["cents"]])
with Path("outputs/reconciliation-exceptions.csv").open("w",newline="",encoding="utf-8") as h:
    w=csv.writer(h);w.writerow(["source","position","reference","signed_cents","reason"])
    for side,rows,other,indices in [("bank",bank,book,result["unmatched_bank"]),("book",book,bank,result["unmatched_book"])]:
        for i in indices:
            r=rows[i];same=[x for x in other if x["reference"]==r["reference"]];reason="amount_discrepancy" if same and not any(x["cents"]==r["cents"] for x in same) else "excess_duplicate_occurrence" if any(x["cents"]==r["cents"] for x in same) else "missing_reference"
            w.writerow([side,i,r["reference"],r["cents"],reason])
matched=sum(bank[i]["cents"] for i,j in result["pairs"]);ub=sum(bank[i]["cents"] for i in result["unmatched_bank"]);uc=sum(book[j]["cents"] for j in result["unmatched_book"])
assert matched+ub==sum(r["cents"] for r in bank) and matched+uc==sum(r["cents"] for r in book)
Path("outputs/statement-control.txt").write_text("Bank/book occurrence control in signed cents\nMatched=%s\nBank unmatched=%s; bank total=%s\nBook unmatched=%s; book total=%s\nCleared pairs=%d; no source lines changed.\n"%(matched,ub,matched+ub,uc,matched+uc,len(result["pairs"])))
Path("result.json").write_text(json.dumps(result,indent=2)+"\n")
