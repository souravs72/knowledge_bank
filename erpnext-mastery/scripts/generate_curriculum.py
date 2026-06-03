#!/usr/bin/env python3
"""Generate ERPNext mastery curriculum from _scan_cache.json (run scan first)."""
import json
import os
import textwrap
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent
CACHE = DOCS / "_scan_cache.json"

MODULE_META = {
    "Setup": {
        "purpose": "Company, masters, defaults, onboarding wizard, and global ERP configuration.",
        "deps": [],
        "difficulty": "Beginner",
        "business": 10,
        "impl": 10,
        "demo": 10,
        "support": 9,
        "accounting": 8,
    },
    "Accounts": {
        "purpose": "General ledger, AR/AP, taxes, payments, banking, subscriptions, POS accounting, period close.",
        "deps": ["Setup"],
        "difficulty": "Advanced",
        "business": 10,
        "impl": 10,
        "demo": 10,
        "support": 10,
        "accounting": 10,
    },
    "Stock": {
        "purpose": "Inventory valuation, warehouses, serial/batch, stock ledger, fulfillment documents.",
        "deps": ["Setup", "Accounts"],
        "difficulty": "Advanced",
        "business": 9,
        "impl": 10,
        "demo": 9,
        "support": 10,
        "accounting": 8,
    },
    "Buying": {
        "purpose": "Procure-to-pay: RFQ, supplier quotes, PO, link to receipt and purchase invoice.",
        "deps": ["Setup", "Stock", "Accounts"],
        "difficulty": "Intermediate",
        "business": 9,
        "impl": 9,
        "demo": 8,
        "support": 9,
        "accounting": 8,
    },
    "Selling": {
        "purpose": "Quote-to-cash: quotation, sales order, delivery, sales invoice, pricing rules.",
        "deps": ["Setup", "Stock", "Accounts", "CRM"],
        "difficulty": "Intermediate",
        "business": 10,
        "impl": 10,
        "demo": 10,
        "support": 9,
        "accounting": 9,
    },
    "CRM": {
        "purpose": "Leads, opportunities, campaigns, contracts — presales pipeline.",
        "deps": ["Setup"],
        "difficulty": "Beginner",
        "business": 8,
        "impl": 7,
        "demo": 9,
        "support": 6,
        "accounting": 3,
    },
    "Manufacturing": {
        "purpose": "BOM, work orders, job cards, production planning, subcontracting integration.",
        "deps": ["Stock", "Buying", "Selling"],
        "difficulty": "Advanced",
        "business": 7,
        "impl": 6,
        "demo": 6,
        "support": 7,
        "accounting": 7,
    },
    "Subcontracting": {
        "purpose": "Outsourced manufacturing: subcontract orders and receipts with supplied materials.",
        "deps": ["Stock", "Manufacturing", "Buying"],
        "difficulty": "Advanced",
        "business": 5,
        "impl": 4,
        "demo": 4,
        "support": 5,
        "accounting": 6,
    },
    "Projects": {
        "purpose": "Project costing, timesheets, billing, profitability.",
        "deps": ["Accounts", "Selling", "Stock"],
        "difficulty": "Intermediate",
        "business": 6,
        "impl": 6,
        "demo": 5,
        "support": 6,
        "accounting": 7,
    },
    "Assets": {
        "purpose": "Fixed asset register, depreciation schedules, movement, repairs, capitalization.",
        "deps": ["Accounts"],
        "difficulty": "Intermediate",
        "business": 7,
        "impl": 6,
        "demo": 5,
        "support": 6,
        "accounting": 9,
    },
    "Quality Management": {
        "purpose": "Quality procedures, goals, reviews, non-conformance, feedback templates.",
        "deps": ["Stock", "Manufacturing"],
        "difficulty": "Intermediate",
        "business": 5,
        "impl": 4,
        "demo": 3,
        "support": 4,
        "accounting": 2,
    },
    "Support": {
        "purpose": "Issues, SLAs, service level agreements, warranty.",
        "deps": ["CRM", "Selling"],
        "difficulty": "Beginner",
        "business": 6,
        "impl": 5,
        "demo": 5,
        "support": 8,
        "accounting": 2,
    },
    "Maintenance": {
        "purpose": "Equipment maintenance schedules and visits.",
        "deps": ["Assets", "Support"],
        "difficulty": "Intermediate",
        "business": 4,
        "impl": 3,
        "demo": 2,
        "support": 3,
        "accounting": 3,
    },
    "Regional": {
        "purpose": "Country-specific tax, address templates, compliance reports (not India GST in core v14+).",
        "deps": ["Accounts", "Selling", "Buying"],
        "difficulty": "Advanced",
        "business": 8,
        "impl": 9,
        "demo": 6,
        "support": 8,
        "accounting": 9,
    },
    "EDI": {
        "purpose": "Electronic data interchange code lists for standardized item/customer codes.",
        "deps": ["Selling", "Buying"],
        "difficulty": "Advanced",
        "business": 3,
        "impl": 2,
        "demo": 1,
        "support": 2,
        "accounting": 1,
    },
    "Portal": {
        "purpose": "Customer/supplier portal access to orders and invoices.",
        "deps": ["Selling", "Buying"],
        "difficulty": "Beginner",
        "business": 5,
        "impl": 5,
        "demo": 4,
        "support": 4,
        "accounting": 1,
    },
    "Utilities": {
        "purpose": "Rename tools, video settings, bulk helpers.",
        "deps": ["Setup"],
        "difficulty": "Beginner",
        "business": 2,
        "impl": 3,
        "demo": 1,
        "support": 5,
        "accounting": 1,
    },
    "Bulk Transaction": {
        "purpose": "Process many documents in one background job.",
        "deps": ["Stock", "Accounts"],
        "difficulty": "Intermediate",
        "business": 3,
        "impl": 4,
        "demo": 2,
        "support": 4,
        "accounting": 5,
    },
    "Communication": {
        "purpose": "ERPNext extensions to communication medium types.",
        "deps": ["CRM"],
        "difficulty": "Beginner",
        "business": 3,
        "impl": 2,
        "demo": 2,
        "support": 3,
        "accounting": 0,
    },
    "Telephony": {
        "purpose": "Call logging integration with CRM.",
        "deps": ["CRM"],
        "difficulty": "Beginner",
        "business": 3,
        "impl": 2,
        "demo": 2,
        "support": 3,
        "accounting": 0,
    },
    "ERPNext Integrations": {
        "purpose": "Third-party integration settings (e.g. payment/plaid legacy).",
        "deps": ["Accounts"],
        "difficulty": "Intermediate",
        "business": 4,
        "impl": 5,
        "demo": 3,
        "support": 5,
        "accounting": 4,
    },
    "HR": {
        "purpose": "Employee lifecycle, attendance, leave, recruitment, expenses, performance.",
        "deps": ["Setup"],
        "difficulty": "Intermediate",
        "business": 8,
        "impl": 7,
        "demo": 7,
        "support": 8,
        "accounting": 5,
    },
    "Payroll": {
        "purpose": "Salary structures, payroll entry, salary slips, statutory deductions.",
        "deps": ["HR", "Accounts"],
        "difficulty": "Advanced",
        "business": 8,
        "impl": 7,
        "demo": 6,
        "support": 8,
        "accounting": 8,
    },
}

FRAPPE_MODULE_META = {
    "Core": "Framework: DocType, permissions, files, scheduler, system settings.",
    "Desk": "Desk UI: workspaces, list views, dashboards, notifications.",
    "Workflow": "Workflow states and transitions on any DocType.",
    "Website": "Web pages, blogs, web forms, portal routing.",
    "Email": "Email accounts, templates, newsletters.",
    "Contacts": "Contact and address linked to parties.",
    "Integrations": "OAuth, webhooks, Google/other integrations.",
    "Printing": "Print formats, letter heads.",
    "Automation": "Assignment rules, auto repeat, milestones.",
    "Custom": "Custom fields, client scripts at framework level.",
    "Geo": "Countries and currencies.",
}

GL_DOCTYPES = {
    "Sales Invoice": "Debit Debtors, Credit Income & Tax; stock: COGS/Stock if update_stock.",
    "Purchase Invoice": "Debit Stock/Expense & Tax, Credit Creditors.",
    "Payment Entry": "Bank/Cash vs Debtors/Creditors; advance handling.",
    "Journal Entry": "Manual GL; all account types.",
    "Delivery Note": "COGS and Stock (perpetual inventory) when billed or on delivery per settings.",
    "Purchase Receipt": "Stock Received but Not Billed vs Stock In Hand.",
    "Stock Entry": "Material transfer/consumption/manufacture GL via stock_controller.",
    "Stock Reconciliation": "Adjustment to stock and expense/stock adjustment account.",
    "POS Invoice": "Same as Sales Invoice with POS-specific accounts.",
    "Asset": "Fixed asset capitalization; depreciation via schedules.",
    "Payroll Entry": "Salary expense and payable accounts via Journal Entry.",
    "Expense Claim": "Payable to employee; expense accounts by claim type.",
}


def slug(name):
    return name.lower().replace(" ", "-").replace("&", "and")


def load_cache():
    with open(CACHE) as f:
        return json.load(f)


def classify_doctypes(doctypes):
    masters, transactions, singles, trees = [], [], [], []
    for d in doctypes:
        if d["submittable"]:
            transactions.append(d["name"])
        elif d["single"]:
            singles.append(d["name"])
        elif d["tree"]:
            trees.append(d["name"])
        else:
            masters.append(d["name"])
    return sorted(masters), sorted(transactions), sorted(singles), sorted(trees)


def module_guide(app, module, info):
    meta = MODULE_META.get(module, {})
    masters, transactions, singles, trees = classify_doctypes(info["doctypes"])
    reports = sorted(r["name"] for r in info.get("reports", []))
    folder = {
        "Accounts": "accounts",
        "Stock": "stock",
        "Selling": "selling",
        "Buying": "buying",
        "CRM": "crm",
        "Manufacturing": "manufacturing",
        "Setup": "setup",
        "HR": "hr",
        "Payroll": "payroll",
    }.get(module, slug(module))

    src = f"apps/{app}/{app if app != 'erpnext' else 'erpnext'}/{folder}/"
    if app == "hrms":
        src = f"apps/hrms/hrms/{folder}/"
    elif app == "frappe":
        src = f"apps/frappe/frappe/{slug(module)}/"

    gl_notes = "\n".join(
        f"- **{k}**: {v}" for k, v in GL_DOCTYPES.items() if k.split()[0] in str(transactions)
    ) or "- See Accounts module for GL; this module may not post GL directly."

    return f"""# {module} Module

> **Source scan**: `{src}`  
> **App**: {app} | **DocTypes**: {len(info['doctypes'])} | **Submittable**: {len(transactions)} | **Reports**: {len(reports)}

## Business Overview

{meta.get('purpose', 'Module documented from installed source tree.')}

Real businesses use this area to run day-to-day processes that depend on accurate master data and submitted transactions.

## Concepts

| Concept | ERPNext meaning |
|---------|-----------------|
| DocType | Database table + form + permissions + controller (`{module}` module in code) |
| Submit | `docstatus=1`; triggers stock ledger / GL per controller |
| Cancel | Reverses ledger entries where implemented |
| Link | Foreign key between documents (e.g. SO → DN → SI) |
| Company | All transactions scoped to a Company |

## Master Data

### Tree masters
{chr(10).join('- ' + t for t in trees) or '- (none in this module)'}

### Setup / singles
{chr(10).join('- ' + s for s in singles[:40])}
{f'- ... and {len(singles)-40} more singles' if len(singles) > 40 else ''}

### Other masters ({len(masters)})
{chr(10).join('- ' + m for m in masters[:60])}
{f'- ... and {len(masters)-60} more' if len(masters) > 60 else ''}

## Transactions

Submittable DocTypes ({len(transactions)}):

{chr(10).join('- ' + t for t in transactions)}

## Workflow

Typical implementation order:

1. Complete **Setup** and **Accounts** masters for the company.
2. Create masters listed above.
3. Run submittable transactions; use **Amend** or **Cancel** only with understanding of ledger impact.
4. Reconcile using module **Reports** below.

Workflow definitions in ERPNext are stored in Frappe **Workflow** DocType (database), not shipped as JSON in this repo path. Configure per customer after UAT.

## Accounting Impact

{gl_notes}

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

1. Open **{module}** workspace (if present) from Desk.
2. Show one master (e.g. first in Master Data list) and explain fields tied to customer process.
3. Create draft → validate mandatory links → **Submit**.
4. Open **Stock Ledger** / **General Ledger** / **Trial Balance** (as applicable) to prove system impact.
5. Show top report: **{reports[0] if reports else 'Module list view'}**.

## Troubleshooting

| Symptom | Likely cause | Where to look |
|---------|--------------|---------------|
| Cannot submit | Validation in `*.py` `validate` | `doctype/<name>/<name>.py` |
| Wrong balance | Cancelled doc not reversed, or repost pending | GL Entry, Repost * tools |
| Missing button | Role permission / workflow state | Role Permission Manager, Workflow |
| Report empty | Filters, company, date range | Report `.py` execute() |

## Database Tables

Frappe stores data in `tab<DocType Name>` (spaces → underscores). Child tables: `tab<Child DocType>` with `parent` / `parenttype` / `parentfield`.

Key DocTypes in this module: {', '.join((transactions + masters)[:15])}{'...' if len(transactions)+len(masters) > 15 else ''}.

## Source Code Walkthrough

| Path | Purpose |
|------|---------|
| `{src}doctype/` | DocType JSON + Python controllers |
| `{src}report/` | Script/Query reports |
| `{src}workspace/` | Desk workspaces |
| `erpnext/hooks.py` | Global hooks, treeviews, boot |
| `erpnext/controllers/` | Shared transaction logic |

## Interview Questions

1. Which DocTypes in **{module}** are submittable and what business event does each represent?
2. What modules must be configured before go-live for **{module}**?
3. How does cancel/amend affect stock and GL for this module?
4. Name three reports you would use in hypercare for **{module}**.
5. Where would you add a custom field vs a client script vs server script?

## Developer Notes

- Extend via **Custom Field** + **Client Script** for UI; **Server Script** / custom app for server validation.
- Override whitelisted methods via `hooks.py` `override_whitelisted_methods`.
- `extend_doctype_class` in hooks for class overrides (see Address example in hooks).
- Patches in `erpnext/patches/` show migration history for this domain.

## Reports ({len(reports)})

{chr(10).join('- ' + r for r in reports) if reports else '- (no module reports in source tree)'}

---
*Generated from local bench scan. Re-run `docs/scripts/generate_curriculum.py` after app upgrades.*
"""


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Wrote {path}")


def main():
    data = load_cache()
    modules_dir = DOCS / "modules"
    modules_dir.mkdir(parents=True, exist_ok=True)

    for mod, info in data["erpnext"].items():
        write(modules_dir / f"{slug(mod)}.md", module_guide("erpnext", mod, info))

    for mod, info in data["hrms"].items():
        write(modules_dir / f"{slug(mod)}.md", module_guide("hrms", mod, info))

    for mod, info in data["frappe"].items():
        masters, transactions, singles, trees = classify_doctypes(info["doctypes"])
        write(
            modules_dir / f"frappe-{slug(mod)}.md",
            f"# Frappe — {mod}\n\n{FRAPPE_MODULE_META.get(mod, 'Framework module.')}\n\n"
            f"DocTypes: {len(info['doctypes'])} | Reports: {len(info.get('reports', []))}\n\n"
            f"## Masters ({len(masters)})\n" + "\n".join(f"- {m}" for m in masters[:80])
            + (f"\n... +{len(masters)-80}" if len(masters) > 80 else "")
            + f"\n\n## Singles ({len(singles)})\n" + "\n".join(f"- {s}" for s in singles[:30])
            + f"\n\n## Reports\n" + "\n".join(
                f"- {r['name']} ({r.get('report_type')})" for r in info.get("reports", [])
            ),
        )

    print("Module guides done.")


if __name__ == "__main__":
    main()
