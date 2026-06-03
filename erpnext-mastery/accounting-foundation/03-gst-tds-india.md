# GST, TDS, and India Compliance

## Critical fact (your codebase)

Patch `erpnext/patches/v14_0/remove_india_localisation.py` **removed** India-specific DocTypes from core ERPNext:

- GST Settings, GST HSN Code, E Invoice Settings, GSTR 3B Report, etc.

If `india_compliance` is **not** installed, India GST must be handled via:

1. **Sales/Purchase Taxes and Charges** templates (generic ERPNext), or
2. Install **[India Compliance](https://github.com/resilient-tech/india-compliance)** app on bench.

Your bench **does not** list `india_compliance` in `apps/` — plan installation for pharma GST capstone.

## Generic tax in ERPNext (still in core)

| Concept | Where |
|---------|-------|
| Item Tax Template | Item / Item Group |
| Sales Taxes and Charges Template | Customer / Quotation / SO / SI |
| Purchase Taxes Template | Supplier / PI |
| Tax Category | Customer/Supplier grouping |

GL: Tax amounts post to liability/expense accounts defined on **Account** head in tax row.

## TDS (withholding)

**Tax Withholding Category** + entries on Payment Entry / PI — `tax_withholding_entry.py`, `SalesTaxWithholding` on Sales Invoice.

**Regional:** `Lower Deduction Certificate` in `regional/doctype/` for India TDS certificate tracking (master remains; full GST does not).

## UAE / US (in your Regional module)

- UAE VAT 201 report, UAE VAT Settings
- IRS 1099 report (US)
- Italy e-invoice XML utilities

## Pharma project GST

See `docs/project/pharma-implementation.md` — section assumes **India Compliance** installed OR manual GST accounts with tax templates until app is added.

## Learning task

1. Read remove_india_localisation patch list (know what's NOT in core)
2. Document customer decision: india_compliance vs manual templates
3. Map GSTR-1 fields to compliance app docs (external repo)
