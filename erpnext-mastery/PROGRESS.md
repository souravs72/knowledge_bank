# ERPNext Mastery — Progress Checklist

**Curriculum path:** `~/Desktop/knowledge_bank/erpnext-mastery/`  
**Bench path:** `~/Desktop/frappe-bench`  
**Scan cache:** `erpnext-mastery/_scan_cache.json` (956 DocTypes, 219 reports)

---

## Phase 1 — Codebase Discovery

- [x] Module hierarchy (`docs/00-system-map.md`)
- [x] Business purpose per module
- [x] DocTypes classified (master/transaction/single/tree)
- [x] Reports indexed per module
- [x] Workflows documented (framework + DB-stored)
- [x] Accounting impact matrix
- [x] Module dependencies

## Phase 2 — Learning Roadmap

- [x] `docs/01-learning-roadmap.md` (priority-ordered)

## Phase 3 — Module Guides

- [x] ERPNext modules (21) — `docs/modules/*.md`
- [x] HRMS modules (2)
- [x] Frappe modules (11) — `docs/modules/frappe-*.md`
- [ ] **Enrich** each module with customer-specific narratives (optional pass)

## Phase 4 — Pharma Project

- [x] `docs/project/pharma-implementation.md`

## Phase 5 — Business Processes

- [x] Quote-to-Cash
- [x] Procure-to-Pay
- [x] Inventory Cycle
- [x] Manufacturing Cycle
- [x] Payroll Cycle
- [x] Asset Lifecycle
- [ ] Subcontracting cycle (see `docs/modules/subcontracting.md`)

## Phase 6 — Accounting Foundation

- [x] Debit/Credit
- [x] TB / P&L / BS
- [x] GST/TDS India note
- [x] Transaction GL map
- [ ] Per-voucher worked examples with screenshots (hands-on)

## Phase 7 — Developer Guide

- [x] DocType architecture
- [x] Controllers, hooks, API
- [ ] Query reports deep dive
- [ ] Scheduler catalog from hooks.py

## Phase 8 — Consultant Playbook

- [x] Implementation lifecycle
- [ ] Data migration templates
- [ ] Workshop slide outline

## Phase 9 — Support Engineer

- [x] Common tickets RCA
- [ ] Playbook per ticket category (expand)

## Phase 10 — Exams

- [x] Beginner / Intermediate / Advanced / Consultant
- [ ] Answer keys separate doc (after you attempt)

---

## Regenerate after app upgrade

```bash
cd ~/Desktop/frappe-bench
python3 ~/Desktop/knowledge_bank/erpnext-mastery/scripts/scan_doctypes.py
python3 ~/Desktop/knowledge_bank/erpnext-mastery/scripts/generate_curriculum.py
```

---

## Not in core (document separately)

- [ ] india_compliance app study
- [ ] payments / pos_next on your bench
- [ ] education / healthcare apps

---

**Your next action:** Week 1 — Frappe Core + `docs/modules/frappe-core.md` + Setup module on training site.
