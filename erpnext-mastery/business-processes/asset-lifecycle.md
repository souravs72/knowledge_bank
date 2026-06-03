# Asset Lifecycle (Source-Derived)

**Module:** Assets — 26 DocTypes, 8 submittable.

## Flow

```mermaid
flowchart LR
    A[Asset] --> ADS[Asset Depreciation Schedule]
    ADS --> DEP[Depreciation Journal Entries]
    A --> AM[Asset Movement]
    A --> AR[Asset Repair]
    A --> AC[Asset Capitalization]
```

| DocType | Purpose |
|---------|---------|
| Asset | Capitalize fixed asset from PI or manual |
| Asset Depreciation Schedule | Periodic depreciation plan |
| Asset Movement | Transfer between locations/companies |
| Asset Repair | Expense or capitalize repair |
| Asset Value Adjustment | Revalue asset |
| Asset Capitalization | Stock/services → asset |

## Accounting

- Acquisition: Debit Fixed Asset, Credit CWIP/Bank/Creditors
- Depreciation: Debit Depreciation Expense, Credit Accumulated Depreciation  
  Logic: `assets/doctype/asset/depreciation.py`, `asset.py` `make_gl_entries`

## Link to purchasing

Purchase Invoice can create **Asset** on submit when item is fixed asset (`is_fixed_asset` on Item).

## Demo

1. Item (Fixed Asset) + Purchase Invoice → Asset
2. Submit Asset → view depreciation schedule
3. Run depreciation (scheduled or manual) → JE
4. **Asset Movement** between departments

## Files

- `assets/doctype/asset/asset.py`
- `assets/doctype/asset_depreciation_schedule/`
