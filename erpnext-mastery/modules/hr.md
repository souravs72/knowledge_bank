# HR Module

> **Source scan**: `apps/hrms/hrms/hr/`  
> **App**: hrms | **DocTypes**: 117 | **Submittable**: 36 | **Reports**: 18

## Business Overview

Employee lifecycle, attendance, leave, recruitment, expenses, performance.

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`HR` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
- Goal

### Setup / singles
- Employee Attendance Tool
- HR Settings
- Leave Control Panel
- Shift Assignment Tool
- Upload Attendance


### Other masters (75)
- Appointment Letter
- Appointment Letter Template
- Appointment Letter content
- Appraisal Cycle
- Appraisal Goal
- Appraisal KRA
- Appraisal Template
- Appraisal Template Goal
- Appraisee
- Daily Work Summary
- Daily Work Summary Group
- Daily Work Summary Group User
- Department Approver
- Designation Skill
- Earned Leave Schedule
- Employee Boarding Activity
- Employee Checkin
- Employee Feedback Criteria
- Employee Feedback Rating
- Employee Grade
- Employee Health Insurance
- Employee Onboarding Template
- Employee Property History
- Employee Separation Template
- Employee Skill
- Employee Skill Map
- Employee Training
- Employment Type
- Expected Skill Set
- Expense Claim Account
- Expense Claim Advance
- Expense Claim Detail
- Expense Claim Type
- Expense Taxes and Charges
- Full and Final Asset
- Full and Final Outstanding Statement
- Grievance Type
- Identification Document Type
- Interest
- Interview Detail
- Interview Type
- Interviewer
- Job Applicant
- Job Applicant Source
- Job Offer Term
- Job Offer Term Template
- Job Opening
- Job Opening Template
- Job Requisition
- KRA
- Leave Block List
- Leave Block List Allow
- Leave Block List Date
- Leave Period
- Leave Policy Detail
- Leave Type
- Offer Term
- Overtime Details
- Overtime Salary Component
- Overtime Type
- ... and 15 more

## Transactions

Submittable DocTypes (36):

- Appraisal
- Attendance
- Attendance Request
- Compensatory Leave Request
- Employee Advance
- Employee Grievance
- Employee Onboarding
- Employee Performance Feedback
- Employee Promotion
- Employee Referral
- Employee Separation
- Employee Transfer
- Exit Interview
- Expense Claim
- Full and Final Statement
- Holiday List Assignment
- Interview
- Interview Feedback
- Job Offer
- Leave Adjustment
- Leave Allocation
- Leave Application
- Leave Encashment
- Leave Ledger Entry
- Leave Policy
- Leave Policy Assignment
- Overtime Slip
- Shift Assignment
- Shift Request
- Shift Schedule
- Staffing Plan
- Training Event
- Training Feedback
- Training Result
- Travel Request
- Vehicle Log

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

- **Expense Claim**: Payable to employee; expense accounts by claim type.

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

1. Open **HR** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **Appraisal Overview**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: Appraisal, Attendance, Attendance Request, Compensatory Leave Request, Employee Advance, Employee Grievance, Employee Onboarding, Employee Performance Feedback, Employee Promotion, Employee Referral, Employee Separation, Employee Transfer, Exit Interview, Expense Claim, Full and Final Statement....

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `apps/hrms/hrms/hr/doctype/` | DocType JSON + Python controllers |
| `apps/hrms/hrms/hr/report/` | Script/Query reports |
| `apps/hrms/hrms/hr/workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **HR** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **HR**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **HR**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports (18)

- Appraisal Overview
- Daily Work Summary Replies
- Employee Advance Summary
- Employee Analytics
- Employee Birthday
- Employee Exits
- Employee Hours Utilization Based On Timesheet
- Employee Information
- Employee Leave Balance
- Employee Leave Balance Summary
- Employees working on a holiday
- Leave Ledger
- Monthly Attendance Sheet
- Project Profitability
- Recruitment Analytics
- Shift Attendance
- Unpaid Expense Claim
- Vehicle Expenses

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
