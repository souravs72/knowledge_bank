# Trial Balance, P&L, Balance Sheet

## Trial Balance

Lists all **leaf accounts** with debit/credit totals for a period.  
**Report:** `Trial Balance` — `accounts/report/trial_balance/`

If debits ≠ credits globally, a voucher was corrupted or manual GL inserted.

## Profit & Loss

**Income – Expense** for a date range. Uses accounts with report type **Profit and Loss** on **Account** master.  
**Report:** `Profit and Loss Statement`

ERPNext maps via Chart of Accounts tree (`Account` is tree — `hooks.py` treeviews).

## Balance Sheet

**Assets = Liabilities + Equity** at a point in time. Accounts with report type **Balance Sheet**.

## Cash Flow

Indirect method from GL movements — `Cash Flow` report in Accounts module.

## ERPNext link to transactions

Every submittable accounts/stock document with `make_gl_entries` appears in:

- General Ledger
- Trial Balance (rolled up)
- Financial statements

**Period Closing Voucher** transfers P&L to retained earnings — `period_closing_voucher.py`.

## Cost Center & Dimensions

- **Cost Center** — mandatory on many P&L lines (`Budget` validation in `general_ledger.py`)
- **Accounting Dimensions** — project, department, custom — `accounting_dimension.py`

Pharma distributor: use cost centers per branch; dimensions per product line if needed.

## Study order

1. Trial Balance after 5 test invoices
2. P&L same period
3. Balance Sheet same date
4. Trace one line back to GL Entry → voucher
