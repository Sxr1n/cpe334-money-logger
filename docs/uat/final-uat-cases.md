# Final UAT re-test cases — Money Logger

| Item | Value |
|---|---|
| Release under test | `v1.0.0` — commit `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8`, Cloud Run revision `s87ce2df5-00011-dph`, deployed 2026-12-11 (UTC) |
| URL | https://s87ce2df5-4d7hbszvwq-as.a.run.app (check the version at `/api/health` and in the page footer) |
| UAT Team | TH-018_P9 (วอดส์), the Lab 6 UAT Team |
| Earlier cases | `docs/uat/sprint-1-uat-cases.md` v0.7 (Lab 6, accepted on `v0.3.0-rc1`) |
| Document version | 0.3 |

Final handout §3.4: reuse the Lab 6 cases where relevant and re-test the journeys affected by later work. Sprints 2–3 added account management, transfers, corrections, search, favourites, duplicate and reports, so this document adds UAT-06 to UAT-08 for them.

## 1 Accounts and data
The same accounts and private credential handoff as Lab 6: `alice` (USER), `bob` (USER), `admin` (ADMIN). No password appears in this document.

alice's data is **not** reset: her opening balance is already set and Bank is no longer ฿0.00. Therefore:
- **UAT-01 is not re-run as written** (its step 1 sets the first opening balance). Its journey is covered by UAT-06 (new account, opening balance, money movement, income/expense rules) together with UAT-02 to UAT-04.
- UAT-06 to UAT-08 create a new account, **Wallet UAT**, so their expected values are exact. Run them in order; they share Wallet UAT.
- For the reused cases, write down the starting values first and use them in place of the Lab 6 figures.
- If a run of UAT-06 has to be restarted, Wallet UAT already exists (account names are unique, BR-14): name the new one `Wallet UAT 2` and read "Wallet UAT" as that name in UAT-06 to UAT-08.

## 2 Reused Lab 6 cases (steps as in `sprint-1-uat-cases.md` v0.7)
| Case | Re-run? | Change for this run |
|---|---|---|
| UAT-01 | No | Covered by UAT-06 (see §1) |
| UAT-02 | Yes | First note alice's Bank balance **B** (Accounts). Step 2 total = B + 0.01 → "Not enough money in Bank (balance ฿B)". Step 4: Bank still B, card debt and this month's income/expense unchanged, no new History row |
| UAT-03 | Yes | Unchanged (bob's values are already relative). Step 3: alice's Bank shows her current balance |
| UAT-04 | Yes | Step 1 expects the values noted just before the reload, not the Lab 6 figures |
| UAT-05 | Yes, **including step 6** | Unchanged. Step 6 was not run in Lab 6 |

## 3 New cases

### UAT-06 — New cash account, opening balance and transfer (Sprint 2: F-07, F-03, F-09)
- **References:** FR-07, FR-08, FR-14; BR-05, BR-06, BR-14; AC-F07-01, AC-F03-01, AC-F09-01
- **Purpose:** a new account can be created and funded, a transfer moves money between two cash accounts, and neither the opening balance nor the transfer counts as income or expense.
- **Role / precondition:** `alice`. On Overview, note the Cash **Total C0** and this month's **Income I0** and **Expense E0**. On Accounts, note **Bank B0**.

| # | Action | Expected result |
|---|---|---|
| 1 | Accounts → **New account** → Name `Wallet UAT`, Type `Cash` → **Create** | Wallet UAT appears in the cash accounts with "฿0.00 — Set opening balance" |
| 2 | Wallet UAT → **Set opening balance** → Amount `1000.00`, date today → **Save** | Wallet UAT = **฿1,000.00**; its button now says **Edit opening balance** |
| 3 | Make a payment: Paying account Bank, today, total `300.00`, one line **Wallet UAT** under the group *Transfer to my cash account*, `300.00` → **Save Payment** | "Payment recorded successfully!". Bank = B0 − ฿300.00; Wallet UAT = 1,000.00 + 300.00 = **฿1,300.00** |
| 4 | Open Overview | Cash Total = C0 + ฿1,000.00 (the transfer only moves cash between two of alice's accounts). This month: Income still **I0**, Expense still **E0** (opening balance and transfer are not income or expense) |

### UAT-07 — Correct and void a payment, find it in History (Sprint 2: F-11, F-12)
- **References:** FR-19, FR-20, FR-21; BR-01, BR-07; AC-F11-01, AC-F11-04, AC-F11-05, AC-F12-04, AC-F12-07
- **Purpose:** an edit and a void update every balance and the monthly totals, a rejected edit changes nothing, and a filtered History survives a reload.
- **Role / precondition:** `alice` after UAT-06 (Wallet UAT ฿1,300.00; Expense E0).

| # | Action | Expected result |
|---|---|---|
| 1 | Make a payment: from **Wallet UAT**, today, total `200.00`, line Dining `200.00`, note `UAT07 lunch` → **Save Payment** | "Payment recorded successfully!". Wallet UAT = **฿1,100.00**; Overview Expense = E0 + ฿200.00 |
| 2 | History → Text `UAT07` → **Apply**, then reload the page | Exactly one row: Paid, Wallet UAT, ฿200.00. After the reload the Text box still shows `UAT07` and the same single row |
| 3 | Click that row's date → **Edit** → total `250.00`, the Dining line `250.00` → **Save changes** | "Transaction updated"; the detail shows ฿250.00. Wallet UAT = **฿1,050.00**; Overview Expense = E0 + ฿250.00 |
| 4 | **Edit** again → total `5000.00`, line `5000.00` → **Save changes** | Rejected: "Business rule violation." and "Wallet UAT would go below ฿0.00 (−฿3,700.00)" (1,050.00 + 250.00 − 5,000.00); the typed values stay. Back on the detail: still ฿250.00; Wallet UAT still **฿1,050.00** |
| 5 | On the detail → **Void** → **Confirm void** | A **Void** badge; Edit and Void are gone. Wallet UAT = **฿1,300.00**; the History row is marked Void; Overview Expense back to **E0** |

### UAT-08 — Favourite, duplicate and category spending (Sprint 3: F-13, F-14, F-15)
- **References:** FR-22, FR-23, FR-26; BR-06, BR-17; AC-F13-01, AC-F13-04, AC-F14-02, AC-F15-01, AC-F15-02
- **Purpose:** a payment can be kept as a favourite and repeated, the repeat is a normal new payment, and the category report counts only real spending of the current user.
- **Role / precondition:** `alice` after UAT-07 (Wallet UAT ฿1,300.00). Open **Reports** → *Category spending* (this month) and note the **Groceries** amount **G0** (0 if there is no Groceries row) and **Total spending T0**.

| # | Action | Expected result |
|---|---|---|
| 1 | Make a payment: from **Wallet UAT**, today, total `150.00`, line Groceries `150.00`, note `UAT08 market` → **Save Payment** | Wallet UAT = **฿1,150.00** |
| 2 | History → click that row's date → **☆ Add to favourites** | The button changes to **★ Favourite**; the **Favourites** page lists the payment |
| 3 | Favourites → **Duplicate** on that row | Make a payment opens with "Duplicated from the transaction of … — nothing is saved until you click Save", Wallet UAT, total 150.00, Groceries 150.00, note `UAT08 market`, date today. Nothing is saved yet: Wallet UAT still ฿1,150.00 |
| 4 | **Save Payment** | "Payment recorded successfully!"; Wallet UAT = **฿1,000.00**; History has two `UAT08 market` rows |
| 5 | Reports → Category spending | Groceries = G0 + **฿300.00**; Total spending = T0 + **฿300.00**. The voided UAT07 payment and the UAT-06 transfer add nothing |
| 6 | Window B: log in as `bob` → Favourites | alice's `UAT08 market` payment is **not** listed |

## 4 Result record (filled in by the UAT Team)
| Case | Tester (name, team) | Date/time | Version (`/api/health`) | Actual result (what you saw) | PASS / FAIL / BLOCKED | Evidence ID |
|---|---|---|---|---|---|---|
| UAT-02 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 13:30 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Alice Bank ฿33,900.00 and her 4 earlier History rows correct | **PASS** | EV-UAT02 |
| UAT-03 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 13:35 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Steps 1–4, 8 and admin steps 5–7: data separated between alice, bob and admin | **PASS** | EV-UAT03 |
| UAT-04 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 13:40 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Step 4: after log out and log in, Bank ฿33,900.00 and History unchanged | **PASS** | EV-UAT04 |
| UAT-05 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 13:45 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Steps 1–5: admin disabled bob, bob's login refused; step 6: bob enabled again (ACTIVE), login works | **PASS** | EV-UAT05 |
| UAT-06 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 13:55 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Wallet UAT created, opening balance ฿1,000.00, transfer ฿300.00 from Bank → Wallet UAT ฿1,300.00, Bank ฿33,600.00; Cash total ฿34,900.00 (C0 + 1,000); income ฿0.00 and expense ฿0.00 unchanged | **PASS** | EV-UAT06 |
| UAT-07 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 14:07 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Pay ฿200.00 → Wallet UAT ฿1,100.00; filter kept after reload; edit to ฿250.00 → ฿1,050.00; edit to ฿5,000.00 rejected ("Business rule violation.", "Wallet UAT would go below ฿0.00 (−฿3,700.00)"), balance unchanged; void → ฿1,300.00, expense back to ฿0.00. Note and search text `Dining` used instead of `UAT07 lunch` / `UAT07`; same behaviour checked (1 row, filter kept after reload) | **PASS** | EV-UAT07 |
| UAT-08 | TH-018_P9 (name not filled in on the returned record) | 2026-12-13 14:12 (Bangkok) | `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8` | Pay ฿150.00 → ฿1,150.00; ★ Favourite; Duplicate pre-filled with nothing saved; saved → ฿1,000.00, 2 rows; Category spending ฿300.00, void and transfer not counted; bob sees no favourites of alice. Category `Electricity` and note `Groceries (Expense)` used instead of `Groceries` / `UAT08 market`; the same checks apply to that category (฿300.00 = 100.0%) | **PASS** | EV-UAT08 |

Returned record (as received, Thai): `evidence/final/uat-final-record-TH018P9.md`. Result: 7/7 cases PASS, no defect reported, no `[UAT]` Issue opened. The screenshots named in the Evidence IDs are kept by the UAT Team and were not sent with the record.

Report every finding as a GitHub Issue in this repository with a title starting `[UAT]`: case and step, version, what you typed, expected, actual, screenshot.

## 5 Revision history
| Ver | Date | Change | Reason |
|---|---|---|---|
| 0.1 | 2026-12-05 | Draft: reuse plan for UAT-01–05; new UAT-06–08 for Sprint 2–3. Product Team rehearsal of UAT-06–08 on a local build of staging `a598ef3` (temporary Playwright script, not committed): every expected value matched; the exact rejection text of UAT-07 step 4 was taken from it. The rehearsal is not UAT evidence | Final §3.4 (FN-U1 prep) |
| 0.2 | 2026-12-12 | Release under test filled in (`v1.0.0`, `7358faa`, revision `s87ce2df5-00011-dph`) before the handoff | FN-R1 |
| 0.3 | 2026-12-13 | §4 result record filled in from the UAT Team's returned record (7/7 PASS; deviations in UAT-07/08 inputs noted) | FN-U1 |
