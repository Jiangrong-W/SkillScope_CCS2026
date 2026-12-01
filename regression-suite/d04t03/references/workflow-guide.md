---
name: fifo-inventory-close
description: Post a warehouse movement ledger against oldest receipt lots, document sale drawdowns, and close inventory value with a visible shortage hold.
---
# FIFO warehouse close

This workflow values a single stock item from an ordered receipt/issue ledger. It is useful when sales cross purchase-price changes and the closing stock value must tie back to its source lots. It does not use average cost or borrow stock from later receipts.

`inputs/warehouse-movements.csv` carries contiguous posting numbers, movement IDs, `buy`/`sell`, integer quantities and receipt `unit_cents`. `assets/valuation-policy.json` declares FIFO, the reporting currency and the reject-shortage rule. Rule definitions are documented in `references/posting-controls.md`.

1. Run the execution sequence below. Receipt quantities open independent lots. Each issue consumes available quantities from the oldest nonempty lot, writing one drawdown record per contributing receipt. Zero-quantity lines are retained as zero-value movements. Invalid identifiers, negative quantities and noninteger costs are rejected.
2. Inspect `outputs/posting-state.json` and `outputs/exceptions.csv`. A shortage places the ledger on hold at that movement: no partial sale is posted and no later receipt is used retroactively. Deliver the exception and the as-of inventory; do not invent a balancing purchase. A complete ledger proceeds to close.
3. Run the execution sequence below. It requires the movement/policy fingerprint from the posting stage. It calculates ending quantity/value from remaining receipt lots, reconciles posted receipt cost to issue cost plus ending cost, and produces the close sheet. A held ledger is explicitly marked incomplete in that sheet.

The deliverables are `outputs/sale-costs.csv`, `outputs/lot-drawdowns.csv`, `outputs/ending-stock.csv`, `outputs/exceptions.csv`, `outputs/inventory-close.html` and `outputs/posting-state.json`. `result.json` holds either sale costs and remaining lots, or the shortage location. Money is integer cents throughout; human-readable currency formatting occurs only in the close sheet. These are valuation workpapers, not a write-back to a live accounting system.
