# ERPNext Accounting Module — Complete Beginner-to-Pro Guide

> **Based on:** Your local ERPNext codebase at `~/Desktop/old-bench/apps/erpnext`  
> **Official docs:** [ERPNext Accounts Manual](https://docs.erpnext.com/docs/user/manual/en/accounts)  
> **Free course:** [Frappe School — ERPNext Accounting](https://school.frappe.io/lms/courses/erpnext-accounting)

---

## Table of Contents

1. [What Is Accounting? (Zero Knowledge Start)](#1-what-is-accounting-zero-knowledge-start)
2. [How ERPNext Implements Accounting](#2-how-erpnext-implements-accounting)
3. [Module Map — Where Everything Lives](#3-module-map--where-everything-lives)
4. [Setup & Masters (Do This First)](#4-setup--masters-do-this-first)
5. [Chart of Accounts — The Foundation](#5-chart-of-accounts--the-foundation)
6. [Core Transactions](#6-core-transactions)
7. [Receivables (Money Customers Owe You)](#7-receivables-money-customers-owe-you)
8. [Payables (Money You Owe Suppliers)](#8-payables-money-you-owe-suppliers)
9. [Banking & Reconciliation](#9-banking--reconciliation)
10. [Taxes in ERPNext](#10-taxes-in-erpnext)
11. [Cost Centers, Budgets & Dimensions](#11-cost-centers-budgets--dimensions)
12. [Multi-Currency Accounting](#12-multi-currency-accounting)
13. [Financial Reports Explained](#13-financial-reports-explained)
14. [Opening Balances & Period Closing](#14-opening-balances--period-closing)
15. [Advanced Topics](#15-advanced-topics)
16. [Complete Glossary of Terms](#16-complete-glossary-of-terms)
17. [Hands-On Learning Path (Beginner → Pro)](#17-hands-on-learning-path-beginner--pro)
18. [Quick Reference Cheat Sheets](#18-quick-reference-cheat-sheets)
19. [Part 2 — Practical Workbook (Separate File)](#19-part-2--practical-workbook-separate-file)

---

> **Part 2 is ready:** [ERPNext-Accounting-Workbook-Part2.md](./ERPNext-Accounting-Workbook-Part2.md) — scenarios A–G, UI walkthroughs, exercises with answers, and pro self-test.

---

## 1. What Is Accounting? (Zero Knowledge Start)

### 1.1 The Simple Idea

**Accounting** is the language of business. It answers three questions:

| Question | What it means |
|----------|---------------|
| **What do we own?** | Cash, inventory, equipment, money owed to us |
| **What do we owe?** | Loans, supplier bills, taxes payable |
| **Did we make profit?** | Income minus expenses |

Every business transaction — selling a product, paying rent, buying raw material — gets **recorded** so you can answer these questions at any time.

### 1.2 Double-Entry Bookkeeping (The Core Rule)

ERPNext uses **double-entry accounting**. This is not optional — it is how the system works internally.

**Rule:** Every transaction affects **at least two accounts**, and:

```
Total Debits = Total Credits
```

Think of it like a scale that must always balance.

#### What are Debit and Credit?

These are **not** "good" or "bad." They are directions of money flow in the accounting system.

| Term | Simple meaning | Real-world analogy |
|------|----------------|-------------------|
| **Debit (Dr)** | Left side of the ledger | Money/assets coming **in** to an account (depends on account type) |
| **Credit (Cr)** | Right side of the ledger | Money/assets going **out** of an account (depends on account type) |

**Mnemonic for beginners:**

| Account Type | Debit increases | Credit increases |
|--------------|-----------------|------------------|
| **Assets** (Cash, Bank, Debtors) | ✅ | ❌ |
| **Expenses** (Rent, Salary) | ✅ | ❌ |
| **Liabilities** (Creditors, Loans) | ❌ | ✅ |
| **Income** (Sales, Service) | ❌ | ✅ |
| **Equity** (Owner's capital) | ❌ | ✅ |

#### Example: You sell goods for ₹10,000 (customer will pay later)

| Account | Debit | Credit | Why |
|---------|-------|--------|-----|
| Debtors (Receivable) | ₹10,000 | | Customer owes you → Asset increases |
| Sales (Income) | | ₹10,000 | You earned revenue |

#### Example: Customer pays ₹10,000 cash

| Account | Debit | Credit | Why |
|---------|-------|--------|-----|
| Cash/Bank | ₹10,000 | | Cash increases (Asset) |
| Debtors | | ₹10,000 | Customer no longer owes you |

### 1.3 Key Business Documents (Non-ERP Terms)

| Document | Who creates it | Meaning |
|----------|----------------|---------|
| **Quotation** | You → Customer | Price offer (not accounting yet) |
| **Sales Order** | You → Customer | Confirmed order (may not affect accounts) |
| **Invoice / Bill** | You → Customer | Legal demand for payment — **creates accounting entry** |
| **Receipt** | Proof of payment | Money received |
| **Purchase Order** | You → Supplier | Order placed |
| **Purchase Invoice / Bill** | Supplier → You | You owe money — **creates accounting entry** |
| **Credit Note** | You → Customer | Reduces what customer owes (return/discount) |
| **Debit Note** | Supplier → You OR You → Customer | Adjusts amount owed |

### 1.4 Financial Statements (The End Goal)

| Statement | Answers | ERPNext Report |
|-----------|---------|----------------|
| **Balance Sheet** | What we own vs what we owe **right now** | Balance Sheet |
| **Profit & Loss (P&L)** | Did we make profit **over a period**? | Profit and Loss Statement |
| **Cash Flow** | Where did cash actually move? | Cash Flow |
| **Trial Balance** | Are debits = credits? List all account balances | Trial Balance |

**Balance Sheet equation (always true):**

```
Assets = Liabilities + Equity
```

**P&L logic:**

```
Net Profit = Total Income − Total Expenses
```

Net profit flows into Equity (Retained Earnings) on the Balance Sheet.

---

## 2. How ERPNext Implements Accounting

From your local codebase (`erpnext/accounts/README.md`):

> *Accounts module contains masters and transactions to manage a traditional double entry accounting system.*

### 2.1 The Three Main Transaction Types

ERPNext's official documentation defines accounting around three entry points:

| Transaction | ERPNext DocType | Purpose |
|-------------|-----------------|---------|
| Bills to customers | **Sales Invoice** | Record income + customer receivable |
| Bills from suppliers | **Purchase Invoice** | Record expense/asset + supplier payable |
| Everything else | **Journal Entry** | Adjustments, depreciation, salaries, bank transfers, etc. |

**Payment Entry** is a specialized, user-friendly document that also creates accounting entries — mainly for receiving/making payments against invoices.

### 2.2 Where Entries Are Stored

```
┌─────────────────────────────────────────────────────────────┐
│  You create: Sales Invoice / Purchase Invoice /            │
│              Journal Entry / Payment Entry                   │
└──────────────────────────┬──────────────────────────────────┘
                           │ On Submit
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  GL Entry (General Ledger Entry)                             │
│  → Every debit/credit line stored here                       │
│  → ALL financial reports are generated from GL Entry         │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼ (for Receivable/Payable accounts)
┌─────────────────────────────────────────────────────────────┐
│  Payment Ledger Entry                                        │
│  → Tracks outstanding amounts per invoice & party             │
│  → Used for payment reconciliation                           │
└─────────────────────────────────────────────────────────────┘
```

**GL Entry fields** (from `gl_entry.json`): posting date, account, debit, credit, party, voucher type/no, cost center, project, fiscal year, against voucher, etc.

**Payment Ledger design** (from codebase):

Instead of tracking debit/credit separately for party accounts, ERPNext stores an `amount` (+ve or −ve) linked to `against_voucher_no`.

**Example — Invoice ₹100, partial payment ₹80:**

| voucher_no | against_voucher_no | amount |
|------------|--------------------|--------|
| SINV-01 | SINV-01 | +100 |
| PAY-01 | SINV-01 | −80 |

**Outstanding = Sum of amounts for SINV-01 = ₹20**

### 2.3 Document Lifecycle in ERPNext

Every accounting document follows:

```
Draft (docstatus=0) → Submit (docstatus=1) → [Cancel (docstatus=2)]
```

- **Draft:** No GL entries created. You can edit freely.
- **Submit:** GL entries are created. Books are updated.
- **Cancel:** Reverses GL entries (creates opposite entries or marks cancelled depending on settings).

> **Important (v13+):** ERPNext has an **Immutable Ledger** option in Accounts Settings. Once enabled, you cannot easily delete/cancel old entries — this is for audit compliance.

### 2.4 Parties

A **Party** is anyone you transact with financially:

| Party Type | Master DocType | Account Type |
|------------|----------------|--------------|
| Customer | Customer | Receivable (Debtors) |
| Supplier | Supplier | Payable (Creditors) |
| Employee | Employee | Payable (for expense claims, salary) |

Each party is linked to a **Receivable** or **Payable** account in the Chart of Accounts.

---

## 3. Module Map — Where Everything Lives

ERPNext organizes Accounting into **workspaces** (from `accounting.json`, `receivables.json`, `payables.json`, `financial_reports.json`):

### 3.1 Accounting (Main Workspace)

**Shortcuts:** Chart of Accounts, Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Accounts Receivable, General Ledger, Trial Balance

**Cards:**

| Card | Contains |
|------|----------|
| Accounting Masters | Company, Chart of Accounts, Accounts Settings, Fiscal Year, Finance Book, Payment Term |
| Payments | Payment Entry, Journal Entry, Journal Entry Template, Mode of Payment |
| Tax Masters | Sales/Purchase Tax Templates, Item Tax Template, Tax Rule, Tax Withholding |
| Cost Center & Budgeting | Cost Center, Budget, Accounting Dimension |
| Multi Currency | Currency, Currency Exchange, Exchange Rate Revaluation |
| Banking | Bank, Bank Account, Bank Clearance, Bank Reconciliation Tool |
| Opening and Closing | Opening Invoice Tool, COA Importer, Period Closing Voucher |
| Subscription Management | Subscription Plan, Subscription |
| Share Management | Shareholder, Share Transfer (for companies with shares) |

### 3.2 Receivables Workspace

Customer-facing: Sales Invoice, POS Invoice, Payment Entry, Payment Reconciliation, Dunning, Accounts Receivable reports.

### 3.3 Payables Workspace

Supplier-facing: Purchase Invoice, Payment Entry, Payment Reconciliation, Accounts Payable reports.

### 3.4 Financial Reports Workspace

| Category | Reports |
|----------|---------|
| Ledgers | General Ledger, Customer Ledger Summary, Supplier Ledger Summary |
| Financial Statements | Trial Balance, P&L, Balance Sheet, Cash Flow, Consolidated Financial Statement |
| Profitability | Gross Profit, Profitability Analysis |
| Other | Sales/Purchase Register, Payment Ledger, etc. |

### 3.5 Recommended Onboarding Order

From `module_onboarding/accounts/accounts.json`:

1. Chart of Accounts
2. Setup Taxes
3. Accounts Settings
4. Cost Centers for Report and Budgeting
5. Create Your First Purchase Invoice
6. Updating Opening Balances
7. Financial Statements

---

## 4. Setup & Masters (Do This First)

### 4.1 Company

**Path:** Setup → Company (or Accounting → Company)

The Company record defines:

- Default currency (e.g., INR, USD)
- Default receivable/payable accounts
- Chart of Accounts (auto-created on company creation)
- Letter head, tax ID, bank details

When you create a Company, ERPNext automatically creates a **standard Chart of Accounts** using `standard_chart_of_accounts.py`.

### 4.2 Fiscal Year

**Path:** Accounting → Fiscal Year

A **Fiscal Year** is the 12-month period for which you report finances.

- May match calendar year (Jan–Dec) or custom (Apr–Mar in India is common)
- ERPNext auto-creates the next fiscal year 3 days before current year ends
- **Every transaction must fall within an active Fiscal Year**

### 4.3 Accounts Settings

**Path:** Accounting → Accounts Settings

Key settings to understand:

| Setting | What it does |
|---------|--------------|
| Unlink payment on cancellation of invoice | Removes payment links if invoice cancelled |
| Enable Immutable Ledger | Prevents tampering with submitted GL entries |
| Allow Stale Exchange Rate | How old exchange rates can be before warning |
| Auto Reconcile Payments | Automatically match payments to invoices |
| Over Billing Allowance | % you can bill over ordered quantity |
| Credit Controller | Role that gets alerts for credit limit breaches |
| Show Account Balance in Payment Entry | Shows live balance while paying |
| Book Deferred Entries Based On | Revenue/expense recognition timing |

### 4.4 Mode of Payment

**Path:** Accounting → Mode of Payment

Links payment methods (Cash, Cheque, Bank Transfer, UPI, Credit Card) to ledger accounts.

Example: "Cash" mode → linked to "Cash In Hand" account; "Wire Transfer" → linked to specific Bank Account.

### 4.5 Finance Book

Used when you need **parallel accounting** — e.g., one set of books for tax authorities and another for management reporting.

### 4.6 Accounting Period

Allows you to **close** specific periods so no one can post entries into closed months (internal control).

---

## 5. Chart of Accounts — The Foundation

### 5.1 What Is a Chart of Accounts (COA)?

The **Chart of Accounts** is a **tree structure** of all accounts (ledgers and groups) your company uses. It is the blueprint of your financial recording system.

**Path:** Accounting → Chart of Accounts (DocType: **Account**)

From the codebase (`account/README.md`):

> *Account DocType represents an Accounting Ledger or Group. There can be only 4 root accounts: Income, Expense, Assets and Liabilities in a company (+ Equity in standard template).*

### 5.2 Root Types

| Root Type | Report Type | Normal Balance |
|-----------|-------------|----------------|
| **Asset** | Balance Sheet | Debit |
| **Liability** | Balance Sheet | Credit |
| **Equity** | Balance Sheet | Credit |
| **Income** | Profit and Loss | Credit |
| **Expense** | Profit and Loss | Debit |

### 5.3 Groups vs Ledgers

| Type | Is Group | Can post transactions? |
|------|----------|------------------------|
| **Group Account** | ✅ Yes | ❌ No — only for organization |
| **Ledger Account** | ❌ No | ✅ Yes — actual postings happen here |

Example tree:

```
Application of Funds (Assets)          [Group]
├── Current Assets                     [Group]
│   ├── Accounts Receivable            [Group]
│   │   └── Debtors                    [Ledger, type=Receivable]
│   ├── Bank Accounts                  [Group]
│   │   └── HDFC Bank - Current        [Ledger, type=Bank]
│   └── Cash In Hand                   [Group]
│       └── Cash                       [Ledger, type=Cash]
├── Fixed Assets                       [Group]
│   ├── Buildings                      [Ledger, type=Fixed Asset]
│   └── Accumulated Depreciation       [Ledger]
...
```

This structure comes directly from `standard_chart_of_accounts.py` in your codebase.

### 5.4 Account Types (Special Behavior)

Account **Type** tells ERPNext how to treat an account automatically:

| Account Type | Used For |
|--------------|----------|
| **Receivable** | Customer outstanding tracking (Debtors) |
| **Payable** | Supplier outstanding tracking (Creditors) |
| **Bank** | Bank accounts; used in Payment Entry & reconciliation |
| **Cash** | Cash-in-hand |
| **Tax** | GST/VAT/Sales Tax liability accounts |
| **Stock** | Inventory valuation (with Stock module) |
| **Fixed Asset** | Capital equipment |
| **Accumulated Depreciation** | Total depreciation on assets |
| **Cost of Goods Sold** | Direct cost of items sold |
| **Depreciation** | Depreciation expense |
| **Round Off** | Small rounding differences on invoices |
| **Equity** | Owner's capital, retained earnings |
| **Temporary** | Opening balance migration (Temporary Opening) |
| **Chargeable** | Expenses you can bill to customers |
| **Capital Work in Progress** | Assets under construction |

### 5.5 Key Standard Accounts (From Your Codebase)

**Assets:**
- Debtors (Receivable)
- Bank Accounts, Cash
- Stock In Hand
- Fixed Assets + Accumulated Depreciation

**Liabilities:**
- Creditors (Payable)
- Duties and Taxes
- Stock Received But Not Billed

**Income:**
- Sales, Service

**Expenses:**
- Cost of Goods Sold
- Administrative, Marketing, Salary, Depreciation, etc.

**Equity:**
- Capital Stock, Retained Earnings, Opening Balance Equity

### 5.6 Creating / Modifying Accounts

1. Go to Chart of Accounts tree view
2. Click **Add Child** on a group account
3. Set: Account Name, Is Group (yes/no), Account Type, Account Currency
4. For ledgers: set **Account Number** (optional, for external reporting)

**Tools:**
- **Chart of Accounts Importer** — bulk import (overwrites existing!)
- **Merge Account** — combine duplicate accounts
- **Freeze Account** — prevent new postings

### 5.7 Balance Must Be

Some accounts can be restricted to always show Debit or Credit balance — ERPNext validates this.

---

## 6. Core Transactions

### 6.1 Journal Entry

**Path:** Accounting → Journal Entry  
**DocType:** `Journal Entry`  
**Series:** ACC-JV-.YYYY.-

> *A Journal Entry is a multi-purpose transaction where debit and credit accounts can be selected. All accounting entries other than Sales and Purchase transactions are made using Journal Entry.*

#### When to Use Journal Entry

| Scenario | Entry Type in ERPNext |
|----------|----------------------|
| General adjustment | Journal Entry |
| Bank deposit/withdrawal | Bank Entry |
| Cash payment | Cash Entry |
| Credit card transaction | Credit Card Entry |
| Customer return (credit note) | Credit Note |
| Supplier return (debit note) | Debit Note |
| Transfer between bank accounts | Contra Entry |
| Asset depreciation | Depreciation Entry |
| Opening balances | Opening Entry |
| Currency revaluation | Exchange Rate Revaluation |
| Revenue/expense deferral | Deferred Revenue / Deferred Expense |
| Inter-company transfer | Inter Company Journal Entry |

#### How to Create

1. Select **Entry Type**
2. Set **Posting Date** and **Company**
3. In the Accounts table, add rows:
   - Account
   - Debit OR Credit amount
   - Cost Center (optional)
   - Party Type + Party (for receivable/payable lines)
4. **Total Debit must equal Total Credit** (Difference = 0)
5. Use **Make Difference Entry** button if off by a small amount
6. Save → Submit

#### Multi-Currency Journal Entry

Check **Multi Currency** checkbox → enter amounts in each account's currency → ERPNext converts to company currency using exchange rate.

### 6.2 Payment Entry

**Path:** Accounting → Payment Entry  
**DocType:** `Payment Entry`  
**Series:** ACC-PAY-.YYYY.-

> *A Payment Entry is a record indicating that payment has been made for an invoice.*

#### Payment Types

| Payment Type | Money Flow | Example |
|--------------|------------|---------|
| **Receive** | Customer → Your Bank/Cash | Customer pays invoice |
| **Pay** | Your Bank/Cash → Supplier | You pay supplier bill |
| **Internal Transfer** | Bank → Bank | Move money between accounts |

#### Key Fields

| Field | Meaning |
|-------|---------|
| Party Type / Party | Customer or Supplier |
| Paid From | Account money leaves (Bank/Cash for Receive) |
| Paid To | Account money enters (Receivable for Receive) |
| Paid Amount | Amount in transaction currency |
| References table | Which invoices this payment applies to |
| Unallocated Amount | Payment not yet linked to any invoice |
| Difference Amount | Must be zero or written off |

#### Payment Scenarios

| Scenario | How ERPNext Handles It |
|----------|------------------------|
| Full payment against one invoice | Create Payment Entry, allocate full amount |
| Partial payment | Allocate partial; outstanding remains on invoice |
| Advance payment (no invoice yet) | Payment Entry with no reference; later link to invoice |
| One payment, multiple invoices | Add multiple rows in References table |
| One invoice, multiple payments | Multiple Payment Entries against same invoice |

#### Accounting Impact — Receive from Customer

```
Debit:  Bank Account          ₹10,000
Credit: Debtors (Receivable)  ₹10,000
```

#### Accounting Impact — Pay Supplier

```
Debit:  Creditors (Payable)   ₹10,000
Credit: Bank Account          ₹10,000
```

### 6.3 Sales Invoice (Summary — see Section 7)

**Path:** Receivables → Sales Invoice

On **Submit**:
- Debits: Customer Receivable account (Debtors)
- Credits: Income account(s) per item, Tax account(s)

### 6.4 Purchase Invoice (Summary — see Section 8)

**Path:** Payables → Purchase Invoice

On **Submit**:
- Debits: Expense/Asset account(s) per item, Tax account(s)
- Credits: Supplier Payable account (Creditors)

---

## 7. Receivables (Money Customers Owe You)

### 7.1 Sales Invoice Deep Dive

**Path:** Home → Accounting → Receivables → Sales Invoice

> *A Sales Invoice is a bill that you send to your Customers against which the Customer makes the payment. On submission, the system updates the receivable and books income against a Customer Account.*

#### Prerequisites

- Customer master (with default Receivable account)
- Items or Services
- Chart of Accounts with Income + Tax accounts
- Optional: Sales Order, Delivery Note (for full sales cycle)

#### Key Fields Explained

| Field | Term Meaning |
|-------|--------------|
| **Customer** | Who you're billing |
| **Posting Date** | Date transaction enters the books |
| **Due Date** | When payment is expected |
| **Debit To** | Receivable account (usually Debtors) — where customer balance sits |
| **Currency / Conversion Rate** | For foreign currency sales |
| **Price List** | Predefined item prices |
| **Update Stock** | Also reduce inventory (creates stock ledger entries) |
| **Is Return** | Credit note against previous invoice |
| **Is POS** | Point-of-sale (retail) invoice |
| **Grand Total** | Final bill amount including taxes |
| **Outstanding Amount** | How much customer still owes |
| **Payment Schedule** | Installment plan (Payment Terms) |

#### Accounting on Submit (Typical)

```
Debit:  Debtors (Receivable)     ₹11,800
Credit: Sales (Income)           ₹10,000
Credit: GST Output Tax           ₹1,800
```

#### Sales Cycle Flow

```
Quotation → Sales Order → Delivery Note → Sales Invoice → Payment Entry
                                              ↓
                                         GL Entry created
```

You can skip steps — Sales Invoice can be created directly.

### 7.2 Credit Notes (Sales Returns)

When customer returns goods or you give a post-sale discount:

1. Create Sales Invoice with **Is Return** checked
2. Link to **Return Against** (original invoice)
3. Amounts are reversed — reduces receivable and income

### 7.3 Payment Reconciliation

**Path:** Receivables → Payment Reconciliation

> *Payment Reconciliation is used to link payments with invoices.*

Use when:
- Customer sends lump-sum payments not tied to specific invoices
- You need to match advance payments to old invoices
- Credit notes need to be applied against open invoices

**Steps:**
1. Select Company, Party Type, Party
2. Click **Get Unreconciled Entries**
3. Click **Allocate** (FIFO by default)
4. Click **Reconcile**

When reconciling against Credit/Debit Notes, ERPNext auto-creates a Journal Entry.

### 7.4 Dunning

For overdue invoices — automated reminder letters to customers who haven't paid by due date.

### 7.5 Key Receivable Reports

| Report | Shows |
|--------|-------|
| **Accounts Receivable** | Every unpaid/partially paid invoice by customer |
| **Accounts Receivable Summary** | Total outstanding per customer |
| **Sales Register** | All sales invoices in a period |
| **Payment Ledger** | Detailed payment tracking |
| **Customer Credit Balance** | Advance/unused credits |

---

## 8. Payables (Money You Owe Suppliers)

### 8.1 Purchase Invoice Deep Dive

**Path:** Payables → Purchase Invoice

> *A Purchase Invoice is a bill you receive from your Suppliers against which you need to make the payment.*

#### Prerequisites

- Supplier master (with default Payable account)
- Items or expense categories
- Optional: Purchase Order, Purchase Receipt

#### Key Fields

| Field | Meaning |
|-------|---------|
| **Supplier** | Who sent the bill |
| **Credit To** | Payable account (Creditors) |
| **Bill No / Bill Date** | Supplier's invoice reference |
| **Update Stock** | Receive inventory (alternative to Purchase Receipt) |
| **Is Paid** | Check if paying immediately (creates bank entry too) |
| **Expense Account** (per item) | Which expense/asset account to debit |

#### Accounting on Submit (Typical)

```
Debit:  Office Expenses (or Stock)  ₹10,000
Debit:  GST Input Tax               ₹1,800
Credit: Creditors (Payable)         ₹11,800
```

#### Expense vs Asset

| Purchase Type | Debit Account | Example |
|---------------|---------------|---------|
| Consumable | Expense account | Office supplies, rent |
| Inventory | Stock In Hand (Asset) | Raw materials |
| Equipment | Fixed Asset account | Machinery, computers |

### 8.2 Debit Notes

Return goods to supplier or claim price reduction — similar to credit note but on purchase side.

### 8.3 Key Payable Reports

| Report | Shows |
|--------|-------|
| **Accounts Payable** | Unpaid supplier bills |
| **Accounts Payable Summary** | Total owed per supplier |
| **Purchase Register** | All purchase invoices |
| **Received Items To Be Billed** | Goods received but invoice not yet entered |

---

## 9. Banking & Reconciliation

### 9.1 Bank Account Setup

1. Create **Bank** master (HDFC, SBI, etc.)
2. Create **Bank Account** linked to a ledger account (type=Bank) in COA
3. Set IBAN, account number, branch

### 9.2 Bank Clearance (Manual)

**Path:** Accounting → Bank Clearance

When you pay/receive by **cheque**, the bank takes days to clear. **Clearance Date** is when the bank actually processed it.

Steps:
1. Select Bank Account
2. Get Payment Entries
3. Set **Clearance Date** for each
4. Update

### 9.3 Bank Reconciliation

> *Match ERPNext account statements with your bank account statements.*

**Why needed:** Your books may show ₹5,00,000 in bank but actual bank balance is ₹4,85,000 because some cheques haven't cleared.

**Two tools:**

| Tool | Method |
|------|--------|
| **Bank Reconciliation Statement** (Report) | Compare book vs bank balance |
| **Bank Reconciliation Tool** | Semi-automatic matching |

**Semi-automatic process:**
1. Import bank statement (Bank Statement Import) OR sync via Plaid
2. Open Bank Reconciliation Tool
3. Match transactions to existing vouchers OR create new ones
4. Goal: **Difference Amount = 0**

### 9.4 Payment Order

Internal document for bulk supplier payments — used when purchase manager approves and accountant executes.

---

## 9.5 Payment Terms

**Payment Term** defines installment schedules:

Example: 50% on delivery, 50% after 30 days → creates **Payment Schedule** rows on invoices with due dates and amounts.

---

## 10. Taxes in ERPNext

### 10.1 Tax Masters

| Master | Purpose |
|--------|---------|
| **Sales Taxes and Charges Template** | Default tax rows for sales |
| **Purchase Taxes and Charges Template** | Default tax rows for purchases |
| **Item Tax Template** | Item-specific tax rates |
| **Tax Category** | Tax treatment based on customer/supplier type |
| **Tax Rule** | Auto-select tax template based on conditions |
| **Tax Withholding Category** | TDS/TCS (India) — deduct tax at source |

### 10.2 How Taxes Work on Invoices

Taxes are rows in the **Taxes and Charges** table:

| Field | Meaning |
|-------|---------|
| Type | Actual (fixed), On Net Total, On Previous Row |
| Account Head | Tax ledger account (e.g., GST Output) |
| Rate | Percentage |
| Amount | Calculated tax |

On submit, tax amounts post to **Duties and Taxes** accounts in your COA.

### 10.3 Inclusive vs Exclusive Tax

- **Exclusive:** Item price + tax = grand total (most B2B)
- **Inclusive:** Item price already includes tax (common in retail/POS)

Configure in Accounts Settings → Show Inclusive Tax in Print

### 10.4 Tax Withholding (TDS)

For India: when paying suppliers, deduct tax at source.

1. Set up **Tax Withholding Category**
2. Enable on Payment Entry → **Apply Tax Withholding Amount**
3. ERPNext creates liability for tax owed to government

---

## 11. Cost Centers, Budgets & Dimensions

### 11.1 Cost Center

**Path:** Accounting → Chart of Cost Centers

> *A Cost Center is a part of an organization where costs or income can be charged.*

Think of it as: **"Which department/branch/product line does this belong to?"**

Examples:
- Mumbai Branch
- Online Sales
- Product Line A
- Marketing Department

Every income/expense GL entry can be tagged with a Cost Center → enables **Profitability Analysis** per segment.

### 11.2 Budget

**Path:** Accounting → Budget

Set spending limits per Cost Center + Account for a fiscal year.

**Budget Variance Report** shows planned vs actual.

### 11.3 Accounting Dimension

Extends tagging beyond Cost Center and Project to custom dimensions (Branch, Department, etc.) — configured per company needs.

### 11.4 Monthly Distribution

Spread annual budgets across months (e.g., 50% marketing budget in Q4).

---

## 12. Multi-Currency Accounting

> *Transacting in two different currencies is known as Multi Currency Accounting.*

### 12.1 Setup

1. Set **Account Currency** on Bank/Debtors/Creditors accounts
2. Set party's **Billing Currency** on Customer/Supplier
3. Define **Currency Exchange** rates

### 12.2 Rules

| Situation | Behavior |
|-----------|----------|
| Party account in foreign currency | Invoices must use that currency |
| Party account in company currency | Can invoice in any currency; GL in party account currency |
| Exchange rate source | Currency Exchange master → exchangerate.host → manual |

### 12.3 Exchange Rate Revaluation

When exchange rates change, foreign currency balances gain/lose value in company currency terms. **Exchange Rate Revaluation** creates adjusting entries.

---

## 13. Financial Reports Explained

All reports come from **GL Entry** data.

### 13.1 General Ledger

**The most detailed report.** Shows every debit/credit for selected account(s) with voucher references.

Use for: auditing a specific account, finding a specific transaction.

### 13.2 Trial Balance

Lists all accounts with their debit or credit balances. **Total debits must equal total credits.**

Use for: verifying books are balanced before preparing statements.

### 13.3 Profit and Loss Statement

Shows Income and Expenses for a period → **Net Profit or Loss**.

```
Sales                          ₹10,00,000
Less: Cost of Goods Sold       ₹6,00,000
                               ──────────
Gross Profit                   ₹4,00,000
Less: Operating Expenses       ₹2,00,000
                               ──────────
Net Profit                     ₹2,00,000
```

### 13.4 Balance Sheet

Snapshot at a point in time:

```
ASSETS
  Current Assets               ₹X
  Fixed Assets                 ₹Y
TOTAL ASSETS                   ₹X+Y

LIABILITIES
  Current Liabilities          ₹A
  Long-term Liabilities        ₹B

EQUITY
  Capital + Retained Earnings  ₹C
TOTAL LIABILITIES + EQUITY     ₹A+B+C

Must satisfy: Assets = Liabilities + Equity
```

### 13.5 Cash Flow Statement

Shows actual cash movement: Operating, Investing, Financing activities.

### 13.6 Accounts Receivable / Payable

Aging analysis — how long invoices have been outstanding (30/60/90 days buckets).

### 13.7 Gross Profit Report

Revenue minus cost of goods sold per item/customer.

---

## 14. Opening Balances & Period Closing

### 14.1 Starting Mid-Year (Opening Balances)

When migrating to ERPNext or starting fresh mid-fiscal-year:

**Method 1: Opening Journal Entry**
- Entry Type: **Opening Entry**
- Check **Is Opening** on Journal Entry
- Debit/Credit all account balances

**Method 2: Opening Invoice Creation Tool**
- For existing customer/supplier outstanding invoices

**Method 3: Temporary Opening Account**
- Post net difference to "Temporary Opening" equity account, then reconcile

### 14.2 Period Closing Voucher

At **end of fiscal year**:

1. Ensure all transactions are entered
2. Run Trial Balance — verify balanced
3. Create **Period Closing Voucher**
4. ERPNext transfers P&L (Income/Expense) balances to **Retained Earnings**
5. P&L accounts reset to zero for new year

> After closing, Income and Expense accounts start fresh; Balance Sheet accounts carry forward.

### 14.3 Immutable Ledger

If enabled, cancelled entries remain visible for audit — you create reversing entries instead of deleting.

---

## 15. Advanced Topics

### 15.1 Deferred Revenue / Expense

When you receive payment for 12-month subscription but can only recognize 1/12 per month:

- **Deferred Revenue** entry type in Journal Entry
- Accounts Settings → Book Deferred Entries Based On (Days or Months)
- Automatic processing creates monthly recognition entries

### 15.2 Subscription Management

**Subscription Plan** + **Subscription** → auto-generates Sales Invoices on schedule.

### 15.3 Inter-Company Transactions

Two companies in same ERPNext instance can transfer funds/goods with **Inter Company Journal Entry**.

### 15.4 Share Management

For companies with shareholders: **Shareholder**, **Share Transfer**, Share Ledger/Balance reports.

### 15.5 POS (Point of Sale)

Retail sales with immediate payment — creates Sales Invoice + Payment in one flow.

### 15.6 Process Statement of Accounts

Bulk email PDF statements to customers showing their outstanding invoices.

### 15.7 Repost Accounting Ledger

If account settings change retroactively, this tool rebuilds GL entries for past transactions.

### 15.8 Loyalty Points, Write Off, Discount

- **Write Off Amount** on Sales Invoice — small uncollectable balances
- **Additional Discount** — post-invoice discounts with specific accounts
- **Loyalty Points Redemption** — reduces receivable via loyalty liability account

---

## 16. Complete Glossary of Terms

### Accounting Fundamentals

| Term | Definition |
|------|------------|
| **Account** | A category in the ledger where transactions are recorded |
| **Ledger** | A book (or record) of all transactions for one account |
| **Debit (Dr)** | Left side entry; increases assets/expenses |
| **Credit (Cr)** | Right side entry; increases liabilities/income/equity |
| **Double Entry** | Every transaction has equal debit and credit |
| **Journal** | Original book of entry before ledgers |
| **Voucher** | Any document that creates an accounting entry |
| **Posting** | Recording an entry in the ledger |
| **Posting Date** | Date the entry affects the books |
| **Fiscal Year** | 12-month accounting period |
| **Accrual** | Record when earned/incurred, not when cash moves |
| **Cash Basis** | Record only when cash is received/paid |
| **Accrual Basis** | ERPNext default — record on invoice date |

### ERPNext-Specific Terms

| Term | Definition |
|------|------------|
| **DocType** | A document type in ERPNext (Sales Invoice, Account, etc.) |
| **Master** | Setup record (Customer, Account, Item) — not a transaction |
| **Transaction** | A submitted business document creating GL entries |
| **GL Entry** | General Ledger Entry — one debit or credit line |
| **Payment Ledger** | Tracks invoice-wise outstanding for parties |
| **Party** | Customer, Supplier, or Employee in a transaction |
| **Company** | Legal entity whose books are maintained |
| **Chart of Accounts** | Tree of all accounts |
| **Cost Center** | Profit/cost tracking segment |
| **Finance Book** | Parallel set of books |
| **Naming Series** | Auto-numbering pattern (ACC-JV-.YYYY.-) |
| **Docstatus** | 0=Draft, 1=Submitted, 2=Cancelled |
| **Outstanding Amount** | Unpaid portion of an invoice |
| **Allocated Amount** | Payment amount applied to specific invoice |
| **Unallocated Amount** | Payment not yet linked to invoice |
| **Against Voucher** | The invoice a payment/adjustment relates to |
| **Debit To** | Receivable account on Sales Invoice |
| **Credit To** | Payable account on Purchase Invoice |
| **Mode of Payment** | Cash, Cheque, Wire, etc. |
| **Clearance Date** | Date bank processed a cheque/transfer |
| **Is Opening** | Marks entry as opening balance (not current year P&L) |
| **Immutable Ledger** | Audit mode — no deletion of GL entries |
| **Repost** | Rebuild GL entries for past transactions |
| **Dunning** | Collection reminder for overdue invoices |
| **TDS/TCS** | Tax Deducted/Collected at Source (India) |
| **POS** | Point of Sale — retail checkout |
| **Perpetual Inventory** | Stock and accounting integrated in real-time |

### Financial Statement Terms

| Term | Definition |
|------|------------|
| **Balance Sheet** | Assets, Liabilities, Equity at a point in time |
| **P&L / Income Statement** | Income and Expenses over a period |
| **Trial Balance** | List of all account balances |
| **Retained Earnings** | Accumulated profits kept in business |
| **Equity** | Owner's stake in the business |
| **Current Assets** | Cash, receivables, inventory (< 1 year) |
| **Fixed Assets** | Long-term assets (buildings, equipment) |
| **Current Liabilities** | Debts due within 1 year |
| **COGS** | Cost of Goods Sold — direct cost of products sold |
| **Gross Profit** | Sales minus COGS |
| **Net Profit** | Final profit after all expenses |
| **Aging** | How long receivables/payables have been open |
| **Working Capital** | Current Assets minus Current Liabilities |

---

## 17. Hands-On Learning Path (Beginner → Pro)

### Level 1 — Absolute Beginner (Week 1)

**Goal:** Understand double entry and navigate ERPNext.

| Day | Task | Verify By |
|-----|------|-----------|
| 1 | Read Sections 1–2 of this guide | Explain debit/credit in your own words |
| 2 | Open ERPNext → Accounting workspace. Explore shortcuts | List 5 DocTypes you see |
| 3 | Open Chart of Accounts tree. Identify Assets, Liabilities, Income, Expense, Equity | Draw the tree on paper |
| 4 | Open Accounts Settings. Read each tab | Note 3 settings that affect daily work |
| 5 | Watch [Frappe School Accounting Course](https://school.frappe.io/lms/courses/erpnext-accounting) — Lesson 1 | — |
| 6 | Create a test Customer and Supplier | Check default receivable/payable accounts |
| 7 | Review General Ledger report (even if empty) | Understand column headers |

### Level 2 — Basic Transactions (Week 2)

| Day | Task | Verify By |
|-----|------|-----------|
| 1 | Create Sales Invoice (₹1,000 + tax). Submit | Check GL Entry — find debit to Debtors, credit to Sales |
| 2 | Create Payment Entry (Receive). Allocate to invoice | Outstanding = 0 on invoice |
| 3 | Create Purchase Invoice. Submit | Check GL Entry — credit to Creditors |
| 4 | Pay supplier via Payment Entry (Pay) | Creditors balance reduced |
| 5 | Create Journal Entry — transfer ₹500 from Cash to Bank | Debits = Credits |
| 6 | Run Trial Balance | Total debit = total credit |
| 7 | Run Accounts Receivable and Accounts Payable | See your test transactions |

### Level 3 — Intermediate (Week 3)

| Day | Task |
|-----|------|
| 1 | Set up Sales/Purchase Tax Templates. Create taxed invoice |
| 2 | Create Cost Centers. Tag transactions. Run Profitability Analysis |
| 3 | Create Budget. Compare with Budget Variance Report |
| 4 | Partial payment scenario — pay 50% of invoice |
| 5 | Credit Note (Sales Return) against original invoice |
| 6 | Payment Reconciliation — match advance payment |
| 7 | Run P&L and Balance Sheet for the month |

### Level 4 — Advanced (Week 4)

| Day | Task |
|-----|------|
| 1 | Bank Account setup + Bank Reconciliation Tool |
| 2 | Multi-currency Customer + foreign currency invoice |
| 3 | Opening Entry — simulate migration balances |
| 4 | Payment Terms + Payment Schedule on invoice |
| 5 | Deferred Revenue — 12-month subscription |
| 6 | Period Closing Voucher (on test company) |
| 7 | Full month-end close checklist (below) |

### Month-End Close Checklist (Pro Workflow)

```
□ All sales invoices for the month entered
□ All purchase invoices entered
□ All payment entries recorded
□ Bank reconciliation completed (difference = 0)
□ Journal entries for depreciation, accruals, adjustments
□ Payment reconciliation completed
□ Trial Balance reviewed (balanced)
□ P&L reviewed with management
□ Balance Sheet reviewed
□ Budget variance reviewed
□ Period Closing Voucher (end of fiscal year only)
□ Backup taken
```

---

## 18. Quick Reference Cheat Sheets

### Which Document Do I Use?

| I want to... | Use this |
|--------------|----------|
| Bill a customer | Sales Invoice |
| Record supplier bill | Purchase Invoice |
| Receive customer payment | Payment Entry (Receive) |
| Pay supplier | Payment Entry (Pay) |
| Transfer bank → bank | Payment Entry (Internal Transfer) OR Journal Entry (Contra) |
| Record salary, depreciation, adjustment | Journal Entry |
| Enter opening balances | Journal Entry (Opening Entry) |
| Match bank statement | Bank Reconciliation Tool |
| Match payment to old invoices | Payment Reconciliation |
| Close the year | Period Closing Voucher |

### Standard Sales Invoice GL Entry

```
Dr. Debtors (Receivable)     [Grand Total]
    Cr. Sales (Income)       [Net Total]
    Cr. Tax Account(s)       [Tax Amount]
```

### Standard Purchase Invoice GL Entry

```
Dr. Expense/Stock/Asset      [Net Total]
Dr. Tax Account(s)           [Tax Amount]
    Cr. Creditors (Payable)  [Grand Total]
```

### Standard Payment Receive GL Entry

```
Dr. Bank/Cash
    Cr. Debtors (Receivable)
```

### Standard Payment Pay GL Entry

```
Dr. Creditors (Payable)
    Cr. Bank/Cash
```

### ERPNext Navigation Paths

| Item | Path |
|------|------|
| Chart of Accounts | Accounting → Chart of Accounts |
| Sales Invoice | Receivables → Sales Invoice |
| Purchase Invoice | Payables → Purchase Invoice |
| Payment Entry | Accounting → Payment Entry |
| Journal Entry | Accounting → Journal Entry |
| General Ledger | Financial Reports → General Ledger |
| Trial Balance | Financial Reports → Trial Balance |
| P&L | Financial Reports → Profit and Loss Statement |
| Balance Sheet | Financial Reports → Balance Sheet |
| Accounts Receivable | Receivables → Accounts Receivable |
| Accounts Payable | Payables → Accounts Payable |

### Codebase Reference (Your Local Install)

| Concept | File Path |
|---------|-----------|
| Accounts module overview | `erpnext/accounts/README.md` |
| Account DocType | `erpnext/accounts/doctype/account/` |
| Standard COA template | `erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py` |
| GL Entry | `erpnext/accounts/doctype/gl_entry/` |
| Journal Entry | `erpnext/accounts/doctype/journal_entry/` |
| Payment Entry | `erpnext/accounts/doctype/payment_entry/` |
| Sales Invoice | `erpnext/accounts/doctype/sales_invoice/` |
| Purchase Invoice | `erpnext/accounts/doctype/purchase_invoice/` |
| Accounting workspace | `erpnext/accounts/workspace/accounting/accounting.json` |
| Module onboarding steps | `erpnext/accounts/module_onboarding/accounts/accounts.json` |
| All reports | `erpnext/accounts/report/` |

---

## 19. Part 2 — Practical Workbook (Separate File)

The theory in this guide is complete for Parts 1–18. **Part 2** is a hands-on companion:

**File:** [ERPNext-Accounting-Workbook-Part2.md](./ERPNext-Accounting-Workbook-Part2.md)

| Part 2 Section | What You'll Do |
|----------------|----------------|
| Visual flow diagrams | See mermaid charts for submit flow, sales cycle, purchase cycle |
| Demo company setup | Create test company and masters safely |
| Scenario A | Full credit sale → payment → verify GL |
| Scenario B | Cash purchase with immediate payment |
| Scenario C | Customer advance payment + later invoice |
| Scenario D | Credit note / sales return |
| Scenario E | Cheque payment + bank clearance |
| Scenario F | Month-end rent, depreciation, accruals |
| Scenario G | Opening balances migration |
| UI walkthroughs | Click-by-click for Sales Invoice, Trial Balance, reconciliation |
| Read GL like a pro | Column-by-column GL Entry explanation |
| Roles & permissions | Accounts User vs Accounts Manager |
| 7 exercises + answers | Self-check with hidden answers |
| 10 pro interview questions | Final mastery test |

**Recommended order:** Read Part 1 Sections 1–6 → do Part 2 Scenarios A & B in ERPNext → return to Part 1 Sections 7–14 → complete remaining scenarios.

---

## Appendix: Common Errors & Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| "Debit and Credit not equal" | Journal Entry unbalanced | Use Make Difference Entry or fix amounts |
| "Cannot submit — Fiscal Year not found" | Posting date outside active FY | Create Fiscal Year for that date |
| "Party account currency mismatch" | Wrong currency on invoice | Match invoice currency to party account currency |
| "Account is frozen" | Account has Freeze Account enabled | Unfreeze in Account master |
| "Period closed" | Accounting Period closed for that month | Reopen period (if authorized) or change date |
| "Negative stock" | Stock issue without inventory | Enable negative stock in Stock Settings or receive stock first |
| "Outstanding not clearing" | Payment not allocated | Open Payment Entry → allocate in References |

---

## Further Resources

| Resource | URL |
|----------|-----|
| Official Accounts Manual | https://docs.erpnext.com/docs/user/manual/en/accounts |
| Chart of Accounts | https://docs.erpnext.com/docs/user/manual/en/chart-of-accounts |
| Journal Entry | https://docs.erpnext.com/docs/user/manual/en/journal-entry |
| Payment Entry | https://docs.erpnext.com/docs/user/manual/en/payment-entry |
| Sales Invoice | https://docs.erpnext.com/docs/user/manual/en/sales-invoice |
| Purchase Invoice | https://docs.erpnext.com/docs/user/manual/en/purchase-invoice |
| Bank Reconciliation | https://docs.erpnext.com/docs/user/manual/en/bank-reconciliation |
| Multi-Currency | https://docs.erpnext.com/docs/user/manual/en/multi-currency-accounting |
| Free Video Course | https://school.frappe.io/lms/courses/erpnext-accounting |
| ERPNext Discuss Forum | https://discuss.frappe.io/c/erpnext/6 |

---

*Guide generated from ERPNext source code analysis and official documentation. For your local install at `~/Desktop/old-bench/apps/erpnext`.*
