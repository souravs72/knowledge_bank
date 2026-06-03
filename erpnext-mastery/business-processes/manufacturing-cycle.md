# Manufacturing Cycle (Source-Derived)

**Module:** Manufacturing — 47 DocTypes, 8 submittable.

## Flow

```mermaid
flowchart TD
    BOM[BOM] --> PP[Production Plan]
    PP --> WO[Work Order]
    WO --> JC[Job Card]
    WO --> SE[Stock Entry Manufacture]
    SE --> SLE[Stock Ledger]
```

| DocType | Role |
|---------|------|
| BOM | Bill of materials — raw + operations |
| Work Order | Planned production for qty |
| Job Card | Shop floor time/operations |
| Stock Entry | Material issue + manufacture receipt |
| Production Plan | Aggregate demand from SO/MR |

**Submittable:** BOM, BOM Creator, BOM Update Log, Blanket Order, Job Card, Production Plan, Sales Forecast, Work Order

## Stock & cost

- Raw materials **consumed** via Stock Entry (Manufacture) or backflush per WO setting
- Finished goods received into target warehouse at computed valuation
- GL through `stock_controller` — WIP accounts if configured in Company

## Subcontracting link

Outsourced operations → **Subcontracting** module (`Subcontracting Order`, `Subcontracting Receipt`) — separate cycle in `docs/business-processes/subcontracting.md` (see Subcontracting module guide).

## Demo

1. Item (manufactured) + raw materials with stock
2. Submit **BOM**
3. **Work Order** → Start → **Stock Entry** for manufacture
4. Verify finished goods qty + SLE

## Key files

- `manufacturing/doctype/work_order/work_order.py`
- `manufacturing/doctype/bom/bom.py`
- `stock/doctype/stock_entry/stock_entry.py` (purpose = Manufacture)
