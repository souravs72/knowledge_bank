# Quote-to-Cash (Source-Derived)

**Path in code:** `erpnext/selling/`, `erpnext/stock/doctype/delivery_note/`, `erpnext/accounts/doctype/sales_invoice/`

## Business narrative

A distributor receives interest (Lead), qualifies it (Opportunity), sends a **Quotation**, confirms demand (**Sales Order**), ships goods (**Delivery Note**), bills (**Sales Invoice**), and collects cash (**Payment Entry**).

## Document flow

```mermaid
flowchart LR
    L[Lead] --> O[Opportunity]
    O --> Q[Quotation]
    Q --> SO[Sales Order]
    SO --> DN[Delivery Note]
    DN --> SI[Sales Invoice]
    SI --> PE[Payment Entry]
    SO --> SI
```

| Step | DocType | Module | Submittable | Code entry |
|------|---------|--------|-------------|------------|
| 1 | Lead | CRM | No | `crm/doctype/lead/` |
| 2 | Opportunity | CRM | No | `crm/doctype/opportunity/` |
| 3 | Quotation | Selling | Yes | `selling/doctype/quotation/` |
| 4 | Sales Order | Selling | Yes | `selling/doctype/sales_order/` |
| 5 | Delivery Note | Stock | Yes | `stock/doctype/delivery_note/` |
| 6 | Sales Invoice | Accounts | Yes | `accounts/doctype/sales_invoice/` |
| 7 | Payment Entry | Accounts | Yes | `accounts/doctype/payment_entry/` |

**Mapper functions:** Use UI "Create" buttons — implemented via `frappe.model.mapper.get_mapped_doc` in controllers (e.g. `make_delivery_note` from SO).

## Stock impact

- **Sales Order:** May reserve stock (`Stock Reservation Entry`) if enabled.
- **Delivery Note:** Reduces warehouse qty; posts **Stock Ledger Entry**; with perpetual inventory posts **COGS/Stock GL** via `DeliveryNote.make_gl_entries` → `stock_controller.py`.
- **Sales Invoice** with **Update Stock**: Can skip DN and post stock + revenue in one step (common in retail; dangerous for warehouse discipline).

## Accounting impact

### Sales Invoice (typical credit sale)

| Account | Debit | Credit |
|---------|-------|--------|
| Debtors (Customer) | Grand Total | |
| Income | | Net items |
| Tax liability | | Tax amount |
| COGS (if stock) | Cost | |
| Stock in hand | | Cost |

Implementation: `SalesInvoice.get_gl_entries()` in `sales_invoice.py`.

### Payment Entry

| Account | Debit | Credit |
|---------|-------|--------|
| Bank/Cash | Received | |
| Debtors | | Allocated to invoice |

Updates **Payment Ledger** and invoice outstanding (`update_voucher_outstanding`).

## Settings that change behavior

- **Accounts Settings:** Perpetual inventory, over_billing allowance
- **Selling Settings:** Customer naming, default price list
- **Stock Settings:** Allow negative stock, serial/batch enforcement
- **Company:** Default receivable, income, COGS, stock accounts

## Demo script (15 min)

1. Create **Customer** + **Item** (stock, valuation).
2. **Quotation** → Submit → **Sales Order**.
3. **Delivery Note** from SO → Submit → Stock Ledger.
4. **Sales Invoice** from DN → Submit → GL Entry + outstanding.
5. **Payment Entry** → allocate → GL + closed invoice.
6. Show **Accounts Receivable** and **Gross Profit** reports.

## Troubleshooting

| Issue | Root cause | Fix |
|-------|------------|-----|
| Cannot bill 100% | SO billing % / DN billing status | Check `per_billed` on SO/DN |
| COGS zero | No stock movement or zero valuation | Submit DN; check valuation rate |
| Tax wrong | Item Tax Template / Sales Taxes template | Item master + invoice taxes table |
| GL doesn't match | Cancelled SI not reversed | Cancel properly; use Repost if needed |

## Developer study list

1. `selling_controller.py` — `SellingController`
2. `sales_order.py` — status, reserved qty
3. `delivery_note.py` — `make_gl_entries`
4. `sales_invoice.py` — `get_gl_entries`, returns
5. `payment_entry.py` — allocation logic

## Interview scenarios

1. Customer wants invoice at order time without delivery document — which setting and risks?
2. Partial delivery across two warehouses — which documents?
3. Sales return after payment — document sequence?
