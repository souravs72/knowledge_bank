# Debit & Credit (for Developers)

ERPNext stores every financial fact in **`tabGL Entry`** rows created by `make_gl_entries()` in `erpnext/accounts/general_ledger.py`.

## Rules

| Account type | Debit increases | Credit increases |
|--------------|-----------------|------------------|
| Asset | Yes | No |
| Expense | Yes | No |
| Liability | No | Yes |
| Equity | No | Yes |
| Income | No | Yes |

**Double entry:** Sum of debits = sum of credits on every voucher.

## ERPNext fields

Each GL row has: `account`, `debit`, `credit`, `party_type`, `party`, `cost_center`, `voucher_type`, `voucher_no`, `against`, `posting_date`.

## Example: Sales Invoice ₹11,800 (₹10,000 + 18% GST)

| Account | Debit | Credit |
|---------|-------|--------|
| Debtors – Customer | 11,800 | |
| Sales | | 10,000 |
| GST Output | | 1,800 |

Code: `SalesInvoice.get_gl_entries()` — income and tax from item/tax rows.

## Example: Payment Entry ₹11,800 received

| Account | Debit | Credit |
|---------|-------|--------|
| Bank | 11,800 | |
| Debtors | | 11,800 |

Outstanding on invoice → 0 via Payment Ledger.

## Practice exercise

1. Submit a minimal Sales Invoice on training company.
2. Menu: **Accounting → General Ledger** filtered by voucher.
3. Manually verify debits = credits.

## Developer note

Never insert GL rows directly in production — always go through document `submit()` so Payment Ledger and outstanding stay consistent.
