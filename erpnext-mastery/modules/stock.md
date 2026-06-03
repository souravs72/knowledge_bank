# Stock Module

> **Source scan**: `apps/erpnext/erpnext/stock/`  
> **App**: erpnext | **DocTypes**: 75 | **Submittable**: 15 | **Reports**: 49

## Business Overview

Inventory valuation, warehouses, serial/batch, stock ledger, fulfillment documents.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`Stock` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- Warehouse

### Setup / singles
- Delivery Settings
- Item Variant Settings
- Quick Stock Balance
- Stock Reposting Settings
- Stock Settings


### Other masters (54)
- Batch
- Bin
- Customs Tariff Number
- Delivery Note Item
- Delivery Stop
- Inventory Dimension
- Item
- Item Alternative
- Item Attribute
- Item Attribute Value
- Item Barcode
- Item Customer Detail
- Item Default
- Item Lead Time
- Item Manufacturer
- Item Price
- Item Quality Inspection Parameter
- Item Reorder
- Item Supplier
- Item Tax
- Item Variant
- Item Variant Attribute
- Item Website Specification
- Landed Cost Item
- Landed Cost Purchase Receipt
- Landed Cost Taxes and Charges
- Landed Cost Vendor Invoice
- Manufacturer
- Material Request Item
- Packed Item
- Packing Slip Item
- Pick List Item
- Price List
- Price List Country
- Purchase Receipt Item
- Putaway Rule
- Quality Inspection Parameter
- Quality Inspection Parameter Group
- Quality Inspection Reading
- Quality Inspection Template
- Serial No
- Serial and Batch Entry
- Shipment Delivery Note
- Shipment Parcel
- Shipment Parcel Template
- Stock Closing Balance
- Stock Entry Detail
- Stock Entry Type
- Stock Ledger Entry
- Stock Reconciliation Item
- UOM Category
- UOM Conversion Detail
- Variant Field
- Warehouse Type


## Transactions

Submittable DocTypes (15):

- Delivery Note
- Delivery Trip
- Landed Cost Voucher
- Material Request
- Packing Slip
- Pick List
- Purchase Receipt
- Quality Inspection
- Repost Item Valuation
- Serial and Batch Bundle
- Shipment
- Stock Closing Entry
- Stock Entry
- Stock Reconciliation
- Stock Reservation Entry

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Purchase Invoice**: Debit Stock/Expense & Tax, Credit Creditors.
- **Delivery Note**: COGS and Stock (perpetual inventory) when billed or on delivery per settings.
- **Purchase Receipt**: Stock Received but Not Billed vs Stock In Hand.
- **Stock Entry**: Material transfer/consumption/manufacture GL via stock_controller.
- **Stock Reconciliation**: Adjustment to stock and expense/stock adjustment account.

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

1. Open **Stock** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Available Batch Report**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Delivery Note, Delivery Trip, Landed Cost Voucher, Material Request, Packing Slip, Pick List, Purchase Receipt, Quality Inspection, Repost Item Valuation, Serial and Batch Bundle, Shipment, Stock Closing Entry, Stock Entry, Stock Reconciliation, Stock Reservation Entry....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/erpnext/erpnext/stock/doctype/` | DocType JSON + Python controllers |
| `apps/erpnext/erpnext/stock/report/` | Script/Query reports |
| `apps/erpnext/erpnext/stock/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **Stock** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **Stock**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **Stock**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (49)

- Available Batch Report
- Available Serial No
- BOM Search
- Batch Item Expiry Status
- Batch-Wise Balance History
- COGS By Item Group
- Delayed Item Report
- Delayed Order Report
- Delivery Note Trends
- FIFO Queue vs Qty After Transaction Comparison
- Incorrect Balance Qty After Transaction
- Incorrect Serial No Valuation
- Incorrect Serial and Batch Bundle
- Incorrect Stock Value Report
- Item Balance (Simple)
- Item Price Stock
- Item Prices
- Item Shortage Report
- Item Variant Details
- Item Wise Consumption
- Item-wise Price List Rate
- Items To Be Requested
- Itemwise Recommended Reorder Level
- Landed Cost Report
- Material Requests for which Supplier Quotations are not created
- Negative Batch Report
- Product Bundle Balance
- Purchase Receipt Trends
- Requested Items To Be Transferred
- Reserved Stock
- Serial No Ledger
- Serial No Service Contract Expiry
- Serial No Status
- Serial No Warranty Expiry
- Serial No and Batch Traceability
- Serial and Batch Summary
- Stock Ageing
- Stock Analytics
- Stock Balance
- Stock Ledger
- Stock Ledger Invariant Check
- Stock Ledger Variance
- Stock Projected Qty
- Stock Qty vs Batch Qty
- Stock Qty vs Serial No Count
- Stock and Account Value Comparison
- Total Stock Summary
- Warehouse Wise Stock Balance
- Warehouse wise Item Balance Age and Value

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
