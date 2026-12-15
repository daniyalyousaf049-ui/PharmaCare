# Week 2 Plan — Core Pharmacy

## Theme and goal

Deliver medicine and invoice domain behavior, inventory mutations, checkout, procurement/GRN, sales and returns, shift workflows, and reorder support. Preserve integer-paisa accounting, base-unit stock, audit writes, and transaction rollback behavior.

## Sub-parts

| Member | Files (reason) | Dependencies (must merge before) | Commit message | Tests to run | KPI target |
|---|---|---|---|---|---|
| Daniyal (W2-D) | `ui/pos_terminal.py` — primary checkout UI/integration point; `ui/inventory.py` — stock management; `ui/procurement.py` — purchasing UI; `ui/returns.py` — return workflow; `ui/shift_report.py` — shift open/close/report UI; `ui/stock_lookup.py` — user-facing lookup; `utils/formatting.py` — receipt and money presentation. | W1 app/auth/database contract and Abdullah's Week 2 service signatures. | `Daniyal: integrate core pharmacy workflows in the UI` | `python -m pytest tests/test_pharmacy_services.py tests/test_reorder_services.py -q`; smoke-render POS, inventory, procurement, returns, shift and lookup pages. | All assigned pages render; checkout/GRN/return actions report plain-language errors; zero broken core workflows. |
| Abdullah (W2-A) | `models/medicine.py` — medicine, batch/unit and sale rules; `models/invoice.py` — invoice/payment model; `models/procurement.py` — purchase domain; `services/billing_service.py` — checkout, payment and return rules; `services/inventory_service.py` — search and stock adjustment; `services/procurement_service.py` — GRN and supplier ledger/return rules. | W1 `models/user.py`, `repositories/database.py`, and interfaces. | `Abdullah: implement core billing inventory and procurement services` | `python -m pytest tests/test_pharmacy_services.py -q`; verify atomic rollback tests for invalid tender and GRN validation; run full suite before merge. | All billing/GRN tests pass; integer-paisa persisted totals; stock cannot go negative; all state changes audited. |
| Mohsin (W2-M) | `models/reorder.py` — reorder settings/value model; `services/reorder_service.py` — reorder decisions; `services/sales_velocity_service.py` — demand estimates; `services/purchase_order_service.py` — PO lifecycle; `ui/reorder_page.py` — reorder/PO UI; `tests/test_reorder_services.py` — reorder regression tests; `docs/audit/WEEK_2_PLAN.md` — weekly plan record. | W1 schema plus Abdullah's medicine/inventory/procurement APIs; Daniyal's app shell. | `Mohsin: add reorder planning and purchase order coverage` | `python -m pytest tests/test_reorder_services.py tests/test_pharmacy_services.py -q`. | Reorder and existing pharmacy tests 100% green; no invalid PO transition; assigned paths accounted for. |

## Git workflow

- Feature branches: `feature/week-2-daniyal-core-ui`, `feature/week-2-abdullah-pharmacy-services`, `feature/week-2-mohsin-reorder`.
- Push member commits to their feature branches; PR target is `development`.
- Dependency-safe merge order: **Abdullah → Mohsin → Daniyal**. The POS/inventory/procurement UI consumes service APIs; reorder UI follows reorder service/model.
- Daniyal reviews and approves all three PRs. After merged `development` passes both test files and full pytest, Daniyal promotes the weekly release to `main`.

## Definition of Done

- [ ] Checkout, GRN, supplier/customer return, shift and stock-adjustment paths use the service layer.
- [ ] Checkout and GRN rollback tests pass; stock remains nonnegative.
- [ ] Money persistence/calculation stays in integer paisa (no float added to stored money).
- [ ] Reorder suggestions, PO transitions and associated tests pass.
- [ ] The assigned UI pages render and surface validation failures using Streamlit error feedback.
- [ ] Full pytest passes on `development`; Daniyal approves release promotion.

## KPI workbook columns for Week 2

Use common columns plus: `Checkout Tests Passed`, `GRN Tests Passed`, `Rollback Tests Passed`, `Reorder Tests Passed`, `Core UI Pages Rendered`. Target: all assigned workflow tests pass; no high-severity regression.
