# Controllers, Hooks, Events, API

## Controller inheritance (ERPNext)

```
frappe.model.document.Document
  └── AccountsController (accounts_controller.py)
        └── SellingController (selling_controller.py)
              └── SalesInvoice
        └── BuyingController
              └── PurchaseInvoice
  └── StockController (stock_controller.py)
        └── DeliveryNote, PurchaseReceipt, StockEntry
```

Shared logic: taxes, party, currency, item details, GL preview.

## Document hooks

In controller class:
- `validate`, `before_submit`, `on_submit`, `on_cancel`, `on_update_after_submit`

## hooks.py (app level)

From `erpnext/hooks.py` (representative):

| Hook | Use |
|------|-----|
| `doc_events` | Global listeners per DocType |
| `scheduler_events` | Cron jobs |
| `boot_session` | Desk boot data |
| `override_whitelisted_methods` | Replace API methods |
| `fixtures` | Export masters on install |

HRMS mirrors pattern in `hrms/hooks.py`.

## REST API

```
GET  /api/resource/Sales Invoice
POST /api/resource/Sales Invoice
```

Whitelisted methods: `@frappe.whitelist()` in controller.

## Background jobs

```python
frappe.enqueue("module.path.function", queue="long")
```

Stock repost, bulk transaction, payroll — all use queues.

## Permissions

- Role Permission Manager (UI)
- `has_permission` hook in DocType controller
- User Permissions — row-level restriction

## Reports

| Type | Location |
|------|----------|
| Script Report | `report/<name>/<name>.py` + `.js` |
| Query Report | SQL in Report record |
| Report Builder | DB-stored |

## Print formats

Jinja HTML in `print_format/` or Print Format DocType.

## Customization decision tree

1. **Custom Field** — data model change, no new DocType
2. **Client Script** — UI validation/formatting
3. **Server Script** — low-code server (if enabled)
4. **Custom app** — new DocTypes, override classes, hooks

Professional implementations use a **custom app** on bench (you have `ucl_chemist`, `unicom_chemist` as examples).
