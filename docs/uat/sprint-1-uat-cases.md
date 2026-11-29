# Sprint 1 UAT cases and handoff — Money Logger (Lab 6, Part A)

| Item | Value |
|---|---|
| Product Team | Sxr1n (นายศารินทร์ ไชยารัตน์), Leviathan-c137 (นายตันติยวัตร จันทร์ศิริ) |
| UAT Team | `<partner team name, students>` |
| Product | Personal Money and Expense Logging System (Theme 7) |
| Sprint 1 baseline | tag `v0.1.0-sprint1`, commit `e1747cb` (application code) |
| Deployed release under test | `a56ebe5` (`a56ebe5112242ab3217f02b6ecea2c27defdccdd`) = tag `v0.3.0-rc1`, deployed 2026-11-28 as Cloud Run revision `s87ce2df5-00007-lk8` (Deploy demo run 46158159954). It contains the Sprint 1 features unchanged in behaviour except the approved changes listed below, plus Sprint 2–3 features that are not part of this UAT |
| Approved changes since `v0.1.0-sprint1` that touch Sprint 1 screens | D-10 (F-08): after an opening balance is set, Accounts shows **Edit opening balance** instead of no button. CHG-01: a Credit Card can have an optional credit limit (none is set on the test accounts). DEF-01: after Save, Receive money shows the new balance in the account list without a reload |
| URL | https://s87ce2df5-4d7hbszvwq-as.a.run.app · running version: open https://s87ce2df5-4d7hbszvwq-as.a.run.app/api/health → `version` must equal the SHA above |
| Accepted-for-test scope | F-01 Authentication and session, F-02 Administrator user access, F-03 Opening balance, F-04 Receive money, F-05 Make a payment or record a charge, F-06 Overview, summary and history (contracts in `docs/sprints/sprint-1/`) |
| Not in scope | Sprint 2–3 features that are visible on the release: Favourites and Reports menus; New account / Rename / Archive / Credit limit and Edit opening balance on Accounts; transfer and loan options in the line lists; Edit / Void / Duplicate / Add to favourites on a transaction page; History filters. **Do not use them during this UAT** (they would change the expected values). Findings about them are welcome but are recorded as outside Sprint 1 scope |

## 1 Accounts (credentials are sent privately, never in this document)
| Label | Role | Used in |
|---|---|---|
| `alice` | USER | UAT-01, UAT-02, UAT-03, UAT-04 |
| `bob` | USER | UAT-03, UAT-05 |
| `admin` | ADMIN | UAT-03, UAT-05 |

Each USER starts with seven synthetic accounts and no money: Bank (Cash), Credit Card (Loan taken), Salary (Income), Dining, Groceries, Electricity, Telecom (Expense). `bob` may have extra accounts and transactions from the Product Team's deployment checks (Lab 5 and Lab 7); his cases use relative values.

## 2 Data setup, sequence and cleanup
- The Product Team does not use `alice` on the deployed release before the UAT session, so alice starts with ฿0.00 everywhere. `bob` was used for the Product Team's Lab 5 deployment demo, so bob's cases use values relative to what you see at the start. Before starting, check on Overview that `alice` shows Cash ฿0.00. If not, stop and tell the Product Team (do not continue with other values).
- **Run the cases in order UAT-01 → UAT-05.** UAT-02 and UAT-04 use the balances left by UAT-01. UAT-03 and UAT-05 do not depend on alice's balances.
- Sprint 1 sets an opening balance once per account and has no edit or delete. The release also has the Sprint 2 edit/void functions, but do not use them to undo your steps: for a re-test the Product Team tells you the expected starting values. Data is synthetic; nothing needs to be cleaned up.
- Dates: "today" means today's date in Thailand (Asia/Bangkok). Amounts are typed in baht with two decimals.
- After a failure, write down the URL, what you typed, what the screen showed, and take a screenshot. Do not retry with different values before recording it.

## 3 Cases

### UAT-01 — Normal journey: opening balance, salary, card purchase, card repayment (normal domain journey)
- **References:** FR-06, FR-07, FR-11, FR-12, FR-13, FR-18, FR-24, FR-25; BR-01, BR-05, BR-06, BR-10; AC-F03-01, AC-F04-01, AC-F05-01, AC-F05-02, AC-F06-02, AC-F06-03, AC-F06-07
- **Purpose:** money moves correctly through Cash, Income, Expense and Loan-taken accounts, and only salary and spending count as income and expense.
- **Role / precondition:** `alice` (USER), all balances ฿0.00 (section 2).

| # | Action | Expected result |
|---|---|---|
| 1 | Open the URL, log in as `alice` | Overview page; navigation shows "Alice Example"; Cash ฿0.00 |
| 2 | Accounts → Bank → **Set opening balance**: amount `5000.00`, date = the 1st of the current month → Save | Bank balance ฿5,000.00; Bank shows "Opening ฿5,000.00 on …" and its button now reads **Edit opening balance** instead of Set opening balance (approved change D-10; do not click it) |
| 3 | Receive money: account Bank, date today, total `30000.00`, one line Salary `30000.00` → Save | "Saved" message: "Recorded ฿30,000.00 into Bank." Without reloading, the Receiving account list shows **Bank (฿35,000.00)** (DEF-01 fix). Bank = 5,000.00 + 30,000.00 = **฿35,000.00** |
| 4 | Make a payment: from Credit Card, date today, total `1200.00`, in "Category / Debt account" choose **Dining (Expense)** `700.00`, then **+ Add Line** and **Groceries (Expense)** `500.00` (both under the group *Spending*) → **Save Payment** | "Payment recorded successfully!" with "Total: ฿1,200.00 from Credit Card on <today>", Dining ฿700.00, Groceries ฿500.00. Credit Card debt = 0 + 1,200.00 = **฿1,200.00**; Bank unchanged ฿35,000.00 |
| 5 | Make a payment: from Bank, date today, total `1200.00`, one line **Credit Card (Outstanding debt: ฿1,200.00)** under the group *Repay a debt*, `1200.00` → **Save Payment** | "Payment recorded successfully!". Bank = 35,000.00 − 1,200.00 = **฿33,800.00**; Credit Card debt = 1,200.00 − 1,200.00 = **฿0.00** |
| 6 | Open Overview | Cash ฿33,800.00; card debt ฿0.00; this month: Income **฿30,000.00**, Expense **฿1,200.00** (700 + 500), Net **฿28,800.00**. The opening balance (5,000) and the card repayment (1,200) are **not** counted as income or expense |
| 7 | Open History | Exactly 3 rows, newest first: Paid · Bank · ฿1,200.00; Paid · Credit Card · ฿1,200.00; Received · Bank · ฿30,000.00 (the opening balance is not a transaction) |

### UAT-02 — Business rules and boundaries (business-rule / boundary case)
- **References:** FR-11, FR-12, FR-13; BR-01, BR-05, BR-07, BR-08; AC-F04-07, AC-F05-05, AC-F05-06, AC-F05-08
- **Purpose:** invalid money movements are refused and change nothing.
- **Role / precondition:** `alice` after UAT-01 (Bank ฿33,800.00, Credit Card debt ฿0.00).

| # | Action | Expected result |
|---|---|---|
| 1 | Receive money: Bank, today, total `1000.00`, one Salary line `900.00` | Message "Lines must add up to the total"; Save is disabled |
| 2 | Make a payment: from Bank, today, total `33800.01`, line Dining `33800.01` → **Save Payment** | Rejected: "Business rule violation." and "Not enough money in Bank (balance ฿33,800.00)"; the typed values stay in the form |
| 3 | Make a payment: from Bank, today, total `0.01`, line **Credit Card** under *Repay a debt*, `0.01` → **Save Payment** | Rejected: "Business rule violation." and "More than the outstanding debt ฿0.00" |
| 4 | Open Overview and History | Still Cash ฿33,800.00, card debt ฿0.00, Income ฿30,000.00, Expense ฿1,200.00, and still 3 history rows — nothing from steps 1–3 was saved |

### UAT-03 — Other users' records and Administrator denial (forbidden role / ownership case)
- **References:** FR-04; BR-11, BR-12; NFR-01, NFR-02; AC-F03-05, AC-F04-05, AC-F06-06, AC-F02-04, AC-F02-05
- **Purpose:** a user sees only their own money; the Administrator cannot see anyone's financial data; a user cannot use admin functions.
- **Role / precondition:** `bob`, `alice`, `admin`. Use a private/incognito window, or log out between users.

| # | Action | Expected result |
|---|---|---|
| 1 | Log in as `bob`. On Overview **write down bob's Cash total B**. Receive money: Bank, today, total `100.00`, line Salary `100.00` → Save. Open History → click the **date** of that row. **Write down the address**, e.g. `<URL>/transactions/42`. Log out | "Saved"; the detail page shows "Received ฿100.00", "Received into Bank", line Salary ฿100.00 (ignore the Edit / Void / Duplicate / Add to favourites buttons — Sprint 2–3) |
| 2 | Log in as `alice`. Open the address from step 1 | "Not found." — no amount, account or note of bob is shown |
| 3 | As `alice`, open History and Accounts | No ฿100.00 receipt; only alice's seven accounts with her balances (Bank ฿33,800.00 if UAT-01 ran) |
| 4 | As `alice`, open `<URL>/admin/users` | "Not allowed." — no user list |
| 5 | Log out. Log in as `admin` | Lands on the Users page listing admin, alice, bob with role and status (Disable buttons for alice and bob). No balances or transactions anywhere |
| 6 | As `admin`, open `<URL>/overview` | "Not allowed." |
| 7 | As `admin`, type each address in the browser bar: `<URL>/api/overview`, `<URL>/api/accounts`, `<URL>/api/transactions` | Each shows `{"error":{"code":"FORBIDDEN","message":"You do not have access to this resource."}}` and nothing else — no balances, accounts or transactions |
| 8 | Log out, then type `<URL>/api/accounts` | `{"error":{"code":"UNAUTHENTICATED","message":"Please log in."}}` — no data without login |

### UAT-04 — History, state and persistence (state / history / persistence case)
- **References:** FR-02, FR-18, FR-24, FR-25; NFR-04; AC-F01-04, AC-F01-08, AC-F06-05, AC-F06-07
- **Purpose:** saved money and history stay correct across reloads, logout/login and redeployment; a logged-out session cannot be reused.
- **Role / precondition:** `alice` after UAT-01 and UAT-02.

| # | Action | Expected result |
|---|---|---|
| 1 | Open Overview and press the browser reload button | Same values as UAT-01 step 6 (Cash ฿33,800.00, Income ฿30,000.00, Expense ฿1,200.00, Net ฿28,800.00) |
| 2 | History → click the date of the row Paid · Credit Card · ฿1,200.00 | Detail shows "Paid ฿1,200.00", "Paid from Credit Card", lines Dining ฿700.00 and Groceries ฿500.00 |
| 3 | Log out. Press the browser Back button or open `<URL>/overview` | Login page; no balances are shown |
| 4 | Log in as `alice` again | Same Overview values and the same 3 history rows |
| 5 | On a later day, or after the Product Team announces a redeployment, log in as `alice` and repeat step 1 | Same values (data survives a redeploy). Record the version from `<URL>/api/health` |

### UAT-05 — Administrator disables and re-enables a user (role case, F-02)
- **References:** FR-01, FR-05; BR-13; AC-F01-02, AC-F01-03, AC-F02-02, AC-F02-03
- **Purpose:** a disabled user is locked out at once, including an already open session, and can log in again after being enabled.
- **Role / precondition:** two browsers or one normal and one incognito window: window A `bob`, window B `admin`.

| # | Action | Expected result |
|---|---|---|
| 1 | Window A: log in as `bob`, stay on Overview | Bob's Overview |
| 2 | Window B: log in as `admin` → Users → **Disable** on bob | bob's status becomes DISABLED |
| 3 | Window A: reload the page | Bob is sent to the Login page (old session no longer works) |
| 4 | Window A: log in as `bob` with his correct password | "Invalid username or password." — the same message as step 5. The username stays; the password box is emptied and shows "Required" (expected) |
| 5 | Window A: log in as `bob` with password `wrong-password` | "Invalid username or password." |
| 6 | Window B: **Enable** bob. Window A: log in as `bob` | bob logs in; his Cash total is still B + ฿100.00 (B from UAT-03 step 1) |
| 7 | Window B: look at the Users page row of `admin` | No Disable button on the admin's own row (an administrator cannot disable their own account, BR-13); admin stays ACTIVE |

## 4 Result record (filled in by the UAT Team)
| Case | Tester (name, team) | Date/time | Version (`/api/health`) | Actual result (what you saw) | PASS / FAIL / BLOCKED | Evidence ID |
|---|---|---|---|---|---|---|
| UAT-01 | P.D., TH-018_P9 | 2026-11-29 (time not recorded) | `a56ebe5`, revision `s87ce2df5-00007-lk8` | Income ฿30,000 and expense ฿1,200 recorded; Overview Cash ฿33,800.00, Net ฿28,800.00. Step 3: right after Save the Receiving list showed **Bank (฿35,000.00)** without a reload (DEF-01 re-test, gap report §4) | PASS | FIG-PARTNER-01; gap report §4 |
| UAT-02 | N.K., TH-018_P9 | 2026-11-29; step 4 ~19:25 | `a56ebe5`, revision `s87ce2df5-00007-lk8` | ฿33,800.01 rejected ("Not enough money in Bank (balance ฿33,800.00)"); ฿0.01 card repayment rejected ("More than the outstanding debt ฿0.00"). Step 4: Overview still Cash ฿33,800.00, Income ฿30,000.00, Expense ฿1,200.00, Net ฿28,800.00; History still 3 rows | PASS | FIG-PARTNER-02, -03; gap report GAP-02 |
| UAT-03 | P.D., TH-018_P9 (steps 1–3: TH-018_P9, tester not named in the gap report) | 2026-11-29; steps 1–3 ~19:15 | `a56ebe5`, revision `s87ce2df5-00007-lk8` | bob's ฿100.00 receipt saved; alice opening its URL saw "Not found."; alice's History 3 rows, Bank ฿33,800.00, no bob data. alice at `/admin/users`: "Not found."; admin on a financial page: "Not allowed." | PASS | FIG-PARTNER-04, -05; gap report GAP-01 |
| UAT-04 | N.K., TH-018_P9 | 2026-11-29 | `a56ebe5`, revision `s87ce2df5-00007-lk8` | Same balances after a hard reload and after logging in again (Cash ฿33,800.00, Income ฿30,000.00, Expense ฿1,200.00, Net ฿28,800.00) | PASS | FIG-PARTNER-06 |
| UAT-05 | P.D., TH-018_P9 | 2026-11-29 ~00:54–00:55 | `a56ebe5`, revision `s87ce2df5-00007-lk8` | admin disabled bob → DISABLED; bob's open session went to the Login page; bob's log-in refused with "Invalid username or password." (password box emptied, "Required"); no Disable button on admin's own row. Step 5 (wrong password) not recorded separately. **Step 6 (Enable bob, Cash B + ฿100.00) not run** | PASS for steps 1–4 and 7; step 6 NOT RUN | FIG-PARTNER-07 to -10; gap report §3 note |

Transcribed by the Product Team on 2026-11-29 from the UAT Team's two records: the sign-off record (initial run) and the gap report (supplementary run ~19:10–19:30 on the same revision). Both are attached to the Lab 6 PDF; they name the testers (P.D., N.K.) in full with student IDs, which are kept out of this public repository. No finding was reported and no `[UAT]` Issue was opened.

Report every finding as a GitHub Issue in this repository (https://github.com/Sxr1n/cpe334-money-logger/issues/new) with a title starting `[UAT]` — the Product Team adds the `lab6` label — or in the shared handoff sheet, with: case/step, version, what you typed, expected, actual, screenshot.

## 5 Revision history
| Ver | Date | Change | Reason |
|---|---|---|---|
| 0.1 | 2026-11-20 | Initial UAT cases UAT-01–UAT-05 and handoff | Lab 6 Part A |
| 0.2 | 2026-11-20 | Exact screen texts (payment success, rejection messages, history rows, detail page) after a Product Team rehearsal of all five cases on a local build of the same code (all steps gave the expected results). The rehearsal is not UAT evidence | Make the cases executable without explanations |
| 0.3 | 2026-11-21 | bob's expected values made relative (bob was used for the Lab 5 live demo); alice stays untouched | Deployed data is shared with the Lab 5 evidence |
| 0.4 | 2026-11-28 | Release under test is now a later main release (Sprint 1 + approved changes + Sprint 2–3). Listed the approved changes that touch Sprint 1 screens (D-10, CHG-01, DEF-01) and the visible out-of-scope functions; UAT-01 step 2 button text, step 3 updated account list, exact option names in the line lists; Issue title prefix instead of a label. Product Team rehearsal of all five cases on a local build of the candidate code (`6a46b12`): every expected result matched the screen. The rehearsal is not UAT evidence | Deployed release changed after v0.3 |
| 0.5 | 2026-11-28 | Filled the release under test (`v0.3.0-rc1`, `a56ebe5`) and the URL after the deploy | D2-RC |
| 0.6 | 2026-11-28 | Added the deployed Cloud Run revision to the release under test (Lab 6 handout §3.1 asks for tag/commit and deployed revision) | Lab 6 |
| 0.7 | 2026-11-29 | §4 result record filled from the UAT Team's sign-off record and gap report (cases unchanged) | Lab 6 Part B results received |
