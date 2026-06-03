# DocType Architecture

## What is a DocType?

A **DocType** = schema + UI + permissions + optional Python controller.

| Artifact | Path pattern |
|----------|--------------|
| Schema | `module/doctype/<name>/<name>.json` |
| Controller | `module/doctype/<name>/<name>.py` |
| Client script | `module/doctype/<name>/<name>.js` |
| Child table | Separate DocType with `istable: 1` |

Database table: `tab<DocType Name>` (spaces allowed in name).

## Docstatus lifecycle

| Value | Meaning |
|-------|---------|
| 0 | Draft |
| 1 | Submitted |
| 2 | Cancelled |

Only `is_submittable` DocTypes use 1/2. Hooks: `before_submit`, `on_submit`, `on_cancel`.

## Naming

- **Naming Series** — `naming_series` field + `Naming Series` tool
- Autoname rules in JSON: `autoname` field

## Child tables

Parent stores children in `items`, `taxes`, etc. — each row is a child DocType with `parent`, `parenttype`, `parentfield`.

## Meta API

```python
frappe.get_meta("Sales Invoice")
frappe.get_doc("Sales Invoice", "SINV-00001")
doc.submit()
```

## ERPNext extension

`hooks.py`:
```python
extend_doctype_class = {"Address": "erpnext.accounts.custom.address.ERPNextAddress"}
```

## Study path

1. Read `frappe/core/doctype/doctype/doctype.json`
2. Create custom DocType in UI → export to app
3. Trace `Sales Invoice` JSON + `sales_invoice.py` submit path
