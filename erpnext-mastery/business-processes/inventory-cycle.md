# Inventory Cycle (Source-Derived)

**Module:** Stock (`erpnext/stock/`) — 75 DocTypes, 15 submittable, 49 reports.

## Core concept

Every stock movement creates **Stock Ledger Entry (SLE)** with:
- `item_code`, `warehouse`, `qty`, `valuation_rate`, `stock_value_difference`
- Posting datetime order determines valuation (FIFO/moving average per **Item** settings)

**Bin** = cached qty per item-warehouse (can drift — always trust SLE for audit).

## Transaction types

| DocType | Purpose | GL? |
|---------|---------|-----|
| Stock Entry | Manufacture, transfer, issue, receipt | Yes (via stock_controller) |
| Delivery Note | Customer shipment | Yes |
| Purchase Receipt | Supplier receipt | Yes |
| Stock Reconciliation | Physical count adjustment | Yes |
| Material Request | Internal requisition | No (until PO/STE) |
| Pick List | Warehouse picking | No GL |
| Landed Cost Voucher | Allocate freight/duty to receipt | Yes (reposts PR) |
| Repost Item Valuation | Fix historical valuation | Background |
| Stock Reservation Entry | Reserve for SO | No GL |

## Serial & Batch (v15+)

- **Serial and Batch Bundle** — submittable; central to batch traceability
- Study: `stock/serial_batch_bundle/` and `get_serial_or_batch_nos` in hooks

## Pharma-relevant

- **Batch** master + **Batch No** on transactions
- **Expiry** on Batch — FEFO picking in Pick List / delivery
- **Quality Inspection** — can block stock submission (settings)

## Reports to master

- Stock Ledger
- Stock Balance
- Batch-Wise Balance History
- Stock Projected Qty

## Troubleshooting stock mismatch

1. Compare **Stock Ledger** vs **Bin** for item/warehouse
2. Check draft/submitted cancelled docs
3. Run **Repost Item Valuation** if valuation wrong
4. Negative stock allowed? (`Stock Settings`)

## Code path

`erpnext/stock/stock_ledger.py` — `make_sl_entries`  
`erpnext/controllers/stock_controller.py` — `update_stock_ledger`, `make_gl_entries`
