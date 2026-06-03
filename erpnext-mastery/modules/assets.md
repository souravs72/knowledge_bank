# Assets Module

> **Source scan**: `apps/erpnext/erpnext/assets/`  
> **App**: erpnext | **DocTypes**: 26 | **Submittable**: 8 | **Reports**: 3

## Business Overview

Fixed asset register, depreciation schedules, movement, repairs, capitalization.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`Assets` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- Location

### Setup / singles



### Other masters (17)
- Asset Activity
- Asset Capitalization Asset Item
- Asset Capitalization Service Item
- Asset Capitalization Stock Item
- Asset Category
- Asset Category Account
- Asset Finance Book
- Asset Maintenance
- Asset Maintenance Task
- Asset Maintenance Team
- Asset Movement Item
- Asset Repair Consumed Item
- Asset Repair Purchase Invoice
- Asset Shift Factor
- Depreciation Schedule
- Linked Location
- Maintenance Team Member


## Transactions

Submittable DocTypes (8):

- Asset
- Asset Capitalization
- Asset Depreciation Schedule
- Asset Maintenance Log
- Asset Movement
- Asset Repair
- Asset Shift Allocation
- Asset Value Adjustment

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Asset**: Fixed asset capitalization; depreciation via schedules.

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

1. Open **Assets** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Asset Activity**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Asset, Asset Capitalization, Asset Depreciation Schedule, Asset Maintenance Log, Asset Movement, Asset Repair, Asset Shift Allocation, Asset Value Adjustment, Asset Activity, Asset Capitalization Asset Item, Asset Capitalization Service Item, Asset Capitalization Stock Item, Asset Category, Asset Category Account, Asset Finance Book....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/erpnext/erpnext/assets/doctype/` | DocType JSON + Python controllers |
| `apps/erpnext/erpnext/assets/report/` | Script/Query reports |
| `apps/erpnext/erpnext/assets/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **Assets** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **Assets**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **Assets**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (3)

- Asset Activity
- Asset Maintenance
- Fixed Asset Register

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
