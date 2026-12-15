# Week 1 Plan — Foundation

## Theme and goal

Establish the SQLite/schema and user-model contract, Streamlit login/session shell, launch/dependency setup, and legacy JSON bootstrap. The app should start with the expected role/session state and preserve the existing pharmacy service tests.

> **Framework note (verified):** Live repo is **Streamlit**, not Tkinter.
> Evidence: `README.md`, `requirements.txt` (streamlit dependency), `.streamlit/config.toml`.
> All UI paths below use Streamlit page/module names — no `*_window.py` Tkinter names.

## Sub-parts

| Member | Files (reason) | Dependencies (must merge before) | Commit message | Tests to run | KPI target |
|---|---|---|---|---|---|
| **Daniyal (W1-D)** — 10 files | `.gitignore` — repository hygiene; `.streamlit/config.toml` — shared theme baseline; `app.py` — application shell and entrypoint; `requirements.txt` — reproducible dependencies; `startup.bat` — Windows launch path; `ui/__init__.py` — UI package; `ui/common.py` — shared role/session helpers; `ui/login.py` — authentication page; `utils/__init__.py` — utility package; `utils/context.py` — current-user/database context. | **Abdullah's W1 model/database API must land first** (shell depends on user/db contract). | `Daniyal: establish application shell and session foundation` | `python -m compileall .`; `python -m pytest tests/test_pharmacy_services.py -q`; `python -m streamlit run app.py` → verify login render. | 10/10 assigned paths reviewed; login render has no exception; no database/cache/credential file staged. |
| **Abdullah (W1-A)** — 6 files | `models/__init__.py` — domain package; `models/interfaces.py` — shared abstractions; `models/user.py` — credential/role model; `repositories/__init__.py` — repository package; `repositories/database.py` — schema, connections, transactions and bootstrap; `services/__init__.py` — service package. | **None — this is the first merge.** Schema/domain foundation, contract-owned by Abdullah (`docs/BRANCH_CONTRACT.md`). | `Abdullah: establish database and user domain foundation` | `python -m pytest tests/test_pharmacy_services.py -q`; verify fresh init and `PRAGMA user_version`; rerun init to check idempotency. | Fresh DB opens; schema initialized **twice** without error; existing service tests green. |
| **Mohsin (W1-M)** — 9 files | `README.md` — setup and operator documentation; `storage/__init__.py` — storage package; `storage/json_repository.py` — legacy JSON access; `data/inventory.json` — bootstrap inventory input; `data/users.json` — bootstrap users input; `tests/test_pharmacy_services.py` — foundation regression suite; `docs/week1_coverage.txt` — existing coverage evidence; `docs/audit/WEEK_1_PLAN.md` — weekly plan record; `docs/audit/KPI_TEMPLATE.md` — KPI worksheet specification. | Abdullah's schema/bootstrap **and** Daniyal's launch/login shell. Treat JSON inputs as **seed data — do not invent records**. | `Mohsin: document and test foundation workflows` | `python -m pytest tests/test_pharmacy_services.py -q`; confirm JSON bootstrap reads without altering source inputs. | Test pass rate 100%; all assigned data/docs paths checked; no demo secrets beyond documented placeholders. |

**Counts:** 10 + 6 + 9 = **25 paths** (matches master audit Week 1 total).

## Git workflow

- Feature branches: `feature/week-1-abdullah-foundation`, `feature/week-1-daniyal-foundation`, `feature/week-1-mohsin-foundation`.
- Push each member's commits to their feature branch on `origin`; open PRs targeting `development`, **not** `main`.
- **Dependency-safe merge order: Abdullah → Daniyal → Mohsin.**
  - Abdullah's schema/user API **blocks** Daniyal's shell.
  - Daniyal's shell + Abdullah's schema **block** Mohsin's test/docs.
- Daniyal reviews/approves each PR. **Do not merge Daniyal's shell before the user/database API exists.**
- After all three PRs merge to `development`, run Week 1 tests. Daniyal reviews the release diff and promotes `development` → `main`.
- **Never push:** `data/pharmacy.sqlite3`, `*-wal`, `*-shm`, `.env`, caches, credentials.

## Definition of Done

- [ ] Fresh DB init **and** second init both succeed (idempotent).
- [ ] `PRAGMA user_version` returns expected value.
- [ ] User roles + current-user context load through the app shell.
- [ ] Login view renders for **Admin** and **Pharmacist** sessions (no exception).
- [ ] `tests/test_pharmacy_services.py` passes on merged `development`.
- [ ] README setup matches actual Streamlit commands.
- [ ] No runtime DB, cache, or secret included in any PR.
- [ ] Daniyal approves `development` → `main` weekly promotion.
- [ ] `docs/audit/` committed (8 files) — coverage proof intact (91 paths).

## KPI workbook columns for Week 1

Common `Weekly KPI` columns from `KPI_TEMPLATE.md`, plus:
`Fresh DB Init`, `Second Init`, `PRAGMA user_version`, `Login Render (Admin)`, `Login Render (Pharmacist)`, `Foundation Tests Passed`.

**Target:** all yes / 100%; **no DB/cache file in PR**.