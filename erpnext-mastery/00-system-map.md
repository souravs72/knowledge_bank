# ERPNext System Map (Source-Derived)

> Generated from local bench: `~/Desktop/frappe-bench/apps/{frappe,erpnext,hrms}`  
> Scan date: June 2026 | Re-scan: `python3 docs/scripts/scan_doctypes.py` (see `_scan_cache.json`)

## Executive Summary

| App | Modules | DocTypes | Submittable (Transactions) | Reports |
|-----|---------|----------|------------------------------|---------|
| Frappe | 11 | 275 | 0 | 9 |
| ERPNext | 21 | 521 | 76 | 183 |
| HRMS | 2 | 160 | 53 | 27 |
| **Total** | **34** | **956** | **129** | **219** |

**Not in this bench (separate apps):** `india_compliance` (GST/e-Invoice India), `education`, `healthcare`, `payments` (installed on bench but not in core curriculum scope). India tax was **removed from ERPNext core v14** — install [India Compliance](https://github.com/resilient-tech/india-compliance).

---

## Architecture Hierarchy

```
Frappe Framework (frappe/)
├── Core, Desk, Workflow, Website, Email, Contacts, Integrations, Printing, Automation, Custom, Geo
│
ERPNext (erpnext/)
├── Setup ─────────────► Company, COA, defaults (foundation)
├── Accounts ◄────────► GL, AR/AP, Tax, Banking, POS, Subscription processing
├── Stock ◄────────────► Warehouses, SLE, Serial/Batch, fulfillment docs
├── Buying ────────────► Procure-to-pay documents
├── Selling ───────────► Quote-to-cash documents
├── CRM ───────────────► Lead → Opportunity → Quotation link
├── Manufacturing ─────► BOM, Work Order, Job Card
├── Subcontracting ────► Outsourced production
├── Projects ──────────► Timesheet, costing
├── Assets ────────────► Depreciation, movement
├── Quality Management
├── Support, Maintenance, Portal, Telephony, Communication
├── Regional (UAE, US, Italy, Australia, SA, Turkey + reports)
├── EDI, Bulk Transaction, ERPNext Integrations, Utilities
│
HRMS (hrms/)
├── HR ────────────────► Employee, Leave, Attendance, Recruitment, Expense Claim
└── Payroll ───────────► Salary Structure, Payroll Entry, Salary Slip
```

**Shared controllers** (`erpnext/controllers/`):

| File | Role |
|------|------|
| `accounts_controller.py` | Taxes, party accounts, pricing, payment terms, dimensions |
| `stock_controller.py` | Stock ledger + `make_gl_entries` for perpetual inventory |
| `selling_controller.py` | Selling-side validation, gross profit |
| `buying_controller.py` | Purchase-side validation |
| `subcontracting_controller.py` | Subcontract receipts/orders |

**GL entry point:** `erpnext/accounts/general_ledger.py` → `make_gl_entries()`

---

## Module Catalog


### App: FRAPPE

#### Automation

**Business purpose:** ERPNext module `Automation`

| Metric | Count |
|--------|-------|
| DocTypes | 9 |
| Transaction (submittable) | 0 |
| Master | 9 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### Contacts

**Business purpose:** ERPNext module `Contacts`

| Metric | Count |
|--------|-------|
| DocTypes | 7 |
| Transaction (submittable) | 0 |
| Master | 7 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 1 |
**Reports:** Addresses And Contacts

#### Core

**Business purpose:** ERPNext module `Core`

| Metric | Count |
|--------|-------|
| DocTypes | 97 |
| Transaction (submittable) | 0 |
| Master | 83 |
| Single (settings) | 14 |
| Tree | 0 |
| Reports | 5 |
**Reports:** Database Storage Usage By Tables, Document Share Report, Permitted Documents For User, User Doctype Permissions, Prepared Report Analytics

#### Custom

**Business purpose:** ERPNext module `Custom`

| Metric | Count |
|--------|-------|
| DocTypes | 7 |
| Transaction (submittable) | 0 |
| Master | 6 |
| Single (settings) | 1 |
| Tree | 0 |
| Reports | 1 |
**Reports:** Audit System Hooks

#### Desk

**Business purpose:** ERPNext module `Desk`

| Metric | Count |
|--------|-------|
| DocTypes | 58 |
| Transaction (submittable) | 0 |
| Master | 53 |
| Single (settings) | 5 |
| Tree | 0 |
| Reports | 1 |
**Reports:** ToDo

#### Email

**Business purpose:** ERPNext module `Email`

| Metric | Count |
|--------|-------|
| DocTypes | 17 |
| Transaction (submittable) | 0 |
| Master | 17 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### Geo

**Business purpose:** ERPNext module `Geo`

| Metric | Count |
|--------|-------|
| DocTypes | 2 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### Integrations

**Business purpose:** ERPNext module `Integrations`

| Metric | Count |
|--------|-------|
| DocTypes | 24 |
| Transaction (submittable) | 0 |
| Master | 18 |
| Single (settings) | 6 |
| Tree | 0 |
| Reports | 0 |
#### Printing

**Business purpose:** ERPNext module `Printing`

| Metric | Count |
|--------|-------|
| DocTypes | 7 |
| Transaction (submittable) | 0 |
| Master | 6 |
| Single (settings) | 1 |
| Tree | 0 |
| Reports | 0 |
#### Website

**Business purpose:** ERPNext module `Website`

| Metric | Count |
|--------|-------|
| DocTypes | 38 |
| Transaction (submittable) | 0 |
| Master | 33 |
| Single (settings) | 5 |
| Tree | 0 |
| Reports | 1 |
**Reports:** Website Analytics

#### Workflow

**Business purpose:** ERPNext module `Workflow`

| Metric | Count |
|--------|-------|
| DocTypes | 9 |
| Transaction (submittable) | 0 |
| Master | 9 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |

### App: ERPNEXT

#### Accounts

**Business purpose:** Financial accounting, invoicing, payments, banking, POS, deferred revenue, dunning

| Metric | Count |
|--------|-------|
| DocTypes | 185 |
| Transaction (submittable) | 27 |
| Master | 146 |
| Single (settings) | 12 |
| Tree | 2 |
| Reports | 52 |

**Depends on:** Setup

**Transaction DocTypes:** Payment Order, Repost Accounting Ledger, Unreconcile Payment, Dunning, Process Subscription, Process Payment Reconciliation, Process Deferred Accounting, Exchange Rate Revaluation, Payment Entry, Bank Guarantee, Payment Request, Sales Invoice, Repost Payment Ledger, Purchase Invoice, Journal Entry, Invoice Discounting, Process Period Closing Voucher, Cost Center Allocation, Period Closing Voucher, POS Opening Entry, Share Transfer, POS Closing Entry, POS Invoice, Bank Transaction, POS Invoice Merge Log, Cashier Closing, Budget

**Tree masters:** Account, Cost Center

**Reports:** Deferred Revenue and Expense, Accounts Receivable, Accounts Payable Summary, Financial Ratios, Sales Payment Summary, TDS Computation Summary, Inactive Sales Items, Received Items To Be Billed, Budget Variance Report, Gross and Net Profit Report, Account Balance, Delivered Items To Be Billed ...

#### Assets

**Business purpose:** ERPNext module `Assets`

| Metric | Count |
|--------|-------|
| DocTypes | 26 |
| Transaction (submittable) | 8 |
| Master | 18 |
| Single (settings) | 0 |
| Tree | 1 |
| Reports | 3 |
**Transaction DocTypes:** Asset Maintenance Log, Asset Value Adjustment, Asset Movement, Asset, Asset Repair, Asset Shift Allocation, Asset Depreciation Schedule, Asset Capitalization

**Tree masters:** Location

**Reports:** Asset Activity, Fixed Asset Register, Asset Maintenance

#### Bulk Transaction

**Business purpose:** ERPNext module `Bulk Transaction`

| Metric | Count |
|--------|-------|
| DocTypes | 2 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### Buying

**Business purpose:** Supplier purchase cycle

| Metric | Count |
|--------|-------|
| DocTypes | 20 |
| Transaction (submittable) | 4 |
| Master | 15 |
| Single (settings) | 1 |
| Tree | 0 |
| Reports | 10 |

**Depends on:** Setup, Stock, Accounts

**Transaction DocTypes:** Supplier Quotation, Request for Quotation, Supplier Scorecard Period, Purchase Order

**Reports:** Procurement Tracker, Supplier Quotation Comparison, Purchase Order Analysis, Purchase Analytics, Subcontracted Raw Materials To Be Transferred, Requested Items to Order and Receive, Subcontracted Item To Be Received, Purchase Order Trends, Subcontract Order Summary, Item-wise Purchase History

#### CRM

**Business purpose:** Presales pipeline and contracts

| Metric | Count |
|--------|-------|
| DocTypes | 27 |
| Transaction (submittable) | 2 |
| Master | 23 |
| Single (settings) | 2 |
| Tree | 0 |
| Reports | 9 |
**Transaction DocTypes:** Contract Fulfilment Checklist, Contract

**Reports:** Lost Opportunity, Lead Owner Efficiency, Sales Pipeline Analytics, Opportunity Summary by Sales Stage, Campaign Efficiency, Lead Conversion Time, Lead Details, Prospects Engaged But Not Converted, First Response Time for Opportunity

#### Communication

**Business purpose:** ERPNext module `Communication`

| Metric | Count |
|--------|-------|
| DocTypes | 2 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### EDI

**Business purpose:** ERPNext module `EDI`

| Metric | Count |
|--------|-------|
| DocTypes | 2 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### ERPNext Integrations

**Business purpose:** ERPNext module `ERPNext Integrations`

| Metric | Count |
|--------|-------|
| DocTypes | 1 |
| Transaction (submittable) | 0 |
| Master | 0 |
| Single (settings) | 1 |
| Tree | 0 |
| Reports | 0 |
#### Maintenance

**Business purpose:** ERPNext module `Maintenance`

| Metric | Count |
|--------|-------|
| DocTypes | 5 |
| Transaction (submittable) | 2 |
| Master | 3 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 1 |
**Transaction DocTypes:** Maintenance Visit, Maintenance Schedule

**Reports:** Maintenance Schedules

#### Manufacturing

**Business purpose:** Production planning and shop floor

| Metric | Count |
|--------|-------|
| DocTypes | 47 |
| Transaction (submittable) | 8 |
| Master | 37 |
| Single (settings) | 2 |
| Tree | 0 |
| Reports | 21 |

**Depends on:** Stock, BOM masters

**Transaction DocTypes:** BOM Creator, BOM Update Log, Sales Forecast, Blanket Order, Production Plan, Work Order, BOM, Job Card

**Reports:** Open Work Orders, Quality Inspection Summary, Production Planning Report, BOM Variance Report, BOM Operations Time, Production Plan Summary, Work Order Summary, Work Order Stock Report, Exponential Smoothing Forecasting, Downtime Analysis, Issued Items Against Work Order, Completed Work Orders ...

#### Portal

**Business purpose:** ERPNext module `Portal`

| Metric | Count |
|--------|-------|
| DocTypes | 2 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
#### Projects

**Business purpose:** ERPNext module `Projects`

| Metric | Count |
|--------|-------|
| DocTypes | 15 |
| Transaction (submittable) | 2 |
| Master | 12 |
| Single (settings) | 1 |
| Tree | 1 |
| Reports | 5 |
**Transaction DocTypes:** Project Update, Timesheet

**Tree masters:** Task

**Reports:** Timesheet Billing Summary, Daily Timesheet Summary, Project Summary, Project wise Stock Tracking, Delayed Tasks Summary

#### Quality Management

**Business purpose:** ERPNext module `Quality Management`

| Metric | Count |
|--------|-------|
| DocTypes | 16 |
| Transaction (submittable) | 0 |
| Master | 16 |
| Single (settings) | 0 |
| Tree | 1 |
| Reports | 1 |
**Tree masters:** Quality Procedure

**Reports:** Review

#### Regional

**Business purpose:** Country-specific compliance helpers

| Metric | Count |
|--------|-------|
| DocTypes | 5 |
| Transaction (submittable) | 0 |
| Master | 5 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 4 |
**Reports:** VAT Audit Report, Electronic Invoice Register, UAE VAT 201, IRS 1099

#### Selling

**Business purpose:** Customer sales cycle before/after invoice

| Metric | Count |
|--------|-------|
| DocTypes | 18 |
| Transaction (submittable) | 3 |
| Master | 13 |
| Single (settings) | 2 |
| Tree | 0 |
| Reports | 23 |

**Depends on:** Setup, Stock, Accounts, CRM

**Transaction DocTypes:** Sales Order, Quotation, Installation Note

**Reports:** Customer Credit Balance, Item-wise Sales History, Territory Target Variance Based On Item Group, Address And Contacts, Sales Partner Transaction Summary, Sales Order Analysis, Sales Person-wise Transaction Summary, Sales Partner Commission Summary, Territory-wise Sales, Customer-wise Item Price, Customers Without Any Sales Transactions, Available Stock for Packing Items ...

#### Setup

**Business purpose:** Implementation wizard and global masters

| Metric | Count |
|--------|-------|
| DocTypes | 40 |
| Transaction (submittable) | 1 |
| Master | 37 |
| Single (settings) | 2 |
| Tree | 8 |
| Reports | 0 |
**Transaction DocTypes:** Transaction Deletion Record

**Tree masters:** Department, Item Group, Sales Person, Territory, Employee, Supplier Group, Customer Group, Company

#### Stock

**Business purpose:** Inventory movement, valuation, batch/serial, reservations, pick/pack/ship

| Metric | Count |
|--------|-------|
| DocTypes | 75 |
| Transaction (submittable) | 15 |
| Master | 55 |
| Single (settings) | 5 |
| Tree | 1 |
| Reports | 49 |

**Depends on:** Setup, Accounts (perpetual inventory)

**Transaction DocTypes:** Stock Entry, Purchase Receipt, Stock Reservation Entry, Shipment, Delivery Trip, Repost Item Valuation, Delivery Note, Stock Closing Entry, Serial and Batch Bundle, Packing Slip, Stock Reconciliation, Quality Inspection, Pick List, Material Request, Landed Cost Voucher

**Tree masters:** Warehouse

**Reports:** Stock Qty vs Serial No Count, Batch Item Expiry Status, Item Shortage Report, Serial and Batch Summary, Warehouse Wise Stock Balance, Available Batch Report, Product Bundle Balance, Stock Analytics, Delayed Item Report, FIFO Queue vs Qty After Transaction Comparison, Items To Be Requested, Item Balance (Simple) ...

#### Subcontracting

**Business purpose:** ERPNext module `Subcontracting`

| Metric | Count |
|--------|-------|
| DocTypes | 13 |
| Transaction (submittable) | 3 |
| Master | 10 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |

**Depends on:** Stock, Manufacturing, Buying

**Transaction DocTypes:** Subcontracting Inward Order, Subcontracting Order, Subcontracting Receipt

#### Support

**Business purpose:** ERPNext module `Support`

| Metric | Count |
|--------|-------|
| DocTypes | 11 |
| Transaction (submittable) | 0 |
| Master | 10 |
| Single (settings) | 1 |
| Tree | 0 |
| Reports | 4 |
**Reports:** Support Hour Distribution, Issue Analytics, First Response Time for Issues, Issue Summary

#### Telephony

**Business purpose:** ERPNext module `Telephony`

| Metric | Count |
|--------|-------|
| DocTypes | 5 |
| Transaction (submittable) | 1 |
| Master | 4 |
| Single (settings) | 0 |
| Tree | 0 |
| Reports | 0 |
**Transaction DocTypes:** Telephony Call Type

#### Utilities

**Business purpose:** ERPNext module `Utilities`

| Metric | Count |
|--------|-------|
| DocTypes | 4 |
| Transaction (submittable) | 0 |
| Master | 2 |
| Single (settings) | 2 |
| Tree | 0 |
| Reports | 1 |
**Reports:** YouTube Interactions


### App: HRMS

#### HR

**Business purpose:** Human resources operations

| Metric | Count |
|--------|-------|
| DocTypes | 117 |
| Transaction (submittable) | 36 |
| Master | 76 |
| Single (settings) | 5 |
| Tree | 1 |
| Reports | 18 |
**Transaction DocTypes:** Employee Referral, Leave Allocation, Full and Final Statement, Leave Policy, Interview, Shift Assignment, Leave Policy Assignment, Training Result, Vehicle Log, Attendance Request, Employee Onboarding, Leave Application, Holiday List Assignment, Training Feedback, Shift Request, Exit Interview, Employee Promotion, Attendance, Leave Encashment, Employee Advance, Employee Transfer, Leave Ledger Entry, Employee Grievance, Job Offer, Expense Claim, Travel Request, Overtime Slip, Compensatory Leave Request, Leave Adjustment, Interview Feedback, Shift Schedule, Training Event, Appraisal, Staffing Plan, Employee Performance Feedback, Employee Separation

**Tree masters:** Goal

**Reports:** Employee Leave Balance, Employee Birthday, Daily Work Summary Replies, Project Profitability, Shift Attendance, Leave Ledger, Appraisal Overview, Unpaid Expense Claim, Employee Exits, Employee Advance Summary, Recruitment Analytics, Employee Hours Utilization Based On Timesheet ...

#### Payroll

**Business purpose:** Compensation and statutory payroll

| Metric | Count |
|--------|-------|
| DocTypes | 43 |
| Transaction (submittable) | 17 |
| Master | 24 |
| Single (settings) | 2 |
| Tree | 0 |
| Reports | 9 |

**Depends on:** HR, Accounts

**Transaction DocTypes:** Employee Other Income, Arrear, Additional Salary, Salary Withholding, Payroll Entry, Payroll Correction, Employee Tax Exemption Proof Submission, Salary Structure, Employee Incentive, Salary Slip, Employee Benefit Application, Gratuity, Salary Structure Assignment, Employee Tax Exemption Declaration, Retention Bonus, Income Tax Slab, Employee Benefit Claim

**Reports:** Salary Register, Professional Tax Deductions, Bank Remittance, Income Tax Deductions, Provident Fund Deductions, Salary Payments via ECS, Accrued Earnings Report, Income Tax Computation, Salary Payments Based On Payment Mode


---

## Workflows

Workflow definitions are **customer-specific** and stored in the database as Frappe **Workflow** DocType (`frappe/workflow/` module). The framework provides:

- `get_workflow_name`, state transitions in `accounts_controller.py`
- Workflow DocTypes: Workflow, Workflow State, Workflow Action Master

Shipped **onboarding** (not workflow): `module_onboarding/` and `onboarding_step/` per module.

---

## Accounting Impact Matrix (Submittable → GL)

| DocType | Module | Posts GL | Primary accounts (typical) |
|---------|--------|----------|----------------------------|
| Sales Invoice | Accounts | Yes | Debtors, Income, Tax; COGS if update_stock |
| Purchase Invoice | Accounts | Yes | Creditors, Stock/Expense, Tax |
| Payment Entry | Accounts | Yes | Bank/Cash ↔ Party |
| Journal Entry | Accounts | Yes | Manual |
| Delivery Note | Stock | Yes* | COGS, Stock (*perpetual + settings) |
| Purchase Receipt | Stock | Yes* | Stock, Received-but-not-billed |
| Stock Entry | Stock | Yes* | Stock accounts by purpose |
| Stock Reconciliation | Stock | Yes | Stock adjustment |
| POS Invoice | Accounts | Yes | Retail GL pattern |
| Asset | Assets | Yes | Fixed asset, CWIP |
| Payroll Entry | HRMS→Payroll | Yes | Via Journal Entry |
| Expense Claim | HR | Yes | Payable, expense |
| Subcontracting Receipt | Subcontracting | Yes | Stock + service |

Study `get_gl_entries()` in each DocType's `.py` file for exact debit/credit logic.

---

## Domain Packs (hooks / setup)

`erpnext/domains/`: **distribution**, **manufacturing**, **retail**, **services** — preset charts and module emphasis during setup wizard.

---

## Tree Views (from hooks.py)

Account, Cost Center, Warehouse, Item Group, Customer Group, Supplier Group, Sales Person, Territory, Department

---

## Full DocType Index

See `_scan_cache.json` in this folder for machine-readable complete lists per module.

---

## Related Curriculum Files

| File | Content |
|------|---------|
| `01-learning-roadmap.md` | Study order |
| `modules/*.md` | Per-module deep guides |
| `business-processes/` | Quote-to-cash, P2P, etc. |
| `accounting-foundation/` | Accounting for developers |
| `developer-guide/` | Frappe/ERPNext internals |
| `PROGRESS.md` | Completion checklist |

**Folder:** `~/Desktop/knowledge_bank/erpnext-mastery/`

