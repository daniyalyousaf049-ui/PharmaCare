# Weekly KPI Tracker — Excel Workbook Specification

This Markdown file specifies a workbook to create for each weekly gate. **No `.xlsx` workbook is created by this task**, which is limited to Markdown audit deliverables.

## Workbook sheets

### 1. `Weekly KPI`

One row per member per week. Freeze the header row, enable filters, and use data validation for `Status` (`Not Started`, `In Progress`, `Blocked`, `Complete`) and `Tests Passed` (`Yes`, `No`, `N/A`).

| Column | Meaning |
|---|---|
| Week | 1–5 |
| Theme | Weekly theme |
| Member | Daniyal, Abdullah, or Mohsin |
| Feature Branch | Exact `feature/week-N-member-topic` branch |
| PR URL | Link to PR targeting `development` |
| Assigned Files | Count from the weekly sub-part |
| Files Complete | Files reviewed and included |
| Tests Run | Test command/suite |
| Tests Passed | Yes/No/N/A |
| Tests Passed Count | Number passing |
| Tests Failed Count | Number failing |
| Coverage % | Relevant coverage, when measured |
| Defects Opened | Defects identified this week |
| Defects Fixed | Defects closed this week |
| Review Approved By | Reviewer (normally Daniyal) |
| Merged to Development | Date or blank |
| Development Merge SHA | Merge commit hash |
| Promoted to Main | Date or blank |
| KPI Status | Complete/Blocked/In Progress |
| Notes / Evidence | Test output, blocker, or follow-up |

Example rows below are **targets/examples, not reported results**:

| Week | Theme | Member | Feature Branch | Assigned Files | Files Complete | Tests Run | Tests Passed | Coverage % | KPI Status | Notes / Evidence |
|---:|---|---|---|---:|---:|---|---|---:|---|---|
| 1 | Foundation | Daniyal | `feature/week-1-daniyal-foundation` | 10 | 10 target | Foundation render + pytest | Yes target | N/A | Not Started | Login/shell smoke evidence |
| 1 | Foundation | Abdullah | `feature/week-1-abdullah-foundation` | 6 | 6 target | Fresh DB + service tests | Yes target | N/A | Not Started | Two successful initializations |
| 1 | Foundation | Mohsin | `feature/week-1-mohsin-foundation` | 9 | 9 target | `test_pharmacy_services.py` | Yes target | N/A | Not Started | No runtime DB staged |

### 2. `Summary`

One row per week, with optional overall total row.

| Column | Meaning |
|---|---|
| Week | 1–5 or `Overall` |
| Theme | Week name |
| Planned Files | Sum of three assigned file counts |
| Completed Files | Reviewed files merged to `development` |
| File Completion % | Completed / planned |
| Tests Passed | Count |
| Tests Failed | Count |
| Test Pass % | Passed / (passed + failed) |
| Mean Relevant Coverage % | Mean of measured changed-module coverage; leave blank if not measured |
| Open P0/P1 Defects | Count |
| PRs Approved | Count |
| Development Merge SHA | Week's final merge |
| Main Promotion SHA | Release merge, when approved |
| Release Gate | Pass/Blocked |

Example:

| Week | Theme | Planned Files | Completed Files | Tests Passed | Tests Failed | Open P0/P1 Defects | Release Gate |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | Foundation | 25 | 0 target | 0 | 0 | 0 target | Not Started |

### 3. `Known Gaps`

One row per verified blocker or accepted limitation. Keep gaps visible; do not mark a feature complete merely because its backend file exists.

| Column | Meaning |
|---|---|
| Gap ID | Stable ID, e.g. `GAP-EXP-01` |
| Week | Planned resolution week |
| Gap | Concise description |
| Evidence Path | Existing path or `Not present` |
| Severity | P0/P1/P2/P3 |
| Owner | Daniyal/Abdullah/Mohsin |
| Due Gate | Week/release gate |
| Status | Open/In Progress/Accepted/Closed |
| Resolution Evidence | Test, PR, or reviewer note |

Example:

| Gap ID | Week | Gap | Evidence Path | Severity | Owner | Due Gate | Status | Resolution Evidence |
|---|---:|---|---|---|---|---|---|---|
| GAP-EXP-01 | 5 | Expiry dashboard module is empty | `ui/expiry_dashboard.py` | P1 | Abdullah | Week 5 | Open | AppTest render evidence required |

## Weekly target rules

- Target **100% of the assigned files reviewed and accounted for**; tests and data fixtures must not be confused with feature implementation.
- Target **100% pass rate** for the listed tests before a weekly release promotion.
- Target **zero open P0/P1 issues** at a `development` → `main` gate.
- Record actual counts and evidence after runs; do not prefill actual results with targets.
