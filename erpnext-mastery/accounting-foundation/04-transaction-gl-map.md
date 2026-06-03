# Transaction → GL Map (ERPNext)

Study `get_gl_entries()` in each file below. This table is the consultant's cheat sheet.

| Voucher | File | Stock ledger? | Key GL effect |
|---------|------|---------------|---------------|
| Sales Invoice | `accounts/doctype/sales_invoice/sales_invoice.py` | Optional (`update_stock`) | Debtors, Income, Tax, COGS |
| Purchase Invoice | `accounts/doctype/purchase_invoice/purchase_invoice.py` | Optional | Creditors, Expense/Stock, Tax |
| Payment Entry | `accounts/doctype/payment_entry/payment_entry.py` | No | Bank ↔ Party |
| Journal Entry | `accounts/doctype/journal_entry/journal_entry.py` | No | Manual |
| Delivery Note | `stock/doctype/delivery_note/delivery_note.py` | Yes | COGS, Stock |
| Purchase Receipt | `stock/doctype/purchase_receipt/purchase_receipt.py` | Yes | Stock, GRNB |
| Stock Entry | `stock/doctype/stock_entry/stock_entry.py` | Yes | By purpose |
| Stock Reconciliation | `stock/doctype/stock_reconciliation/stock_reconciliation.py` | Yes | Adjustment |
| POS Invoice | `accounts/doctype/pos_invoice/pos_invoice.py` | Yes | Retail |
| Payroll Entry | `hrms/.../payroll_entry.py` | No | Salary JE |
| Expense Claim | `hrms/.../expense_claim.py` | No | Employee payable |
| Asset | `assets/doctype/asset/asset.py` | No | Fixed asset |
| Subcontracting Receipt | `subcontracting/.../subcontracting_receipt.py` | Yes | Stock + service |
| Depreciation | `assets/.../depreciation.py` | No | Expense, Acc. Dep. |

## Financial statement impact

| Voucher | P&L | Balance Sheet |
|---------|-----|---------------|
| Sales Invoice (goods) | Income, COGS | Debtors, Stock, Tax liability |
| Purchase Invoice | Expense (if not capitalized) | Creditors, Stock |
| Payment Entry | — | Bank, Debtors/Creditors |
| Stock Reconciliation | Expense (adjustment) | Stock |
| Depreciation | Depreciation expense | Accumulated depreciation |

## Repost tools

- **Repost Accounting Ledger** — `accounts/doctype/repost_accounting_ledger/`
- **Repost Item Valuation** — stock valuation fixes

Use in hypercare when source doc was corrected after submit.

## Exercise

For one Sales Invoice and one Purchase Receipt, export GL from report and fill the table columns by hand.
