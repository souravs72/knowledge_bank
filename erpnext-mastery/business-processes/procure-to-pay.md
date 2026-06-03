# Procure-to-Pay (Source-Derived)

**Path:** `erpnext/buying/`, `erpnext/stock/doctype/purchase_receipt/`, `erpnext/accounts/doctype/purchase_invoice/`

## Flow

```mermaid
flowchart LR
    MR[Material Request] --> RFQ[Request for Quotation]
    RFQ --> SQ[Supplier Quotation]
    SQ --> PO[Purchase Order]
    PO --> PR[Purchase Receipt]
    PR --> PI[Purchase Invoice]
    PI --> PE[Payment Entry]
    PO --> PI
```

| DocType | Module | Submittable |
|---------|--------|-------------|
| Material Request | Stock | Yes |
| Request for Quotation | Buying | Yes |
| Supplier Quotation | Buying | Yes |
| Purchase Order | Buying | Yes |
| Purchase Receipt | Stock | Yes |
| Purchase Invoice | Accounts | Yes |
| Payment Entry | Accounts | Yes |

## Business rules (code-backed)

- **Purchase Order** updates `ordered_qty` on Material Request via `buying_controller`.
- **Purchase Receipt** increases stock; GL: Stock Dr, **Stock Received But Not Billed** Cr (perpetual) — `purchase_receipt.py` `get_gl_entries`.
- **Purchase Invoice** clears GRNB/Expenses, credits **Creditors** — `purchase_invoice.py` `get_gl_entries`.
- **Landed Cost Voucher** distributes charges onto receipt items — `landed_cost_voucher.py` recreates GL.

## Accounting (simplified)

**On Purchase Receipt:**
- Debit: Stock In Hand
- Credit: Stock Received But Not Billed (temporary liability)

**On Purchase Invoice (with stock received):**
- Debit: Stock Received But Not Billed (or Expense)
- Credit: Creditors (Supplier)

**Payment Entry:** Debit Creditors, Credit Bank.

## Common mistakes

- PI before PR when stock item — breaks stock/GRNB reconciliation
- Same rate mismatch between PR and PI — use **Purchase Receipt** link on PI
- Internal supplier/customer not configured for inter-company transfers

## Demo script

MR (Purchase) → PO → PR → PI → Payment Entry → **Stock Ledger** + **General Ledger** + **Accounts Payable**.

## Developer files

- `buying/doctype/purchase_order/purchase_order.py`
- `purchase_receipt.py`, `purchase_invoice.py`
- `erpnext/accounts/party.py` — `PURCHASE_TRANSACTION_TYPES`
