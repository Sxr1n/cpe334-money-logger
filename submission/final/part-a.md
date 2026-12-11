> Every result in this part comes from the submitted release (cover page). Items marked **TO FILL** are completed after the `v1.0.0` deploy.

## A.1 Product completion

All 16 features of the baseline (Sprints 1–3) and the approved change CHG-01 are implemented. Nothing is INCOMPLETE, WITHDRAWN or deferred. Contracts are in Appendices 4–19. Per-requirement results are in the final matrix (Part C.2).

| F-ID | Feature | Sprint | Requirements | Status | Independent UAT |
|---|---|---|---|---|---|
| F-01 | Authentication and session | 1 | FR-01–FR-03 | TESTED | Lab 6 UAT-03, UAT-04 PASS (`v0.3.0-rc1`) |
| F-02 | Administrator user access | 1 | FR-04, FR-05 | TESTED | Lab 6 UAT-05 PASS for steps 1–4, 7; step 6 re-run in final UAT — **TO FILL** |
| F-03 | Opening balance | 1 | FR-07 | TESTED | Lab 6 UAT-01 PASS |
| F-04 | Receive money | 1 | FR-11 | TESTED | Lab 6 UAT-01, UAT-02 PASS; DEF-01/DEF-03 re-test PASS |
| F-05 | Make a payment or record a charge (+ CHG-01 credit limit) | 1 | FR-12, FR-13, FR-28 | TESTED | Lab 6 UAT-01, UAT-02 PASS |
| F-06 | Overview, summary and history | 1 | FR-06, FR-18, FR-24, FR-25 | TESTED | Lab 6 UAT-01, UAT-04 PASS |
| F-07 | Account management | 2 | FR-08, FR-09 | TESTED | final UAT-06 — **TO FILL** |
| F-08 | Opening balance management | 2 | FR-10 | TESTED | — (automated only; UAT-06 sets a first opening balance, which is F-03) |
| F-09 | Transfers | 2 | FR-14 | TESTED | final UAT-06 — **TO FILL** |
| F-10 | Loans given and taken | 2 | FR-15–FR-17 | TESTED | — (automated only, Part C.2) |
| F-11 | Transaction corrections | 2 | FR-20, FR-21 | TESTED | final UAT-07 — **TO FILL** |
| F-12 | Search and filter history | 2 | FR-19 | TESTED | final UAT-07 — **TO FILL** |
| F-13 | Favourite transactions | 3 | FR-22 | TESTED | final UAT-08 — **TO FILL** |
| F-14 | Duplicate transaction | 3 | FR-23 | TESTED | final UAT-08 — **TO FILL** |
| F-15 | Category spending | 3 | FR-26 | TESTED | — (automated only) |
| F-16 | Period reports | 3 | FR-27 | TESTED | — (automated only) |
| CHG-01 | Credit limit on LOAN_TAKEN | Lab 7 | FR-28, BR-18 | RELEASED (`v0.2.0-sprint2`) | post-deploy checks PASS |

Status becomes ACCEPTED for the features whose final UAT case passes (Part D.3).

## A.2 Program demonstrations on the final release

**TO FILL** after the deploy: captioned screenshots from `v1.0.0`, each with feature/AC IDs, role, starting conditions, steps, expected and actual result and version. Planned journeys:

1. **Cross-sprint journey (persistence)** — bob: new account (F-07), opening balance (F-08), transfer (F-09), payment (F-05), then sign out, sign in again and retrieve the saved transactions in History with a filter (F-12) and the Overview totals (F-06).
2. **Rule rejection** — edit a payment so the paying CASH account would go below ฿0.00 (F-11, TEST-F11-04 / D-12, BR-07): 422 "Business rule violation." with the field message; balances unchanged.
3. **Reports** — Category spending (F-15) and Monthly report (F-16) for the same period agree with the Overview income/expense totals (BR-06: transfers, loans and opening balances excluded).

## A.3 Backend access restrictions

**TO FILL**: a screen dump of real API responses from the deployed release (`curl` with the session cookie):

| Check | Request | Expected |
|---|---|---|
| Unauthenticated | `GET /api/transactions` without a cookie | 401 |
| Forbidden role | admin session → `GET /api/reports/categories` | 403 |
| Forbidden role | bob session → `GET /api/admin/users` | 403 |
| Cross-user record | bob session → `GET /api/transactions/<alice's id>` and `PUT …/favorite` | 404 |

The same three checks exist as automated tests for all 19 protected endpoints (traceability §4b, page {{page:TRACE}} onwards) and run in the final regression (Part D.1).
