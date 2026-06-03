# Payroll Cycle (HRMS Source-Derived)

**App:** `hrms` — modules **HR** + **Payroll**

## Flow

```mermaid
flowchart LR
    E[Employee] --> SSA[Salary Structure Assignment]
    SSA --> PE[Payroll Entry]
    PE --> SS[Salary Slip]
    SS --> JE[Journal Entry]
    PE --> BNK[Bank Entry / Payment]
```

| Step | DocType | Submittable |
|------|---------|-------------|
| Hire | Employee | No |
| Structure | Salary Structure + Assignment | Yes |
| Run payroll | Payroll Entry | Yes |
| Payslip | Salary Slip | Yes |
| Statutory | Income Tax Slab, declarations | Various |

## HR prerequisites

- **Company**, **Department**, **Holiday List**, **Payroll Period**
- Attendance / Leave policies if earnings depend on them
- **Expense Claim** path separate but posts to accounts

## Accounting

Payroll Entry on submit creates **Journal Entry**:
- Debit: Salary expense components (per salary component accounts)
- Credit: Payable, deductions (PF, PT, TDS per Indian config if installed)

Study: `hrms/payroll/doctype/payroll_entry/payroll_entry.py`

## India note

Professional Tax, PF, TDS reports exist in HRMS (`Professional Tax Deductions`, `Provident Fund Deductions`). Full statutory GST/TDS on purchases is **Accounts** + optional **india_compliance**.

## Demo

1. Employee + Salary Structure (monthly)
2. Assignment with base
3. Payroll Entry for month → Submit → Salary Slips
4. Open GL from linked Journal Entry

## Support tickets

- Salary slip not created: payroll entry employees filtered by branch/department
- Wrong net pay: tax declaration / additional salary rows
- Duplicate slips: payroll entry already submitted for period
