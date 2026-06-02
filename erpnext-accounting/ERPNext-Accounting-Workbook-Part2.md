# ERPNext Accounting — Part 2: Practical Workbook & Scenarios

> **Companion to:** [ERPNext-Accounting-Master-Guide.md](./ERPNext-Accounting-Master-Guide.md)  
> **Goal:** Turn theory into muscle memory with real scenarios, UI steps, and exercises.

---

## Table of Contents

1. [Visual Flow Diagrams](#1-visual-flow-diagrams)
2. [The Demo Company — Setup Once](#2-the-demo-company--setup-once)
3. [Scenario A: Full Sales Cycle (Credit Sale)](#3-scenario-a-full-sales-cycle-credit-sale)
4. [Scenario B: Cash Purchase + Immediate Payment](#4-scenario-b-cash-purchase--immediate-payment)
5. [Scenario C: Advance Payment from Customer](#5-scenario-c-advance-payment-from-customer)
6. [Scenario D: Credit Note (Sales Return)](#6-scenario-d-credit-note-sales-return)
7. [Scenario E: Bank Transfer + Cheque Clearance](#7-scenario-e-bank-transfer--cheque-clearance)
8. [Scenario F: Month-End Adjustments](#8-scenario-f-month-end-adjustments)
9. [Scenario G: Opening Balances Migration](#9-scenario-g-opening-balances-migration)
10. [Step-by-Step UI Walkthroughs](#10-step-by-step-ui-walkthroughs)
11. [How to Read GL Entries Like a Pro](#11-how-to-read-gl-entries-like-a-pro)
12. [User Roles & Permissions](#12-user-roles--permissions)
13. [Practice Exercises (With Answers)](#13-practice-exercises-with-answers)
14. [Pro Interview Questions (Self-Test)](#14-pro-interview-questions-self-test)

---

## 1. Visual Flow Diagrams

### 1.1 The Big Picture — What Happens When You Submit?

```mermaid
flowchart TD
    A[You create a document<br/>Sales Invoice / Purchase Invoice /<br/>Payment Entry / Journal Entry] --> B{Save as Draft?}
    B -->|Yes docstatus=0| C[No GL entries yet<br/>Books unchanged]
    B -->|Submit docstatus=1| D[make_gl_entries called]
    D --> E[GL Entry rows created<br/>one row per debit/credit line]
    D --> F{Receivable or Payable<br/>account involved?}
    F -->|Yes| G[Payment Ledger Entry created<br/>tracks invoice outstanding]
    F -->|No| H[GL only]
    E --> I[Reports update:<br/>Trial Balance, P&L, Balance Sheet]
    G --> I
```

### 1.2 Sales Cycle (B2B — Credit Terms)

```mermaid
flowchart LR
    SO[Sales Order<br/>optional] --> DN[Delivery Note<br/>optional]
    DN --> SI[Sales Invoice<br/>SUBMIT = GL posted]
    SI --> PE[Payment Entry Receive<br/>SUBMIT = clears outstanding]
    PE --> BR[Bank Reconciliation<br/>optional]
```

### 1.3 Purchase Cycle

```mermaid
flowchart LR
    PO[Purchase Order<br/>optional] --> PR[Purchase Receipt<br/>optional]
    PR --> PI[Purchase Invoice<br/>SUBMIT = GL posted]
    PI --> PE[Payment Entry Pay]
```

### 1.4 Where Money Sits at Each Stage

| Stage | Customer owes you | Your bank | Your income | Tax liability |
|-------|-------------------|-----------|-------------|---------------|
| After Sales Invoice | ↑ Debtors | — | ↑ Sales | ↑ Tax payable |
| After Payment received | ↓ Debtors | ↑ Bank | — | — |
| After Purchase Invoice | — | — | — | ↑ Tax input (asset) |
| You owe supplier | ↑ Creditors | — | ↑ Expense | — |
| After Payment to supplier | ↓ Creditors | ↓ Bank | — | — |

---

## 2. The Demo Company — Setup Once

Use a **test company** so you can practice without breaking live data.

### 2.1 Create Test Company

1. Search bar → type **Company** → New
2. Fill:
   - **Company Name:** Demo Trading Co
   - **Abbr:** DTC
   - **Default Currency:** INR (or your currency)
   - **Country:** India (or yours)
3. Save

ERPNext auto-creates Chart of Accounts from `standard_chart_of_accounts.py`.

### 2.2 Verify Chart of Accounts

Search **Chart of Accounts** → confirm these exist:

| Account | Root Type | Account Type |
|---------|-----------|--------------|
| Debtors | Asset | Receivable |
| Creditors | Liability | Payable |
| Cash | Asset | Cash |
| Bank Accounts (group) | Asset | — |
| Sales | Income | — |
| Duties and Taxes | Liability | Tax |

### 2.3 Create Test Masters

**Customer:** ABC Retail  
- Company: Demo Trading Co  
- Default Receivable Account: **Debtors - DTC**

**Supplier:** XYZ Supplies  
- Default Payable Account: **Creditors - DTC**

**Item:** Widget A  
- Item Group: Products  
- Default Income Account: **Sales - DTC**  
- Default Expense Account: pick an expense account  

**Bank Account (optional for Scenario E):**  
- Accounting → Bank → New (e.g., HDFC)  
- Accounting → Bank Account → link to a Bank ledger under Bank Accounts group  

### 2.4 Fiscal Year

Search **Fiscal Year** → ensure current year exists (e.g., 2025-2026).

---

## 3. Scenario A: Full Sales Cycle (Credit Sale)

**Story:** You sell 10 Widgets @ ₹1,000 each + 18% GST to ABC Retail. Customer pays 15 days later.

### Step 1 — Create Sales Invoice

| Field | Value |
|-------|-------|
| Customer | ABC Retail |
| Posting Date | Today |
| Due Date | Today + 15 days |
| Item | Widget A × 10 |
| Rate | 1,000 |
| Taxes | GST 18% on Net Total |

**Amounts:**

| Line | Amount |
|------|--------|
| Net Total | ₹10,000 |
| GST 18% | ₹1,800 |
| **Grand Total** | **₹11,800** |

**Submit** the invoice.

### Step 2 — Verify GL Entry

Open submitted invoice → **View** dropdown → **Accounting Ledger** (or General Ledger)

Expected GL rows:

| Account | Debit | Credit |
|---------|-------|--------|
| Debtors - DTC | 11,800 | |
| Sales - DTC | | 10,000 |
| GST Output (or Duties and Taxes child) | | 1,800 |

**Check:** Total Debit = Total Credit = ₹11,800

### Step 3 — Check Outstanding

On the Sales Invoice: **Outstanding Amount = ₹11,800**

Run report: **Accounts Receivable** → filter Customer = ABC Retail → invoice appears with ₹11,800 outstanding.

### Step 4 — Receive Payment

1. From Sales Invoice → **Create → Payment** (or new Payment Entry)
2. Payment Type: **Receive**
3. Party: ABC Retail
4. Paid Amount: **11,800**
5. In **References** table → allocate full amount to the invoice
6. **Submit**

Expected GL:

| Account | Debit | Credit |
|---------|-------|--------|
| Bank or Cash | 11,800 | |
| Debtors - DTC | | 11,800 |

### Step 5 — Final State

| Check | Expected |
|-------|----------|
| Sales Invoice Outstanding | ₹0 |
| Debtors balance for ABC Retail | ₹0 |
| Bank balance | +₹11,800 |
| Sales (Income) | ₹10,000 (credit balance) |
| GST Output | ₹1,800 payable |

**You just completed a full credit sale cycle.**

---

## 4. Scenario B: Cash Purchase + Immediate Payment

**Story:** You buy office supplies for ₹5,000 + 18% GST and pay immediately by bank transfer.

### Option 1 — Purchase Invoice with "Is Paid"

| Field | Value |
|-------|-------|
| Supplier | XYZ Supplies |
| Item / Expense | Office supplies ₹5,000 |
| Tax | GST 18% = ₹900 |
| Grand Total | ₹5,900 |
| **Is Paid** | ✅ Checked |
| Mode of Payment | Wire Transfer |
| Cash/Bank Account | Your bank ledger |

On Submit, ERPNext creates **both** the purchase accrual AND the payment in one go.

Expected combined GL effect:

| Account | Debit | Credit |
|---------|-------|--------|
| Office Expenses | 5,000 | |
| GST Input | 900 | |
| Bank | | 5,900 |

### Option 2 — Two-Step (More Common in Business)

1. **Purchase Invoice** (Submit) — you owe supplier  
2. **Payment Entry (Pay)** — you pay supplier  

Use Option 2 when bill date and payment date differ (accrual accounting).

---

## 5. Scenario C: Advance Payment from Customer

**Story:** ABC Retail pays ₹20,000 advance before you ship goods. Later you raise invoice for ₹11,800.

### Step 1 — Receive Advance (No Invoice Yet)

Payment Entry:

| Field | Value |
|-------|-------|
| Payment Type | Receive |
| Party | ABC Retail |
| Paid Amount | 20,000 |
| References | **Empty** (no invoice to link) |

Submit → ₹20,000 sits as **Unallocated** / advance in Debtors.

### Step 2 — Create Sales Invoice ₹11,800

Submit invoice → Outstanding on invoice = ₹11,800 (advance not auto-applied unless configured).

### Step 3 — Allocate Advance

**Method A:** On Sales Invoice → **Get Advances** button → pull advance → allocate  
**Method B:** New Payment Entry with reference to invoice (if advance tracked separately)

After allocation:

| Item | Amount |
|------|--------|
| Invoice | ₹11,800 — fully paid |
| Remaining advance | ₹20,000 − ₹11,800 = **₹8,200** still with customer |

Run **Customer Credit Balance** report to see unused advance.

---

## 6. Scenario D: Credit Note (Sales Return)

**Story:** ABC Retail returns 2 widgets from Scenario A. You issue credit for ₹2,000 + GST.

### Create Return Sales Invoice

1. Open original Sales Invoice → **Create → Return / Credit Note**  
   OR create new Sales Invoice with **Is Return** ✅  
2. **Return Against:** original invoice  
3. Items: Widget A × 2, Rate 1,000  
4. Submit  

Expected GL (reverse of sale):

| Account | Debit | Credit |
|---------|-------|--------|
| Sales - DTC | 2,000 | |
| GST Output | 360 | |
| Debtors - DTC | | 2,360 |

**Effect:** If customer hadn't paid yet, outstanding reduces. If already paid, customer has ₹2,360 credit balance.

---

## 7. Scenario E: Bank Transfer + Cheque Clearance

**Story:** Customer pays by cheque. You record payment today; bank clears it 3 days later.

### Step 1 — Payment Entry with Cheque

| Field | Value |
|-------|-------|
| Mode of Payment | Cheque |
| Reference No | CHQ-12345 |
| Reference Date | Today |
| Paid Amount | 11,800 |

Submit → GL posts immediately (Debtors credited, Bank debited in books).

### Step 2 — Bank Clearance (When Cheque Clears)

1. **Bank Clearance**  
2. Select Bank Account  
3. Date range → **Get Payment Entries**  
4. Find the cheque entry → set **Clearance Date** = date bank confirmed  
5. **Update Clearance Date**

### Step 3 — Bank Reconciliation Statement

Run report → **Balance as per bank** should match your physical bank statement when all clearance dates are set.

**Key concept:** ERPNext books the entry on Payment Entry date; **Clearance Date** aligns with bank statement timing.

---

## 8. Scenario F: Month-End Adjustments

**Story:** End of month — record rent, depreciation, and accrue electricity not yet billed.

### 8.1 Rent Paid via Journal Entry

Journal Entry → Entry Type: **Journal Entry**

| Account | Debit | Credit |
|---------|-------|--------|
| Office Rent - DTC | 25,000 | |
| Bank - DTC | | 25,000 |

### 8.2 Depreciation

Entry Type: **Depreciation Entry** (or Journal Entry)

| Account | Debit | Credit |
|---------|-------|--------|
| Depreciation - DTC | 10,000 | |
| Accumulated Depreciation - DTC | | 10,000 |

**Note:** Depreciation does NOT involve cash — it's a non-cash expense.

### 8.3 Accrued Expense (Electricity bill not yet received)

| Account | Debit | Credit |
|---------|-------|--------|
| Utility Expenses - DTC | 8,000 | |
| Creditors - DTC (or Accrued Expenses) | | 8,000 |

When actual bill arrives next month → reverse accrual or book Purchase Invoice against same accrual account.

### 8.4 Month-End Report Checklist

Run in order:

1. **Trial Balance** — debits = credits?  
2. **General Ledger** — spot unusual accounts  
3. **Accounts Receivable** — any overdue?  
4. **Accounts Payable** — bills due?  
5. **Profit and Loss** — month vs budget  
6. **Balance Sheet** — assets = liabilities + equity?

---

## 9. Scenario G: Opening Balances Migration

**Story:** You're moving to ERPNext mid-year. As of 1-Apr-2025:

| Account | Balance |
|---------|---------|
| Bank | ₹5,00,000 Dr |
| Debtors | ₹2,00,000 Dr |
| Creditors | ₹1,50,000 Cr |
| Stock | ₹3,00,000 Dr |
| Fixed Assets | ₹10,00,000 Dr |
| Capital | ₹15,00,000 Cr |
| Retained Earnings | ₹3,50,000 Cr |

### Method — Opening Journal Entry

1. Journal Entry → Entry Type: **Opening Entry**  
2. Check **Is Opening** = Yes  
3. Posting Date: last day before go-live (31-Mar-2025) or first day of FY  

| Account | Debit | Credit |
|---------|-------|--------|
| Bank | 5,00,000 | |
| Debtors | 2,00,000 | |
| Stock In Hand | 3,00,000 | |
| Fixed Assets | 10,00,000 | |
| Creditors | | 1,50,000 |
| Capital Stock | | 15,00,000 |
| Retained Earnings | | 3,50,000 |
| **Totals** | **20,00,000** | **20,00,000** |

### Opening Invoices for Detail

For individual customer/supplier balances, use **Opening Invoice Creation Tool** instead of lump-sum Debtors/Creditors — gives proper aging in AR/AP reports.

---

## 10. Step-by-Step UI Walkthroughs

### 10.1 How to Create a Sales Invoice (Every Click)

1. **Home** → sidebar **Accounting** → **Receivables** (or search "Sales Invoice")
2. Click **+ Add Sales Invoice**
3. **Customer:** select or create new
4. **Posting Date / Due Date:** set dates
5. **Items table:** click Add Row → Item, Qty, Rate
6. **Taxes section:** select **Sales Taxes and Charges Template** (if GST/VAT setup done)
7. Review **Grand Total**
8. **Save** (draft — no GL yet)
9. Review again → **Submit**
10. After submit: note **Outstanding Amount**; click **Create → Payment** when customer pays

### 10.2 How to Find GL Entries for Any Transaction

After submit on any accounting document:

- **Menu (top right)** → **View** → **Accounting Ledger**  
  OR  
- **General Ledger** report → filter by Voucher No = your document name

### 10.3 How to Cancel a Wrong Entry

1. Open submitted document  
2. **Cancel** (creates reversing GL entries or marks cancelled per immutable ledger setting)  
3. Create correct document  

> **Never delete submitted accounting documents** in production — cancel and re-enter.

### 10.4 How to Run Trial Balance

1. **Accounting** → **Financial Reports** → **Trial Balance**
2. Filters: Company, Fiscal Year, Date range
3. Expand groups → verify total debit = total credit at bottom

### 10.5 How to Reconcile Payments Manually

1. **Receivables** → **Payment Reconciliation**
2. Company + Party Type (Customer) + Party name
3. **Get Unreconciled Entries**
4. **Allocate** → **Reconcile**
5. Message: "Successfully Reconciled"

---

## 11. How to Read GL Entries Like a Pro

### 11.1 GL Entry Row Anatomy

Each row in General Ledger represents one side of double entry:

| Column | Meaning |
|--------|---------|
| Posting Date | When it hits the books |
| Account | Which ledger |
| Debit | Amount debited (company currency) |
| Credit | Amount credited |
| Against | Offsetting account(s) summary |
| Voucher Type | Sales Invoice, Payment Entry, etc. |
| Voucher No | Document ID (e.g., ACC-SINV-2025-00001) |
| Party | Customer/Supplier if applicable |
| Cost Center | Segment tag |
| Against Voucher | Which invoice this payment/adjustment links to |

### 11.2 Reading Example

Voucher: ACC-SINV-2025-00001 (Grand Total ₹11,800)

```
Date       Account          Debit    Credit   Party        Voucher
01-04-25   Debtors          11800              ABC Retail   ACC-SINV-2025-00001
01-04-25   Sales                     10000                  ACC-SINV-2025-00001
01-04-25   GST Output                1800                   ACC-SINV-2025-00001
```

**Pro tip:** Filter General Ledger by **Voucher No** to see all lines of one transaction together.

### 11.3 Payment Ledger vs GL Entry

| Question | Use this |
|----------|----------|
| What is total Sales this month? | GL Entry / P&L (Income accounts) |
| How much does Customer X owe on Invoice Y? | Payment Ledger / Accounts Receivable |
| Is my bank balance correct? | GL for Bank account + Bank Reconciliation |
| Are debits = credits? | Trial Balance |

---

## 12. User Roles & Permissions

From ERPNext module onboarding, accounting roles:

| Role | Typical User | Can Do |
|------|--------------|--------|
| **Accounts User** | Junior accountant | Create/submit invoices, payments, JEs |
| **Accounts Manager** | Head of accounts | All above + cancel, period close, change masters |
| **Auditor** | External auditor | Read-only access to reports |

**Separation of duties (best practice):**

| Action | Who should do it |
|--------|------------------|
| Create invoice | Sales / Accounts User |
| Approve large payment | Accounts Manager |
| Bank reconciliation | Accounts User |
| Period closing | Accounts Manager only |
| Change Chart of Accounts | Accounts Manager only |

Configure via **Role Permissions Manager** and **User Permissions** (restrict by Company/Cost Center).

---

## 13. Practice Exercises (With Answers)

### Exercise 1 — Basic Debit/Credit

**Q:** You pay ₹12,000 office rent from bank. Write the journal entry.

<details>
<summary>Answer</summary>

| Account | Debit | Credit |
|---------|-------|--------|
| Office Rent | 12,000 | |
| Bank | | 12,000 |

In ERPNext: Journal Entry → Bank Entry or Journal Entry with these accounts.
</details>

---

### Exercise 2 — Sales with Partial Payment

**Q:** Invoice ₹59,000 (incl. tax). Customer pays ₹30,000. What is outstanding? What GL entries on payment?

<details>
<summary>Answer</summary>

**Outstanding:** ₹59,000 − ₹30,000 = **₹29,000**

**Payment GL:**

| Account | Debit | Credit |
|---------|-------|--------|
| Bank | 30,000 | |
| Debtors | | 30,000 |
</details>

---

### Exercise 3 — Identify the Error

**Q:** A junior accountant submits a Journal Entry with Total Debit ₹50,000 and Total Credit ₹49,500. Can they submit?

<details>
<summary>Answer</summary>

**No.** ERPNext requires Difference = 0. They must use **Make Difference Entry** to add ₹500 to the short side, or fix the amounts. Double-entry rule: debits must equal credits.
</details>

---

### Exercise 4 — Purchase Impact

**Q:** Purchase Invoice for ₹118,000 (₹100,000 + 18% GST). Which accounts increase/decrease?

<details>
<summary>Answer</summary>

| Account | Effect |
|---------|--------|
| Expense or Stock | +₹100,000 (Debit) |
| GST Input (Tax asset) | +₹18,000 (Debit) |
| Creditors (Payable) | +₹118,000 (Credit) |

You owe supplier ₹118,000 until paid.
</details>

---

### Exercise 5 — Report Selection

**Q:** Which report shows if Customer "Beta Corp" still owes you money and for how long?

<details>
<summary>Answer</summary>

**Accounts Receivable** (detailed, with aging) or **Accounts Receivable Summary** (one line per customer).

Filter by Customer = Beta Corp.
</details>

---

### Exercise 6 — Credit Note Math

**Q:** Original invoice ₹11,800. Full payment received. Credit note issued for ₹2,360. What happens to customer balance?

<details>
<summary>Answer</summary>

Customer paid ₹11,800 in full → balance was ₹0.  
Credit note ₹2,360 → ERPNext creates **negative outstanding** or **credit balance** of ₹2,360.

Customer is owed ₹2,360 (refund due) OR can apply to future invoices.

Check **Customer Credit Balance** report.
</details>

---

### Exercise 7 — Period Closing

**Q:** After Period Closing Voucher for FY 2024-25, what happens to Sales account balance?

<details>
<summary>Answer</summary>

Sales (Income) account balance is **transferred to Retained Earnings** and Sales resets to **zero** for the new fiscal year. Balance Sheet accounts (Bank, Debtors, etc.) **carry forward** their balances.
</details>

---

## 14. Pro Interview Questions (Self-Test)

Test yourself — if you can answer these without looking, you're at **pro level** for ERPNext Accounting:

1. What is the difference between **Posting Date** and **Clearance Date**?
2. When does ERPNext create Payment Ledger entries vs only GL entries?
3. What is the purpose of **Debit To** on Sales Invoice?
4. Why can't you post directly to a **Group** account?
5. What happens if you submit Purchase Invoice with **Update Stock** checked?
6. Explain **Unallocated Amount** on Payment Entry.
7. What is **Immutable Ledger** and when would you enable it?
8. How is **Exchange Rate Revaluation** different from a normal invoice?
9. What does **Period Closing Voucher** do to P&L accounts?
10. What is the difference between **Payment Reconciliation** and **Bank Reconciliation**?

<details>
<summary>Answer Key</summary>

1. **Posting Date** = when entry hits books; **Clearance Date** = when bank actually processed (cheques/transfers).
2. **Payment Ledger** created when GL involves Receivable or Payable account types — tracks invoice-wise outstanding.
3. **Debit To** = the Receivable ledger (Debtors) where customer balance is tracked.
4. Group accounts are containers only — transactions must post to **ledger** (non-group) accounts.
5. Stock ledger updated + COGS/stock accounts affected in addition to payable/expense entries.
6. Payment received/made but **not yet linked** to any specific invoice in References table.
7. Prevents deletion/modification of submitted GL rows for audit compliance — use reversing entries instead.
8. **Revaluation** adjusts foreign currency balances for rate changes without a commercial invoice.
9. Transfers net P&L balance to Retained Earnings; income/expense accounts zero out for new FY.
10. **Payment Reconciliation** = match payments to **invoices/parties**; **Bank Reconciliation** = match book bank balance to **bank statement**.
</details>

---

## What's Next?

| If you want to... | Do this |
|-------------------|---------|
| Deep dive theory | Read Part 1: [ERPNext-Accounting-Master-Guide.md](./ERPNext-Accounting-Master-Guide.md) |
| Video learning | [Frappe School Accounting Course](https://school.frappe.io/lms/courses/erpnext-accounting) |
| GST India setup | ERPNext docs → Regional → India |
| Explore code | `~/Desktop/old-bench/apps/erpnext/erpnext/accounts/` |
| Practice daily | Repeat Scenarios A–G on test company until automatic |

---

*Part 2 — Practical Workbook. Use alongside your local ERPNext bench for hands-on practice.*
