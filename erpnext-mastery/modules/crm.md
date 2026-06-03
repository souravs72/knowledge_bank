# CRM Module

> **Source scan**: `apps/erpnext/erpnext/crm/`  
> **App**: erpnext | **DocTypes**: 27 | **Submittable**: 2 | **Reports**: 9

## Business Overview

Leads, opportunities, campaigns, contracts — presales pipeline.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`CRM` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- (none in this module)

### Setup / singles
- Appointment Booking Settings
- CRM Settings


### Other masters (23)
- Appointment
- Appointment Booking Slots
- Availability Of Slots
- CRM Note
- Campaign
- Campaign Email Schedule
- Competitor
- Competitor Detail
- Contract Template
- Contract Template Fulfilment Terms
- Email Campaign
- Lead
- Lost Reason Detail
- Market Segment
- Opportunity
- Opportunity Item
- Opportunity Lost Reason
- Opportunity Lost Reason Detail
- Opportunity Type
- Prospect
- Prospect Lead
- Prospect Opportunity
- Sales Stage


## Transactions

Submittable DocTypes (2):

- Contract
- Contract Fulfilment Checklist

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- See Accounts module for GL; this module may not post GL directly.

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

1. Open **CRM** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Campaign Efficiency**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Contract, Contract Fulfilment Checklist, Appointment, Appointment Booking Slots, Availability Of Slots, CRM Note, Campaign, Campaign Email Schedule, Competitor, Competitor Detail, Contract Template, Contract Template Fulfilment Terms, Email Campaign, Lead, Lost Reason Detail....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/erpnext/erpnext/crm/doctype/` | DocType JSON + Python controllers |
| `apps/erpnext/erpnext/crm/report/` | Script/Query reports |
| `apps/erpnext/erpnext/crm/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **CRM** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **CRM**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **CRM**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (9)

- Campaign Efficiency
- First Response Time for Opportunity
- Lead Conversion Time
- Lead Details
- Lead Owner Efficiency
- Lost Opportunity
- Opportunity Summary by Sales Stage
- Prospects Engaged But Not Converted
- Sales Pipeline Analytics

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
