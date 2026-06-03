# Support Engineer — Common Tickets & RCA

## Stock mismatch

**Symptoms:** Bin qty ≠ physical; report differs from warehouse app.

**RCA steps:**
1. **Stock Ledger** report — item + warehouse + date range
2. Find last SLE before mismatch date
3. Check draft **Stock Entry**, un-submitted **DN/PR**
4. **Repost Item Valuation** pending? (`tabRepost Item Valuation`)
5. Negative stock allowed?

**Root causes:** Backdated entry, cancelled doc not reversing SLE, bundle serial split bug, manual Bin cache (rare — rebuild from SLE).

## GL mismatch

**Symptoms:** TB off; customer balance wrong.

**RCA:**
1. **General Ledger** by `voucher_no`
2. Payment Ledger vs GL (`payment_ledger` utils)
3. Cancelled invoice still showing outstanding — Payment Entry not allocated
4. **Repost Accounting Ledger** for voucher type

**Root causes:** PE without reference, exchange rate diff, tax account wrong on template.

## Payment issues

- Advance vs unallocated amount — Payment Entry `references` table
- **Unreconcile Payment** (submittable in Accounts) for corrections

## Tax issues

- Wrong template on transaction vs item
- India: missing india_compliance vs expecting core GST

## Permission issues

- Role Profile missing submit on DocType
- User Permission restricting warehouse/company
- Workflow state blocking action — check Workflow Action

## Data import

- Dates as Excel serials
- Company column missing
- Duplicate naming series

## Workflow issues

- Transition condition in Python (`is_transition_condition_satisfied`)
- Self-approval if same user role

## Escalation to dev

Provide: site version, DocType, doc name, traceback from **Error Log**, steps, expected GL rows from `04-transaction-gl-map.md`.
