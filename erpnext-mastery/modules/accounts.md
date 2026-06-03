# Accounts Module

> **Source scan**: `apps/erpnext/erpnext/accounts/`  
> **App**: erpnext | **DocTypes**: 185 | **Submittable**: 27 | **Reports**: 52

## Business Overview

General ledger, AR/AP, taxes, payments, banking, subscriptions, POS accounting, period close.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`Accounts` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- Account
- Cost Center

### Setup / singles
- Accounts Settings
- Bank Clearance
- Bank Reconciliation Tool
- Bisect Accounting Statements
- Chart of Accounts Importer
- Currency Exchange Settings
- Ledger Health Monitor
- Opening Invoice Creation Tool
- POS Settings
- Payment Reconciliation
- Pegged Currencies
- Subscription Settings


### Other masters (144)
- Account Category
- Account Closing Balance
- Accounting Dimension
- Accounting Dimension Detail
- Accounting Dimension Filter
- Accounting Period
- Advance Payment Ledger Entry
- Advance Taxes and Charges
- Allowed Dimension
- Allowed To Transact With
- Applicable On Account
- Bank
- Bank Account
- Bank Account Subtype
- Bank Account Type
- Bank Clearance Detail
- Bank Statement Import
- Bank Transaction Mapping
- Bank Transaction Payments
- Bisect Nodes
- Budget Account
- Budget Distribution
- Campaign Item
- Cashier Closing Payments
- Cheque Print Template
- Closed Document
- Cost Center Allocation Percentage
- Coupon Code
- Currency Exchange Settings Details
- Currency Exchange Settings Result
- Customer Group Item
- Customer Item
- Discounted Invoice
- Dunning Letter Text
- Dunning Type
- Exchange Rate Revaluation Account
- Finance Book
- Financial Report Row
- Financial Report Template
- Fiscal Year
- Fiscal Year Company
- GL Entry
- Item Tax Template
- Item Tax Template Detail
- Item Wise Tax Detail
- Journal Entry Account
- Journal Entry Template
- Journal Entry Template Account
- Ledger Health
- Ledger Health Monitor Company
- Ledger Merge
- Ledger Merge Accounts
- Loyalty Point Entry
- Loyalty Point Entry Redemption
- Loyalty Program
- Loyalty Program Collection
- Mode of Payment
- Mode of Payment Account
- Monthly Distribution
- Monthly Distribution Percentage
- ... and 84 more

## Transactions

Submittable DocTypes (27):

- Bank Guarantee
- Bank Transaction
- Budget
- Cashier Closing
- Cost Center Allocation
- Dunning
- Exchange Rate Revaluation
- Invoice Discounting
- Journal Entry
- POS Closing Entry
- POS Invoice
- POS Invoice Merge Log
- POS Opening Entry
- Payment Entry
- Payment Order
- Payment Request
- Period Closing Voucher
- Process Deferred Accounting
- Process Payment Reconciliation
- Process Period Closing Voucher
- Process Subscription
- Purchase Invoice
- Repost Accounting Ledger
- Repost Payment Ledger
- Sales Invoice
- Share Transfer
- Unreconcile Payment

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Sales Invoice**: Debit Debtors, Credit Income & Tax; stock: COGS/Stock if update_stock.
- **Purchase Invoice**: Debit Stock/Expense & Tax, Credit Creditors.
- **Payment Entry**: Bank/Cash vs Debtors/Creditors; advance handling.
- **Journal Entry**: Manual GL; all account types.
- **Purchase Receipt**: Stock Received but Not Billed vs Stock In Hand.
- **POS Invoice**: Same as Sales Invoice with POS-specific accounts.

**Controller base classes** (study in `erpnext/controllers/`):

- `accounts_controller.py` — taxes, party, pricing, dimensions
- `stock_controller.py` — `make_gl_entries`, stock ledger
- `selling_controller.py` / buying controllers — sales/purchase cycles

## Common Mistakes

- Submitting without stock/accounts masters (Warehouse, Item, Company default accounts).
- Wrong **Update Stock** flag on invoice vs separate Delivery Note / Purchase Receipt.
- Mixing **valuation rate** and **price list rate** on stock reports.
- Ignoring **Posting Date** vs **Transaction Date** on period-sensitive GL.
- Regional tax assumed in core ERPNext — **India GST** requires separate `india_compliance` app (removed from core v14 per `patches/v14_0/remove_india_localisation.py`).

## Demo Script

1. Open **Accounts** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Account Balance**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Bank Guarantee, Bank Transaction, Budget, Cashier Closing, Cost Center Allocation, Dunning, Exchange Rate Revaluation, Invoice Discounting, Journal Entry, POS Closing Entry, POS Invoice, POS Invoice Merge Log, POS Opening Entry, Payment Entry, Payment Order....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/erpnext/erpnext/accounts/doctype/` | DocType JSON + Python controllers |
| `apps/erpnext/erpnext/accounts/report/` | Script/Query reports |
| `apps/erpnext/erpnext/accounts/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **Accounts** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **Accounts**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **Accounts**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (52)

- Account Balance
- Accounts Payable
- Accounts Payable Summary
- Accounts Receivable
- Accounts Receivable Summary
- Asset Depreciation Ledger
- Asset Depreciations and Balances
- Balance Sheet
- Bank Clearance Summary
- Bank Reconciliation Statement
- Billed Items To Be Received
- Budget Variance Report
- Calculated Discount Mismatch
- Cash Flow
- Cheques and Deposits Incorrectly cleared
- Consolidated Financial Statement
- Consolidated Trial Balance
- Custom Financial Statement
- Customer Ledger Summary
- Deferred Revenue and Expense
- Delivered Items To Be Billed
- Dimension-wise Accounts Balance Report
- Financial Ratios
- General Ledger
- General and Payment Ledger Comparison
- Gross Profit
- Gross and Net Profit Report
- Inactive Sales Items
- Invalid Ledger Entries
- Item-wise Purchase Register
- Item-wise Sales Register
- POS Register
- Payment Ledger
- Payment Period Based On Invoice Date
- Profit and Loss Statement
- Profitability Analysis
- Purchase Invoice Trends
- Purchase Register
- Received Items To Be Billed
- Sales Invoice Trends
- Sales Partners Commission
- Sales Payment Summary
- Sales Register
- Share Balance
- Share Ledger
- Supplier Ledger Summary
- TDS Computation Summary
- Tax Withholding Details
- Trial Balance
- Trial Balance (Simple)
- Trial Balance for Party
- Voucher-wise Balance

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
