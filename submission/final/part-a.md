> Screenshots and API dumps in A.2–A.3 were taken on a local build of tag `v1.0.0` (`7358faa`; the footer shows the API version) with a fresh seeded database, so the shared cloud data used by the UAT Team was not changed. The same release on the cloud passed the post-deploy checks, including the 401/403/404 cases (Part D.6). Script output with every request and response: `evidence/final/A-demo-run.txt` (excerpt in A.3).

## A.1 Product completion

All 16 features of the baseline (Sprints 1–3) and the approved change CHG-01 are implemented. Nothing is INCOMPLETE, WITHDRAWN or deferred. Contracts are in Appendices 4–19. Per-requirement results are in the final matrix (Part C.2).

| F-ID | Feature | Sprint | Requirements | Status | Independent UAT |
|---|---|---|---|---|---|
| F-01 | Authentication and session | 1 | FR-01–FR-03 | ACCEPTED | Lab 6 UAT-03, UAT-04 PASS (`v0.3.0-rc1`); final UAT-03, UAT-04 PASS |
| F-02 | Administrator user access | 1 | FR-04, FR-05 | ACCEPTED | Lab 6 UAT-05 PASS for steps 1–4, 7; final UAT-05 PASS incl. step 6 (enable) |
| F-03 | Opening balance | 1 | FR-07 | ACCEPTED | Lab 6 UAT-01 PASS; final UAT-06 steps 1–2 PASS |
| F-04 | Receive money | 1 | FR-11 | ACCEPTED | Lab 6 UAT-01, UAT-02 PASS; DEF-01/DEF-03 re-test PASS; final UAT-02 PASS |
| F-05 | Make a payment or record a charge (+ CHG-01 credit limit) | 1 | FR-12, FR-13, FR-28 | ACCEPTED | Lab 6 UAT-01, UAT-02 PASS; final UAT-07, UAT-08 payments PASS |
| F-06 | Overview, summary and history | 1 | FR-06, FR-18, FR-24, FR-25 | ACCEPTED | Lab 6 UAT-01, UAT-04 PASS; final UAT-04, UAT-06 step 4 PASS |
| F-07 | Account management | 2 | FR-08, FR-09 | ACCEPTED | final UAT-06 PASS |
| F-08 | Opening balance management | 2 | FR-10 | TESTED | — (automated only; UAT-06 sets a first opening balance, which is F-03) |
| F-09 | Transfers | 2 | FR-14 | ACCEPTED | final UAT-06 step 3 PASS |
| F-10 | Loans given and taken | 2 | FR-15–FR-17 | TESTED | — (automated only, Part C.2) |
| F-11 | Transaction corrections | 2 | FR-20, FR-21 | ACCEPTED | final UAT-07 steps 3–5 PASS |
| F-12 | Search and filter history | 2 | FR-19 | ACCEPTED | final UAT-07 step 2 PASS (search text differed, see Part D.3) |
| F-13 | Favourite transactions | 3 | FR-22 | ACCEPTED | final UAT-08 steps 2, 6 PASS |
| F-14 | Duplicate transaction | 3 | FR-23 | ACCEPTED | final UAT-08 steps 3–4 PASS |
| F-15 | Category spending | 3 | FR-26 | ACCEPTED | final UAT-08 step 5 PASS |
| F-16 | Period reports | 3 | FR-27 | TESTED | — (automated only) |
| CHG-01 | Credit limit on LOAN_TAKEN | Lab 7 | FR-28, BR-18 | RELEASED (`v0.2.0-sprint2`) | post-deploy checks PASS |

ACCEPTED = TESTED and passed by the independent UAT Team on a release (Lab 6 on `v0.3.0-rc1`, final re-test on `v1.0.0`, Part D.3). F-08, F-10 and F-16 stay TESTED: no UAT case covers them, their acceptance criteria pass in the automated tests on `v1.0.0`.

## A.2 Program demonstrations on the final release

Role: bob (USER). Starting conditions: seeded accounts, Bank opening balance ฿10,000.00 on 2026-12-01 (set through the API before the first screenshot), no transactions. Date of the run: 2026-12-12 (Asia/Bangkok). Version: `v1.0.0` (`7358faa`).

### Journey 1 — accounts, money movement and persistence (F-03, F-04, F-05, F-06, F-07, F-09, F-12)

| Step | Feature / AC | Action | Expected | Actual |
|---|---|---|---|---|
| 1 | F-07 AC-F07-01, F-03 | Accounts → New account "Wallet" (Cash) → Set opening balance ฿500.00 | Wallet listed with ฿500.00 | as expected (Figure A-1) |
| 2 | F-04 AC-F04-01 | Receive money: Bank ← Salary ฿30,000.00, note "Final demo salary" | "Saved"; Bank + ฿30,000.00 | as expected (Figure A-2) |
| 3 | F-09 AC-F09-01 | Make a payment: Bank → Wallet ฿300.00 ("Transfer to my cash account") | Bank − 300, Wallet + 300, not income/expense | as expected (A-demo-run: Bank 3,970,000, Wallet 80,000 satang) |
| 4 | F-05 AC-F05-01 | Make a payment from Wallet ฿650.00 split Dining ฿450.00 + Groceries ฿200.00 | lines balanced; Wallet − 650 | as expected (Figure A-3) |
| 5 | F-01, F-06 AC-F06-02, AC-F06-03, BR-06 | Log out, log in again, Overview | Bank ฿39,700.00, Wallet ฿150.00, cash ฿39,850.00; month income ฿30,000.00, expense ฿650.00 (the transfer and the opening balances are not counted) | as expected (Figure A-4) |
| 6 | F-12 AC-F12-04 | History, Text "final demo" | the 3 saved transactions | as expected (Figure A-5) |
| 7 | persistence (backend) | `GET /api/transactions?q=final demo` and `GET /api/overview` in the new session | the stored rows and balances | as expected (A.3 dump) |

![Figure A-1 — F-07: new CASH account Wallet with its opening balance ฿500.00](img/a2-01-accounts-new-wallet.png)

![Figure A-2 — F-04: salary ฿30,000.00 received into Bank](img/a2-02-receive-salary.png)

![Figure A-3 — F-05: payment from Wallet split into two EXPENSE lines, balanced before submit](img/a2-03-pay-split-form.png)

![Figure A-4 — F-06 after logging out and in again: balances and this month's income/expense (transfer and opening balances excluded, BR-06)](img/a2-04-overview-after-relogin.png)

![Figure A-5 — F-12 History filtered by text after logging in again](img/a2-05-history-filter-after-relogin.png)

### Journey 2 — rule rejection (F-11, TEST-F11-04 / D-12, BR-07)

Edit the ฿650.00 payment to ฿2,000.00 (Dining ฿1,800.00 + Groceries ฿200.00). Wallet would go from ฿150.00 to −฿1,200.00. Expected: rejected, nothing changed. Actual: "Business rule violation." and the field message "Wallet would go below ฿0.00 (−฿1,200.00)"; the entered values stay in the form (Figure A-6). The same edit through the API returns `422 RULE_VIOLATION`, and `GET /api/overview` is identical before and after (A.3 dump). The edit form shows Wallet as ฿800.00: its balance with this payment taken out, which is what the edit can use.

![Figure A-6 — F-11 edit rejected by D-12 / BR-07](img/a2-06-edit-rejected.png)

### Journey 3 — reports agree with the overview (F-15, F-16, BR-06)

Category spending for December: Dining ฿450.00 (69.2%), Groceries ฿200.00 (30.8%), total ฿650.00. Monthly report for Dec 2026: income ฿30,000.00, expense ฿650.00, net ฿29,350.00, the same as the Overview. The ฿300.00 transfer appears in neither (Figure A-7).

![Figure A-7 — F-15 Category spending and F-16 Monthly report](img/a2-07-reports.png)

## A.3 Backend access restrictions

Real API responses from the same run (no session, admin and bob; alice owns transaction 4). A hidden menu is not the protection: these are direct HTTP requests.

| Check | Request (who) | Expected | Actual |
|---|---|---|---|
| Unauthenticated | `GET /api/transactions`, `GET /api/admin/users` (no session) | 401 | 401, 401 |
| Forbidden role | `GET /api/reports/categories`, `GET /api/transactions/4` (admin) | 403 | 403, 403 |
| Forbidden role | `GET /api/admin/users` (bob) | 403 | 403 |
| Cross-user record | `GET /api/transactions/4`, `PUT /api/transactions/4/favorite`, `POST /api/transactions/4/void` (bob) | 404, alice's record unchanged | 404, 404, 404; alice still sees it POSTED, not favourite |

The same checks are automated for all 19 protected endpoints (traceability §4b, page {{page:TRACE}} onwards) and pass in the final regression (Part D.1).

<!-- code: evidence/final/A-demo-run.txt -->

![Figure A-8 — administrator: the user list is available](img/a3-01-admin-users.png)

![Figure A-9 — administrator opening a financial page: "Not allowed." (the API answers 403)](img/a3-02-admin-financial-denied.png)
