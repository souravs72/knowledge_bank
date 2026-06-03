# ERPNext Learning Roadmap

> Ordered for **implementations**, **demos**, **support**, and **accounting depth** — not alphabetically.  
> Source: `apps/erpnext`, `apps/hrms`, `apps/frappe` on your bench.

---

## How to Use This Roadmap

1. Complete each **phase** before moving on; phases build on GL and stock truth.
2. For each module, read `docs/modules/<module>.md` and reproduce flows on a **training site**.
3. Track completion in `docs/PROGRESS.md`.
4. India GST: plan separate study of **India Compliance** app (not in core ERPNext v14+).

---

## Phase 0 — Environment & Framework (Week 1)

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 1 | Frappe Core | DocType, permissions, API — without this you cannot debug | Linux, SQL basics | Intermediate | 6 | 10 |
| 2 | Frappe Desk | Workspaces, list views — daily user experience | Core | Beginner | 5 | 8 |
| 3 | Frappe Workflow | Approval flows on transactions | Core, Desk | Intermediate | 7 | 8 |

**Outcome:** Create a custom DocType, role, and workflow on a test site.

---

## Phase 1 — Foundation (Week 2–3) — *Highest implementation priority*

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 4 | Setup | Company, FY, COA, defaults — wrong setup = wrong everything | Frappe Core | Beginner | 10 | 10 |
| 5 | Accounts (basics) | Chart of accounts, cost centers, payment terms | Setup | Intermediate | 10 | 10 |
| 6 | Stock (masters) | Item, UOM, warehouse, valuation — inventory truth | Setup, Accounts COA | Intermediate | 9 | 10 |
| 7 | Selling (masters) | Customer, price list, territory | Setup, Stock Item | Beginner | 9 | 9 |
| 8 | Buying (masters) | Supplier, purchase taxes template | Setup, Stock Item | Beginner | 8 | 9 |

**Outcome:** Pharma-style company skeleton (see `docs/project/pharma-implementation.md`).

---

## Phase 2 — Quote-to-Cash & Procure-to-Pay (Week 4–5) — *Best for demos*

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 9 | CRM | Lead → Opportunity — presales demos | Setup | Beginner | 8 | 7 |
| 10 | Selling (transactions) | Quotation, SO — core revenue demo | CRM, Stock, Accounts | Intermediate | 10 | 10 |
| 11 | Stock (fulfillment) | DN, Pick List, delivery logistics | Selling SO | Intermediate | 9 | 10 |
| 12 | Accounts (AR) | Sales Invoice, Payment Entry | Selling, Stock | Advanced | 10 | 10 |
| 13 | Buying (transactions) | PO, supplier quotation | Stock, Accounts | Intermediate | 9 | 9 |
| 14 | Stock (inbound) | Purchase Receipt, MR | Buying PO | Intermediate | 9 | 10 |
| 15 | Accounts (AP) | Purchase Invoice, payment | Buying, Stock | Advanced | 10 | 10 |

**Outcome:** Run full **Quote-to-Cash** and **Procure-to-Pay** without stock/GL mismatch.

---

## Phase 3 — Accounting Mastery (Week 6) — *Support tickets & finance teams*

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 16 | `docs/accounting-foundation/` | Debit/credit, TB, P&L, BS — your stated gap | Phase 2 | Advanced | 10 | 10 |
| 17 | Accounts (advanced) | JE, PE reconcile, deferred revenue, dimensions | Foundation docs | Advanced | 9 | 9 |
| 18 | Accounts (POS) | POS Invoice, Opening/Closing Entry | Selling, Accounts | Intermediate | 7 | 7 |
| 19 | Accounts (period close) | Period Closing Voucher, frozen accounts | All postings | Advanced | 8 | 8 |

**Outcome:** Trace any voucher to **GL Entry** and financial statements.

---

## Phase 4 — Inventory Depth (Week 7) — *#1 support category*

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 20 | Stock (advanced) | Batch, serial, repost, reservation, LCV | Phase 2–3 | Advanced | 9 | 10 |
| 21 | Bulk Transaction | Mass cancel/submit patterns | Stock, Accounts | Intermediate | 3 | 4 |

**Outcome:** Fix stock mismatch using Stock Ledger vs Bin vs Batch ledger.

---

## Phase 5 — HR & Payroll (Week 8)

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 22 | HR | Employee, attendance, leave, expense claim | Setup | Intermediate | 8 | 7 |
| 23 | Payroll | Salary structure, payroll entry, slips | HR, Accounts | Advanced | 8 | 7 |

**Outcome:** One payroll cycle with GL journal trace.

---

## Phase 6 — Manufacturing & Assets (Week 9–10)

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 24 | Manufacturing | BOM, WO, job card — factory demos | Stock | Advanced | 7 | 6 |
| 25 | Subcontracting | Contract manufacturing | Mfg, Buying | Advanced | 5 | 4 |
| 26 | Assets | Capitalization, depreciation | Accounts | Intermediate | 7 | 6 |
| 27 | Quality Management | QMS for regulated industries | Stock, Mfg | Intermediate | 5 | 4 |

---

## Phase 7 — Secondary Modules (Week 11)

| Order | Module | Why it matters | Prerequisites | Difficulty | Business | Implementation |
|-------|--------|----------------|---------------|------------|----------|----------------|
| 28 | Projects | Services firms, timesheet billing | Accounts, Selling | Intermediate | 6 | 6 |
| 29 | Support | Helpdesk / issues | CRM | Beginner | 6 | 5 |
| 30 | Maintenance | Plant maintenance | Assets | Intermediate | 4 | 3 |
| 31 | Regional | UAE/US/VAT reports; India → separate app | Accounts | Advanced | 8 | 9 |
| 32 | Portal + Website | Customer self-service | Selling | Beginner | 5 | 5 |
| 33 | EDI, Telephony, Communication | Niche integrations | CRM | Advanced | 3 | 2 |

---

## Phase 8 — Consultant & Support (Week 12+)

| Order | Resource | Why it matters |
|-------|----------|----------------|
| 34 | `docs/consultant-playbook/` | Discovery, UAT, go-live |
| 35 | `docs/support-engineer/` | Ticket RCA patterns |
| 36 | `docs/developer-guide/` | Custom apps, hooks, reports |
| 37 | `docs/exams/` | Self-assessment |
| 38 | `docs/project/pharma-implementation.md` | Capstone |

---

## Modules Not in Core (plan separately)

| Topic | Status on your bench |
|-------|----------------------|
| India GST / e-Invoice | Use **india_compliance** app (removed from core v14) |
| Healthcare / Education | Not in `erpnext/modules.txt` — separate Frappe apps |
| Subscription billing | `Process Subscription` in Accounts; not full SaaS module |
| Payments gateway | `payments` app installed separately |

---

## Difficulty Legend

- **Beginner:** Masters and navigation only
- **Intermediate:** Submittable chains, one module GL
- **Advanced:** Cross-module reconciliation, manufacturing, payroll, regional tax

---

## Recommended Daily Schedule (12-week)

| Week | Focus |
|------|-------|
| 1 | Frappe + Setup |
| 2 | Accounts + Stock masters |
| 3 | Selling + Buying transactions |
| 4 | CRM + full Q2C |
| 5 | Full P2P + returns |
| 6 | Accounting foundation docs + reconciliation |
| 7 | Batch/serial/repost |
| 8 | HR + Payroll |
| 9 | Manufacturing |
| 10 | Assets + Quality |
| 11 | Projects + Support + Regional |
| 12 | Playbooks + exams + pharma capstone |
