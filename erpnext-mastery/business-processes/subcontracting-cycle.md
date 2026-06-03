# Subcontracting Cycle

**Module:** Subcontracting (13 DocTypes, 3 submittable)

## Flow

```mermaid
flowchart LR
    BO[Subcontracting Order] --> SR[Subcontracting Receipt]
    SR --> SLE[Stock Ledger]
    SR --> GL[GL Entries]
```

| DocType | Role |
|---------|------|
| Subcontracting Inward Order | Material sent to subcontractor |
| Subcontracting Order | Service + supplied items |
| Subcontracting Receipt | Receive finished goods; consume supplied materials |

Controller: `subcontracting_controller.py` — `get_gl_entries` on receipt.

## Link to manufacturing

Alternative to in-house **Work Order** when operation is outsourced (e.g. blister packing).

## Study

`docs/modules/subcontracting.md` + `subcontracting_receipt.py` line 180 `make_gl_entries`
