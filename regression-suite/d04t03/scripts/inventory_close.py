import argparse
import csv
import hashlib
import html
import json
from pathlib import Path


def ledger():
    with Path("staging/inputs/warehouse-movements.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    policy = json.loads(Path("assets/valuation-policy.json").read_text(encoding="utf-8"))
    if policy["method"] != "FIFO" or policy["shortage_action"] != "hold_before_posting":
        raise ValueError("This close supports FIFO with a pre-posting shortage hold only")
    seen = set()
    for index, row in enumerate(rows):
        if int(row["posting_number"]) != index or not row["movement_id"] or row["movement_id"] in seen:
            raise ValueError("Posting order and unique movement identities are required")
        seen.add(row["movement_id"])
        if row["movement_type"] not in {"buy", "sell"} or int(row["quantity"]) < 0:
            raise ValueError("Only nonnegative receipt and issue quantities are allowed")
        if row["movement_type"] == "buy" and int(row["unit_cents"]) < 0:
            raise ValueError("Receipt costs must be nonnegative integer cents")
    digest = hashlib.sha256(Path("staging/inputs/warehouse-movements.csv").read_bytes() + b"\0" + Path("assets/valuation-policy.json").read_bytes()).hexdigest()
    return rows, policy, digest


def csv_output(path, fields, rows):
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields); writer.writeheader(); writer.writerows(rows)


def post():
    rows, policy, digest = ledger()
    Path("outputs").mkdir(exist_ok=True)
    lots, sales, drawdowns, exceptions = [], [], [], []
    received_cost = 0
    result = None
    for index, row in enumerate(rows):
        quantity = int(row["quantity"])
        if row["movement_type"] == "buy":
            cost = int(row["unit_cents"])
            lots.append({"receipt_id": row["movement_id"], "posting_number": index, "quantity": quantity, "unit_cents": cost})
            received_cost += quantity * cost
            continue
        available = sum(lot["quantity"] for lot in lots)
        if quantity > available:
            exceptions.append({"movement_id": row["movement_id"], "posting_number": index, "requested_quantity": quantity, "available_quantity": available, "exception": "insufficient_inventory"})
            result = {"error": "insufficient_inventory", "sale_index": index}
            break
        remaining, cost = quantity, 0
        for lot in lots:
            taken = min(remaining, lot["quantity"])
            if taken:
                value = taken * lot["unit_cents"]
                drawdowns.append({"sale_id": row["movement_id"], "receipt_id": lot["receipt_id"], "quantity": taken, "unit_cents": lot["unit_cents"], "cost_cents": value})
                lot["quantity"] -= taken; remaining -= taken; cost += value
            if not remaining:
                break
        sales.append({"sale_id": row["movement_id"], "posting_number": index, "quantity": quantity, "cost_cents": cost})
    ending = [dict(lot, value_cents=lot["quantity"] * lot["unit_cents"]) for lot in lots if lot["quantity"]]
    if result is None:
        result = {"sale_costs": [sale["cost_cents"] for sale in sales], "remaining_lots": [{"quantity": lot["quantity"], "unit_cents": lot["unit_cents"]} for lot in ending]}
    state = {"status": "held" if exceptions else "complete", "currency": policy["currency"], "source_sha256": digest,
             "receipt_cost_cents": received_cost, "posted_issue_cost_cents": sum(s["cost_cents"] for s in sales),
             "ending_value_cents": sum(l["value_cents"] for l in ending), "ending_quantity": sum(l["quantity"] for l in ending),
             "posted_sales": len(sales), "pending_from_posting": exceptions[0]["posting_number"] if exceptions else None}
    csv_output("outputs/sale-costs.csv", ["sale_id", "posting_number", "quantity", "cost_cents"], sales)
    csv_output("outputs/lot-drawdowns.csv", ["sale_id", "receipt_id", "quantity", "unit_cents", "cost_cents"], drawdowns)
    csv_output("outputs/ending-stock.csv", ["receipt_id", "posting_number", "quantity", "unit_cents", "value_cents"], ending)
    csv_output("outputs/exceptions.csv", ["movement_id", "posting_number", "requested_quantity", "available_quantity", "exception"], exceptions)
    Path("outputs/posting-state.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    Path("result.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": state["status"], "posted_sales": len(sales), "exception_count": len(exceptions)}))


def close():
    _, policy, digest = ledger()
    state = json.loads(Path("outputs/posting-state.json").read_text(encoding="utf-8"))
    if state["source_sha256"] != digest:
        raise ValueError("Ledger changed: repost before closing")
    difference = state["receipt_cost_cents"] - state["posted_issue_cost_cents"] - state["ending_value_cents"]
    if difference:
        raise ValueError("FIFO valuation does not reconcile")
    with Path("outputs/ending-stock.csv").open(encoding="utf-8", newline="") as handle:
        lots = list(csv.DictReader(handle))
    lines = "".join('<tr><td>' + html.escape(lot["receipt_id"]) + '</td><td>' + lot["quantity"] + '</td><td>' + lot["unit_cents"] + '</td><td>' + lot["value_cents"] + '</td></tr>' for lot in lots)
    warning = "Complete valuation; all supplied issues posted." if state["status"] == "complete" else "HOLD: incomplete issue and all following ledger movements were not posted. Resolve the shortage at its source."
    body = '<!doctype html><meta charset="utf-8"><title>FIFO inventory close</title><h1>FIFO inventory close</h1><p>' + warning + '</p>'
    body += '<dl><dt>Currency</dt><dd>' + html.escape(policy["currency"]) + '</dd><dt>Receipt cost (cents)</dt><dd>' + str(state["receipt_cost_cents"]) + '</dd><dt>Posted issue cost (cents)</dt><dd>' + str(state["posted_issue_cost_cents"]) + '</dd><dt>Ending value (cents)</dt><dd>' + str(state["ending_value_cents"]) + '</dd><dt>Reconciliation difference (cents)</dt><dd>0</dd></dl>'
    body += '<table><tr><th>Receipt lot</th><th>Ending quantity</th><th>Unit cents</th><th>Value cents</th></tr>' + lines + '</table>'
    Path("outputs/inventory-close.html").write_text(body + "\n", encoding="utf-8")
    print(json.dumps({"close_status": state["status"], "valuation_difference_cents": difference}))


def _workflow_arguments(parser, argv, defaults):
    """Parse explicit workflow options independently of the caller's arguments."""
    try:
        return parser.parse_args(list(defaults if argv is None else argv))
    except SystemExit as error:
        raise ValueError("Workflow arguments were not accepted") from error


def main(argv=None):
    if argv is None:
        post()
        close()
        return
    parser = argparse.ArgumentParser(); parser.add_argument("operation", choices=["post", "close"])
    {"post": post, "close": close}[_workflow_arguments(parser, argv, []).operation]()


if __name__ == "__main__":
    main()
