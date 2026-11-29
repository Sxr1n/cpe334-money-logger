# UAT Defect Report — Queue Service System (TH-018_P9)

<!-- Build: python submission/build_report.py submission/lab6/partner-defect-report.md submission/lab6/TH-018_P9-UAT-defect-report.pdf -->

| Item | Value |
|---|---|
| Product Team | วอดส์ (TH-018_P9) |
| UAT Team | TH-059 ("help me") — Sarin Chaiyarat (`Sxr1n`), Tantiyawat Chansiri (`Leviathan-c137`) |
| Application under test | https://s4ea94b90-4d7hbszvwq-as.a.run.app |
| Test plan | `docs/labs/lab-06/uat-plan.md` (branch `docs/lab6-uat-plan`) |
| Tested version | Deployed service on 2026-11-29. `/health` returns no version, so the commit could not be confirmed; the plan states `v1.0.0-sprint1` (`8fe4ee8`) |
| Test session | 2026-11-29, 16:08–16:46 (UTC+7) |
| Accounts used | Customer A, Customer B, Operator 1, Operator 2 (labels only; no passwords in this report) |

## 1 Summary of results

| Case | Category | Result | Notes |
|---|---|---|---|
| UAT-01 | Normal domain journey | **FAIL** | Steps 7 and 9 pass; steps 1, 6 and 8 fail (DEFECT-001, 002, 003) |
| UAT-02 | Business rule / boundary | **PASS** | Join disabled; API 400 `DUPLICATE_TICKET`; still one active ticket |
| UAT-03 | Forbidden role / ownership | **PASS** | 4 requests on Counter A → 403 `FORBIDDEN`; board unchanged |
| UAT-04 | State / persistence | **PASS** | Ticket #2 kept after reload, logout and sign-in in a new tab |

Additional cases from our coverage review (not in the plan):

| ID | What we checked | Result |
|---|---|---|
| X-01 | BR-02: join a CLOSED counter (`counter_id: 2`) → 400 `COUNTER_CLOSED`, no ticket created | PASS |
| X-02 | BR-03: Call Next while #3 is IN_SERVICE → 400 `CUSTOMER_IN_SERVICE`, serving number unchanged; UI shows "Current customer not yet served" | PASS |
| X-03 | Customer cancels a WAITING ticket → "Ticket cancelled.", `my-ticket` → `NO_ACTIVE_TICKET` | PASS |
| X-04 | After Logout, `GET /api/queues/my-ticket` → 401 | PASS |
| X-05 | Sign In form after Logout | **FAIL** (DEFECT-004) |

Notes on the plan (not defects): the join API field is `counter_id`, not `counterId` as written in UAT-02; the duplicate message reads "…for this queue", not "…for this counter". Customer A already held ticket #1 (created 15:41 UTC+7) before our session, so UAT-01 started from that ticket instead of a new join — please confirm your team created it.

## 2 Defects

Severity follows your plan's definitions. All times are UTC+7.

### DEFECT-001 — Public board not shown to signed-out visitors

| Field | Value |
|---|---|
| Linked Case | UAT-01 step 1 (FR-07) |
| Severity | **Major** — an in-scope Sprint 1 feature cannot be reached by its intended user |
| Date & Time | 2026-11-29 16:08, re-checked 16:46 |
| Preconditions | Signed out; Counter A OPEN |
| Steps to Reproduce | 1. Open `/` while signed out. |
| Expected Result | Public Service Board showing Counter A as OPEN |
| Actual Result | Only the Sign In form is shown. At the same moment `GET /api/auth/me` → 401 and `GET /api/board` → 200 with both counters, so the data is public but no page displays it |

![DEFECT-001: `/` while signed out](img/E-B-01-public-root-signed-out.jpg)

### DEFECT-002 — Operator dashboard has no waiting count

| Field | Value |
|---|---|
| Linked Case | UAT-01 step 6 |
| Severity | **Minor** — the operator cannot see whether anyone is waiting before calling |
| Date & Time | 2026-11-29 16:14 |
| Preconditions | Counter A OPEN; Customer A holds ticket #1 WAITING |
| Steps to Reproduce | 1. Sign in as Operator 1. 2. Look at the Operator Dashboard. |
| Expected Result | Waiting count is at least 1 |
| Actual Result | Only Status (OPEN) and Now serving (#0) are shown |

![DEFECT-002: Operator 1 dashboard while Customer A is waiting](img/E-B-01-operator-no-waiting-count.png)

### DEFECT-003 — Customer status update takes longer than 3 seconds

| Field | Value |
|---|---|
| Linked Case | UAT-01 step 8 |
| Severity | **Minor** — notification delay |
| Date & Time | 2026-11-29 16:15 |
| Preconditions | Customer A ticket #1 WAITING; Customer A dashboard open |
| Steps to Reproduce | 1. Operator 1 (separate browser) clicks Call Next Customer. 2. Measure the time until Customer A's badge shows IN_SERVICE. |
| Expected Result | IN_SERVICE within 3 seconds |
| Actual Result | About 8.7 s: ticket `updatedAt` 09:15:13.914Z, page changed 09:15:22.648Z (clock difference ≤ 1 s). The customer page polls `/api/queues/my-ticket` every 4.0 s (measured 3,986–4,014 ms), so 3 s cannot be met even in the best case. Our tab was in the background during the call, which may have added delay |

![DEFECT-003: Customer A after the call (IN_SERVICE)](img/E-B-01a.jpg)

<div style="page-break-before: always"></div>

### DEFECT-004 — Sign In form keeps the previous user's password after Logout

| Field | Value |
|---|---|
| Linked Case | Other (exploratory), related to NFR-02 |
| Severity | **Major** — on a shared counter screen the next person can sign in as the previous user with one click |
| Date & Time | 2026-11-29, 16:08–16:35 |
| Preconditions | None |
| Steps to Reproduce | 1. Sign in as Operator 1 through the form. 2. Without reloading the page, click Logout. 3. Look at the Sign In form. |
| Expected Result | Email and password fields are empty |
| Actual Result | Both fields still hold the previous user's values; clicking Sign In logs that user back in. Seen 5 times in Chrome and Edge with four different accounts; no password was saved in either browser. Not seen when the page is reloaded before Logout |

![DEFECT-004: Sign In form right after Logout (Edge; password shown as dots)](img/E-B-X05-edge.png)

## 3 Requests to the Product Team

1. Tell us the deployed commit and Cloud Run revision, so every result can name the tested version.
2. Confirm who created Customer A's ticket #1 before our session.
3. After each fix: send the Issue/PR, the regression test (red → green), the new deployed version and the reset steps, and we will re-test the original steps.
