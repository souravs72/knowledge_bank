# Consultant Exam (Scenario-Based)

**Time:** 90 minutes | **Pass:** 70%

---

## Section A — Discovery (20%)

1. A pharma distributor has 4 branches, one GSTIN, centralized purchasing. Sketch company/warehouse/cost center design in ERPNext and justify.

2. Customer insists on Excel exports for all stock moves. Which ERPNext reports and APIs satisfy audit without breaking SLE integrity?

## Section B — Processes (30%)

3. Walk through Quote-to-Cash for credit customer with partial delivery and one consolidated invoice. List DocTypes and `per_billed` behavior.

4. Supplier sends goods before PO exists. What is the correct recovery path in ERPNext buying cycle?

5. Manufacturing customer uses subcontractor for blister packing. Which module documents apply?

## Section C — Accounting (25%)

6. Sales Invoice shows profit but TB stock value dropped more than COGS. List three investigation steps with report names.

7. Payment Entry posted; invoice still shows outstanding. What tables/logic allocate amount? (conceptual — Payment Ledger)

8. India customer after ERPNext v14 upgrade — GST menu missing. Explain patch impact and solution.

## Section D — Support & Go-live (25%)

9. Night before go-live: opening stock CSV has 200 batch lines. Which DocType and risks?

10. User cannot submit Delivery Note — "Negative Stock". Configuration and business options?

---

## Model answer pointers

- Q1: Single Company + warehouses per branch OR multi-company if separate legal entities
- Q3: SO → DN (partial) → SI from DN; billing % on SO
- Q8: `remove_india_localisation` → install india_compliance
- Q9: Stock Reconciliation with batch; verify valuation

See `docs/modules/` and `docs/business-processes/` for study.
