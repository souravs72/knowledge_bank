# Implementation Consultant Playbook

## 1. Requirement gathering

**Artifacts:** Process map, master data inventory, integration list, compliance (GST, payroll statutory).

**Questions (pharma distributor):**
- Branches = companies or warehouses?
- Batch/expiry mandatory on all SKUs?
- Credit limits and payment terms per customer tier?
- Returns / expiry destruction workflow?

**Code reference:** Domain packs in `erpnext/domains/` — choose **distribution** during setup wizard.

## 2. GAP analysis

| As-is | ERPNext standard | Gap | Resolution |
|-------|------------------|-----|------------|
| Excel stock | Stock + SLE | Data migration | Opening Stock Reconciliation |
| Tally GL | Accounts | COA mapping | Chart import + opening JE |
| India e-invoice | Not in core v14 | App | india_compliance |

Document gaps in FRD; estimate custom app vs configuration.

## 3. Master data migration

Order:
1. Company, COA, FY, warehouses
2. Item Group → Item (UOM, batch flags)
3. Customer Group → Customer
4. Supplier Group → Supplier
5. Opening balances (Stock Reconciliation + Opening Invoice tools)

**Tool:** Data Import (`frappe` — Data Import DocType), or `bench --site x migrate` custom scripts.

## 4. Configuration vs customization

Prefer **configuration** until validated:
- Workflow, Role Profiles, Print Formats, Naming Series
- Custom app only for: external API, unique validations, regulatory formats

## 5. User training

Train by **process** not by menu:
- Day 1: Order to cash
- Day 2: Procure to pay
- Day 3: Stock + batch
- Day 4: Accounts + reports
- Day 5: HR self-service

Use `docs/modules/*/md` demo scripts.

## 6. UAT

Test cases per `docs/business-processes/` with expected GL rows.

Sign-off criteria:
- 10 real customer SKUs end-to-end
- Month-end TB matches opening + transactions
- Payroll one cycle

## 7. Go-live

- Freeze legacy system date
- Opening entries posted
- Cutover checklist: serials, batch stock, outstanding AR/AP
- Limited users first week

## 8. Hypercare (30 days)

Daily: stock/GL tickets using `docs/support-engineer/`
Weekly: steering committee — open gaps

## Scenario: "Customer wants invoice without delivery"

**Consultant answer:** Possible via **Update Stock** on Sales Invoice but breaks warehouse audit; recommend DN → SI for distributors. Cite `Selling Settings` and stock ledger trace.

## Scenario: "Branch wants separate books"

**Options:** Multi-Company vs single company + cost centers vs warehouses. GL impact differs — decide before COA design.
