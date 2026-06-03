# Manufacturing Module

> **Source scan**: `apps/erpnext/erpnext/manufacturing/`  
> **App**: erpnext | **DocTypes**: 47 | **Submittable**: 8 | **Reports**: 21

## Business Overview

BOM, work orders, job cards, production planning, subcontracting integration.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`Manufacturing` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- (none in this module)

### Setup / singles
- BOM Update Tool
- Manufacturing Settings


### Other masters (37)
- BOM Creator Item
- BOM Explosion Item
- BOM Item
- BOM Operation
- BOM Secondary Item
- BOM Update Batch
- BOM Website Item
- BOM Website Operation
- Blanket Order Item
- Downtime Entry
- Job Card Item
- Job Card Operation
- Job Card Scheduled Time
- Job Card Secondary Item
- Job Card Time Log
- Master Production Schedule
- Master Production Schedule Item
- Material Request Plan Item
- Operation
- Plant Floor
- Production Plan Item
- Production Plan Item Reference
- Production Plan Material Request
- Production Plan Material Request Warehouse
- Production Plan Sales Order
- Production Plan Sub Assembly Item
- Routing
- Sales Forecast Item
- Sub Operation
- Work Order Item
- Work Order Operation
- Workstation
- Workstation Cost
- Workstation Operating Component
- Workstation Operating Component Account
- Workstation Type
- Workstation Working Hour


## Transactions

Submittable DocTypes (8):

- BOM
- BOM Creator
- BOM Update Log
- Blanket Order
- Job Card
- Production Plan
- Sales Forecast
- Work Order

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Sales Invoice**: Debit Debtors, Credit Income & Tax; stock: COGS/Stock if update_stock.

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

1. Open **Manufacturing** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **BOM Explorer**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: BOM, BOM Creator, BOM Update Log, Blanket Order, Job Card, Production Plan, Sales Forecast, Work Order, BOM Creator Item, BOM Explosion Item, BOM Item, BOM Operation, BOM Secondary Item, BOM Update Batch, BOM Website Item....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/erpnext/erpnext/manufacturing/doctype/` | DocType JSON + Python controllers |
| `apps/erpnext/erpnext/manufacturing/report/` | Script/Query reports |
| `apps/erpnext/erpnext/manufacturing/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **Manufacturing** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **Manufacturing**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **Manufacturing**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (21)

- BOM Explorer
- BOM Operations Time
- BOM Stock Analysis
- BOM Variance Report
- Completed Work Orders
- Cost of Poor Quality Report
- Downtime Analysis
- Exponential Smoothing Forecasting
- Issued Items Against Work Order
- Job Card Summary
- Material Requirements Planning Report
- Open Work Orders
- Process Loss Report
- Production Analytics
- Production Plan Summary
- Production Planning Report
- Quality Inspection Summary
- Work Order Consumed Materials
- Work Order Stock Report
- Work Order Summary
- Work Orders in Progress

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
