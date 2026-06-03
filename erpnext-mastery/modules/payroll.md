# Payroll Module

> **Source scan**: `apps/hrms/hrms/payroll/`  
> **App**: hrms | **DocTypes**: 43 | **Submittable**: 17 | **Reports**: 9

## Business Overview

Salary structures, payroll entry, salary slips, statutory deductions.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`Payroll` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- (none in this module)

### Setup / singles
- Bulk Salary Structure Assignment
- Payroll Settings


### Other masters (24)
- Employee Benefit Application Detail
- Employee Benefit Detail
- Employee Benefit Ledger
- Employee Cost Center
- Employee Tax Exemption Category
- Employee Tax Exemption Declaration Category
- Employee Tax Exemption Proof Submission Detail
- Employee Tax Exemption Sub Category
- Gratuity Applicable Component
- Gratuity Rule
- Gratuity Rule Slab
- Income Tax Slab Other Charges
- Payroll Correction Child
- Payroll Employee Detail
- Payroll Period
- Payroll Period Date
- Salary Component
- Salary Component Account
- Salary Detail
- Salary Slip Leave
- Salary Slip Loan
- Salary Slip Timesheet
- Salary Withholding Cycle
- Taxable Salary Slab


## Transactions

Submittable DocTypes (17):

- Additional Salary
- Arrear
- Employee Benefit Application
- Employee Benefit Claim
- Employee Incentive
- Employee Other Income
- Employee Tax Exemption Declaration
- Employee Tax Exemption Proof Submission
- Gratuity
- Income Tax Slab
- Payroll Correction
- Payroll Entry
- Retention Bonus
- Salary Slip
- Salary Structure
- Salary Structure Assignment
- Salary Withholding

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Payroll Entry**: Salary expense and payable accounts via Journal Entry.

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

1. Open **Payroll** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Accrued Earnings Report**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Additional Salary, Arrear, Employee Benefit Application, Employee Benefit Claim, Employee Incentive, Employee Other Income, Employee Tax Exemption Declaration, Employee Tax Exemption Proof Submission, Gratuity, Income Tax Slab, Payroll Correction, Payroll Entry, Retention Bonus, Salary Slip, Salary Structure....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/hrms/hrms/payroll/doctype/` | DocType JSON + Python controllers |
| `apps/hrms/hrms/payroll/report/` | Script/Query reports |
| `apps/hrms/hrms/payroll/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **Payroll** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **Payroll**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **Payroll**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (9)

- Accrued Earnings Report
- Bank Remittance
- Income Tax Computation
- Income Tax Deductions
- Professional Tax Deductions
- Provident Fund Deductions
- Salary Payments Based On Payment Mode
- Salary Payments via ECS
- Salary Register

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
