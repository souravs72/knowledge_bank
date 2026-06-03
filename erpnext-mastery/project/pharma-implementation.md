# Capstone: Multi-Branch Pharmaceutical Distributor

**Company profile:** MedDistrib Pvt Ltd — 3 branches (Mumbai HQ, Pune, Ahmedabad), one legal entity, India GST, batch/expiry, retail POS at HQ warehouse, 40 field sales, 12 warehouse staff.

**Bench note:** Install `india_compliance` for production GST/e-Invoice; core ERPNext on your bench uses generic tax templates until then.

---

## 1. Company setup

| Field | Value |
|-------|-------|
| Company | MedDistrib Pvt Ltd |
| Abbr | MDPL |
| Country | India |
| Currency | INR |
| Domain | Distribution (`erpnext/domains/distribution.py`) |
| Enable Perpetual Inventory | Yes |

**Fiscal year:** 2025-04-01 to 2026-03-31

## 2. Chart of Accounts (excerpt)

| Account | Type | Parent group |
|---------|------|--------------|
| Application of Funds (Assets) | BS | Root |
| Bank – HDFC Current | Bank | Bank Accounts |
| Stock In Hand | Stock | Current Assets |
| Debtors | Receivable | Current Assets |
| Creditors | Payable | Current Liabilities |
| GST Output IGST/CGST/SGST | Tax | Duties and Taxes |
| GST Input IGST/CGST/SGST | Tax | Duties and Taxes |
| Sales – Pharma | Income | Income |
| COGS – Pharma | Expense | Expenses |
| Stock Adjustment | Expense | Expenses |

Import full India pharma chart from setup wizard or compliance app.

## 3. Users & roles

| User | Role | Branch access |
|------|------|---------------|
| admin@meddistrib.in | System Manager | All |
| priya.shah@ | Accounts Manager | All companies |
| warehouse.pune@ | Stock Manager | Pune WH User Permission |
| sales.rep1@ | Sales User | Mumbai territory |
| hr@ | HR Manager | — |

## 4. Warehouses (tree)

```
All Warehouses
├── Mumbai – Main (HQ + POS)
├── Pune – Depot
└── Ahmedabad – Depot
```

## 5. GST setup

**With india_compliance:**
- GST Settings, HSN on Item, e-invoice threshold
- Tax templates: GST 5% / 12% / 18% on items

**Without (training only):**
- Sales Taxes Template `GST 18%` on SI
- Purchase Taxes Template on PI

## 6. Sample suppliers

| Supplier | GSTIN | Payment terms |
|----------|-------|---------------|
| Sun Pharma API | 27AAAAA0000A1Z5 | 30 days |
| Cipla Distribution | 27BBBBB0000B1Z5 | 45 days |

## 7. Sample customers

| Customer | Type | Credit limit |
|----------|------|--------------|
| Apollo Pharmacy – Andheri | Company | ₹5,00,000 |
| Local Chemist – Walk-in POS | Individual | — |

## 8. Sample items

| Item Code | Name | UOM | Batch | Expiry | Valuation |
|-----------|------|-----|-------|--------|-----------|
| PARA-650 | Paracetamol 650mg Tab | Strip | Yes | Yes | FIFO |
| AMOX-500 | Amoxicillin 500mg Cap | Strip | Yes | Yes | FIFO |
| SYRP-COLD | Cold Syrup 100ml | Bottle | Yes | Yes | Moving Avg |

**Opening stock (Pune):**

| Item | Batch | Qty | Expiry |
|------|-------|-----|--------|
| PARA-650 | B-PARA-001 | 500 strips | 2027-06 |
| AMOX-500 | B-AMOX-042 | 200 strips | 2026-12 |

Use **Stock Reconciliation** with batch lines.

## 9. Employees (sample)

| ID | Name | Branch | Designation |
|----|------|--------|-------------|
| EMP-001 | Rajesh Kumar | Mumbai | Warehouse Manager |
| EMP-010 | Anita Desai | Pune | Sales Rep |

## 10. Salary structure

| Component | Type | Amount |
|-----------|------|--------|
| Basic | Earning | 25000 |
| HRA | Earning | 10000 |
| PF Employee | Deduction | 1800 |

Assign to EMP-001; run **Payroll Entry** monthly.

## 11. Daily operations (day in life)

### Morning — Pune depot

1. **Material Request** (transfer) Mumbai → Pune for low stock SYRP-COLD
2. **Stock Entry** Transfer receive at Pune
3. **Pick List** for SO-2026-0142 (Apollo)
4. **Delivery Note** + batch selection (FEFO)
5. **Sales Invoice** → e-invoice if compliance installed

### HQ — POS

1. **POS Opening Entry**
2. Walk-in sales **POS Invoice** (cash)
3. **POS Closing Entry** reconcile cash

### Accounts

1. Allocate **Payment Entry** from Apollo against SI
2. **Purchase Receipt** from Sun Pharma with batch
3. **Purchase Invoice** match PR

### HR

1. Sales reps mark **Attendance**
2. Monthly **Payroll Entry**

## 12. CRM & projects

- **Lead:** New hospital chain inquiry
- **Opportunity** → **Quotation** for annual rate contract
- **Project:** "Apollo Listing 2026" — timesheets for merchandising (optional)

## 13. Fixed assets

- Refrigerated storage unit → **Asset** from PI, depreciation 10 years

## 14. UAT checklist

- [ ] Batch cannot sell after expiry (custom or compliance rule)
- [ ] Inter-branch transfer reflects in both warehouses
- [ ] GST tax breakup on SI matches template
- [ ] POS day end matches cash drawer
- [ ] Payroll JE balances

## 15. Sample data CSV snippets

**Customer import:**
```csv
Customer Name,customer_group,territory,customer_type
Apollo Pharmacy – Andheri,Commercial,South,Company
```

**Item import:**
```csv
item_code,item_name,item_group,stock_uom,has_batch_no,has_expiry_date,is_stock_item
PARA-650,Paracetamol 650mg,Tablets,Strip,1,1,1
```

---

**Next:** Execute on training site `bench new-site meddistrib.local` and walk `docs/01-learning-roadmap.md` Phase 2–3.
