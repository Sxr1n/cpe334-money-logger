# Lab 6 Part B — our independent UAT of the partner team's Sprint 1

We are the **UAT Team** here. Fill this file while testing; never copy the partner's expected result into "Actual".

## 1 Partner and release under test
| Item | Value |
|---|---|
| Product Team | วอดส์ (TH-018_P9) — {{PARTNER_A}}, {{PARTNER_B}} (names and IDs filled at PDF build time, not committed) · GitHub `Patitta-23` (repository owner) · Queue and Service Management System |
| Their repository | https://github.com/Patitta-23/TH-018_P9 |
| Sprint 1 release tag / commit | `v1.0.0-sprint1` / `8fe4ee82b32b0d39e654d2cb876ae668f4de0fbc` (from their tag list). Their `main` is at `958e3af` (2026-11-29 04:31 UTC), after the tag |
| Deployed URL and revision | https://s4ea94b90-4d7hbszvwq-as.a.run.app · `/health` returns `{"status":"ok","database":"connected"}` with **no version**. Initial session: the Product Team stated afterwards that it ran `958e3af` (their `main`, not the `v1.0.0-sprint1` tag). Re-test: their release `fd43971` (PR #28, merged 2026-11-29 13:14 UTC); the page bundle changed from `index-D4XBJ85u.js` to `index-CJ7q89lU.js` and contains the fixed code (`waitingCount`, "Waiting in queue"); Cloud Run revision not supplied |
| Their UAT case document | `docs/labs/lab-06/uat-plan.md` on branch `docs/lab6-uat-plan` (read 2026-11-29) |
| Accounts received (labels and roles only, no passwords) | Customer A — CUSTOMER; Customer B — CUSTOMER; Operator 1 — OPERATOR (Counter A); Operator 2 — OPERATOR (Counter B) |
| Testers (both must take part) | Sxr1n (นายศารินทร์ ไชยารัตน์) executed the cases (signed in to each account; Claude drove the browser and recorded results). Leviathan-c137 (นายตันติยวัตร จันทร์ศิริ) joined the session on a Discord call, supported the run and handled communication with the Product Team |
| Sessions | initial 2026-11-29 16:08–16:46 (Bangkok) · re-test 2026-11-29 20:34–20:40 (Bangkok) |

Version note: the running version cannot be read from the application. Every row below says "deployed (unverified, plan says `8fe4ee8`)".

## 2 Execution record
Times are Bangkok (UTC+7). API calls were sent from the signed-in browser tab with `fetch` (same session cookie as the UI).

| Case | Category | Tester | Date/time (Bangkok) | Version | Inputs used | Actual result (what we saw) | Result | Evidence |
|---|---|---|---|---|---|---|---|---|
| UAT-01 | normal journey | Sxr1n | 2026-11-29 16:08–16:16 | deployed (unverified) | Customer A, Operator 1, Counter A | Step 1: `/` shows only a Sign In form to a signed-out visitor; no public board is shown (`GET /api/board` itself answers 200 without a session). Step 4: Customer A already held ticket #1 WAITING (created 15:41, before we started — precondition "no customers in line" not met); dashboard showed `#1`, WAITING, "People ahead 0". Step 6: Operator dashboard shows Status and "Now serving" only — **no waiting count**. Step 7: "Now serving #1" ✅. Step 8: Customer A changed to IN_SERVICE about **8.7 s** after the call (ticket `updatedAt` 16:15:13.914, page changed 16:15:22.648; clock skew ≤ 1 s); the page polls every 4.0 s. Step 9: "Ticket #1 marked as SERVED."; Customer A page shows "No active ticket. Join a queue below."; `my-ticket` → `NO_ACTIVE_TICKET` ✅. After serving, operator and board still show "Now serving #1" | **FAIL** (steps 1, 6, 8) | E-B-01a, E-B-01b, E-B-01-operator-*.png |
| UAT-02 | business rule / boundary | Sxr1n | 2026-11-29 16:10 | deployed (unverified) | Customer A with ticket #1 WAITING on Counter A | Join buttons disabled for both counters. `POST /api/queues/join {"counter_id":1}` → **400** `{"error":"You already have an active ticket for this queue","code":"DUPLICATE_TICKET"}`; `my-ticket` still lists exactly one ticket (#1 WAITING). Note: their plan's body `{"counterId":1}` returns 400 `MISSING_FIELDS` — the field is `counter_id` | **PASS** | E-B-02 |
| UAT-03 | forbidden role / ownership | Sxr1n | 2026-11-29 16:18 | deployed (unverified) | Operator 2, Counter A (id 1) | Dashboard shows only Counter B (CLOSED). `PATCH /api/counters/1/status {"status":"OPEN"}`, `POST /api/counters/1/next`, `POST /api/counters/1/serve`, `PATCH /api/counters/1/status {"status":"CLOSED"}` → all **403** `{"error":"Not your counter","code":"FORBIDDEN"}`. `/api/board` identical before and after (Counter A OPEN, serving 1) | **PASS** | E-B-03 |
| UAT-04 | state / history / persistence | Sxr1n | 2026-11-29 16:20–16:21 | deployed (unverified) | Customer B, Counter A | Joined → "Joined queue! Your number is #2", WAITING. After reload: #2 WAITING. After Logout: `my-ticket` → 401 `UNAUTHORIZED` (session ended on the server). Tab closed, new tab opened (whole browser not closed — the logout already ended the session). After signing in again: #2 WAITING, "People ahead 0", same ticket id 2 | **PASS** | E-B-04a, E-B-04b |

## 2b Coverage review of their cases
| Their Sprint 1 requirement / AC | Covered by their case? | Gap | Extra case we ran (ID) | Result |
|---|---|---|---|---|
| FR-07 public board (unauthenticated) | UAT-01 step 1 | Covered, but fails | — | see DEF-P-01 |
| BR-02 cannot join a CLOSED counter | No | No case | X-01: Customer A `POST /api/queues/join {"counter_id":2}` while Counter B CLOSED → 400 `{"error":"Counter is closed","code":"COUNTER_CLOSED"}`; no ticket created | PASS |
| BR-03 cannot call next while a customer is IN_SERVICE | No | No case | X-02 (16:29): Customer B joined Counter A (#3). Operator 1 `POST /api/counters/1/next` → 200, ticket #3 IN_SERVICE, board serving 3; second `POST /api/counters/1/next` → **400** `{"error":"Current customer not yet served","code":"CUSTOMER_IN_SERVICE"}`, board still serving 3. The UI button shows "Current customer not yet served". Then Mark as Served → "Ticket #3 marked as SERVED." No other customer was waiting (Customer A did not join), so the rejection reason comes from the server's IN_SERVICE check, as its message states | PASS |
| Operator view stays current (exploratory) | No | — | X-06: a second Operator 1 window opened at 16:15 still showed "Now serving #1" after the counter had moved to #3; the operator page does not poll (the customer page polls every 4 s). Observation only — one operator per counter in normal use | — |
| Customer cancels an active WAITING ticket (in their §1.1 scope) | No | No case | X-03 (16:26): Customer B with #2 WAITING clicks Cancel Ticket → "Ticket cancelled.", "No active ticket"; `my-ticket` → 404 `NO_ACTIVE_TICKET`. No confirmation step before cancelling (observation, not a defect) | PASS |
| Session ends on logout | Partly (UAT-04) | Only checked through the UI in their case | X-04: after Logout, `GET /api/queues/my-ticket` → 401 `UNAUTHORIZED` | PASS |
| Sign-in form after logout (exploratory) | No | — | X-05: after Logout the Sign In form still holds the previous user's email **and password** (seen 4 times: Operator 1, Customer A, Operator 2, Customer B; on the 4th, 16:26:53, a script confirmed the password field was non-empty without reading the value) | FAIL → DEF-P-04 |

## 3 Evidence log
Screenshots were taken by the browser tool and show the page only (no address bar or clock); the time is in the table. No password appears in any image.

| Evidence ID | Case / step | Action | Expected | Actual | Time | Version | File |
|---|---|---|---|---|---|---|---|
| E-B-01-operator-no-waiting-count | UAT-01 / 6 | Operator 1 dashboard with Customer A waiting | waiting count ≥ 1 | no waiting count | 16:14 | deployed | `submission/lab6/img/E-B-01-operator-no-waiting-count.png` |
| E-B-01-operator-call-next | UAT-01 / 7 | Call Next Customer | called number shown | "Now serving #1" | 16:15 | deployed | `submission/lab6/img/E-B-01-operator-call-next.png` |
| E-B-01a | UAT-01 / 8 | Customer A page after the call | IN_SERVICE within 3 s | IN_SERVICE after ~8.7 s | 16:15 | deployed | `submission/lab6/img/E-B-01a.jpg` |
| E-B-01-operator-served | UAT-01 / 9 | Mark as Served | SERVED | "Ticket #1 marked as SERVED." | 16:16 | deployed | `submission/lab6/img/E-B-01-operator-served.png` |
| E-B-01b | UAT-01 / 9 | Customer A page after serving | ready state | "No active ticket. Join a queue below." | 16:16 | deployed | `submission/lab6/img/E-B-01b.jpg` |
| E-B-02 | UAT-02 / 2–3 | Customer A dashboard, duplicate join | Join disabled or error | Join disabled; API 400 DUPLICATE_TICKET | 16:10 | deployed | `submission/lab6/img/E-B-02.jpg` |
| E-B-03 | UAT-03 / 2–4 | Operator 2 dashboard | only Counter B | only Counter B; API 403 ×4 | 16:18 | deployed | `submission/lab6/img/E-B-03.jpg` |
| E-B-04a | UAT-04 / 2 | reload | same ticket #2 | #2 WAITING | 16:20 | deployed | `submission/lab6/img/E-B-04a.jpg` |
| E-B-04b | UAT-04 / 6 | sign in again in a new tab | same ticket #2 | #2 WAITING | 16:21 | deployed | `submission/lab6/img/E-B-04b.jpg` |
| E-B-X03 | X-03 | Customer B cancels #2 | ticket cancelled | "Ticket cancelled." | 16:26 | deployed | `submission/lab6/img/E-B-X03.jpg` |
| E-B-X05 | X-05 | Sign In form after Customer B logout | empty form | email still filled; password field non-empty (the capture tool greys out password fields, so the image does not show the dots — retake manually) | 16:26 | deployed | `submission/lab6/img/E-B-X05.png` |
| E-B-X02 | X-02 | Call Next while #3 IN_SERVICE | rejected | "Current customer not yet served" | 16:29 | deployed | `submission/lab6/img/E-B-X02.jpg` |

## 4 Outgoing defect reports

Severities were proposed by Claude and **confirmed by Sxr1n and Leviathan-c137 on 2026-11-29 (Discord call)**, using the definitions in the partner's plan §4. Sent to the partner as DEFECT-001..004 in `TH-018_P9-UAT-defect-report.pdf` (source `submission/lab6/partner-defect-report.md`).

| Sent | How | By | Partner response |
|---|---|---|---|
| 2026-11-29 ~16:53 (Bangkok) | Discord message to the Product Team, PDF attached | Leviathan-c137 | Discord reply (before 20:34): all four accepted and fixed with red → green tests (68/68 in CI); fix PR #27 (approved by a Product Team member), release PR #28 → `main` `fd43971`, deployed. Ticket #1 of Customer A was created by the Product Team. Initial session ran `958e3af` |

### DEF-P-01 Public board not shown to signed-out visitors
| Field | Value |
|---|---|
| Linked case / requirement | UAT-01 step 1, FR-07 |
| Tested version | deployed 2026-11-29 (unverified, plan says `8fe4ee8`) |
| Steps to reproduce | 1. Signed out, open `/`. |
| Expected | Public Service Board with Counter A status OPEN (their UAT-01 step 1, §1.1 "Unauthenticated live display") |
| Actual | Only the Sign In form; no board. `GET /api/board` answers 200 without a session, so the data exists but no page shows it |
| Severity and user impact | Major — a Sprint 1 in-scope feature is not reachable for its intended user |
| Evidence | E-B-01-public-root-signed-out (`submission/lab6/img/E-B-01-public-root-signed-out.jpg`, 16:46: page shows only the Sign In form; at the same time `GET /api/auth/me` → 401, `GET /api/board` → 200 with both counters). The capture tool shows the page only, not the address bar |

### DEF-P-02 Operator dashboard has no waiting count
| Field | Value |
|---|---|
| Linked case / requirement | UAT-01 step 6 |
| Steps to reproduce | 1. Customer A joins Counter A. 2. Sign in as Operator 1. |
| Expected | "waiting count is at least 1" |
| Actual | Dashboard shows Status and Now serving only |
| Severity and user impact | Minor — the operator cannot see whether anyone is waiting before calling |
| Evidence | E-B-01-operator-no-waiting-count |

### DEF-P-03 Customer status update slower than 3 seconds
| Field | Value |
|---|---|
| Linked case / requirement | UAT-01 step 8 |
| Steps to reproduce | 1. Customer A WAITING on Counter A, dashboard open. 2. Operator 1 clicks Call Next Customer in another browser. 3. Time until the Customer A badge shows IN_SERVICE. |
| Expected | IN_SERVICE within 3 seconds |
| Actual | ~8.7 s measured; the page polls `/api/queues/my-ticket` every 4.0 s, so the 3 s target cannot be met even in a foreground tab. Our measuring tab was in the background, which may have slowed the browser's timers — the 4 s interval alone already exceeds 3 s |
| Severity and user impact | Minor — their own template lists "notification delay" as Minor |
| Evidence | E-B-01a |

### DEF-P-04 Sign-in form keeps the previous user's password after logout
| Field | Value |
|---|---|
| Linked case / requirement | none of their cases (exploratory, X-05); related to NFR-02 access control |
| Steps to reproduce | 1. Sign in as Operator 1 through the form. 2. Without reloading the page, click Logout. 3. Look at the Sign In form. |
| Condition found 16:3x | Not seen when the page was reloaded between sign-in and logout: Chrome (Operator 1, reloaded at 16:29) and the tester's Edge window both showed an empty form. All 4 failing observations had no reload in between. Clean reproduction by Sxr1n in Edge (second browser): sign in as Operator 1, Logout without reloading → email `operator1@test.com` and a filled password field (E-B-X05-edge). Reproduced in two browsers under the same condition. The tester never saved a password for this site in Edge, so browser autofill is ruled out |
| Expected | Empty form after logout |
| Actual | Email and password fields still hold the previous user's values; pressing Sign In logs that user back in |
| Severity and user impact | Major — on a shared counter or kiosk the next person can sign in as the previous operator |
| Evidence | E-B-X05-edge (`submission/lab6/img/E-B-X05-edge.png`, password shown as dots only); E-B-X05 (Chrome) |

Notes for their plan (not product defects): the API field is `counter_id`, not `counterId`; the duplicate message says "for this queue", not "for this counter".

## 5 Re-test and acceptance decision (filled after their fix)
| Defect | Fixed version | Re-test tester | Date/time | Actual | Result | Evidence |
|---|---|---|---|---|---|---|
| DEF-P-01 | `fd43971` | Sxr1n (Claude in Chrome) | 2026-11-29 20:34 | Signed out (`/api/auth/me` → 401), `/` shows "Public Queue Board" with Counter A OPEN #3 and Counter B CLOSED #0 next to the Sign In form | PASS | `submission/lab6/img/R-01-public-board-signed-out.jpg` |
| DEF-P-02 | `fd43971` | Sxr1n (Operator 1 in Edge) | 2026-11-29 20:36–20:39 | With #4 and #5 waiting, the dashboard shows "Waiting in queue 2". After Call Next twice the page still showed 2 (and "Now serving #5"); after a reload it showed 0, matching the server. The count is right but is not refreshed after the operator's own actions (limitation, Minor) | PASS with limitation | `R-02-operator-after-calls.png`, `R-02-operator-after-reload.png` |
| DEF-P-03 | `fd43971` | Sxr1n (Customer B in Chrome, Operator 1 in Edge) | 2026-11-29 20:35–20:37 | Poll interval measured 2,076–2,096 ms (was 4,000 ms; the partner's note says 3,000 → 2,000). #5 set IN_SERVICE by the server at 13:37:10.558Z; Customer B page showed IN_SERVICE at 13:37:12.929Z = **2.4 s** (target ≤ 3 s), with the Chrome window covered (`visibilityState` hidden) | PASS | `R-03-customer-in-service.jpg` |
| DEF-P-04 | `fd43971` | Sxr1n (Customer B in Chrome) | 2026-11-29 20:37 | Signed in through the form, Logout without reloading (one navigation entry since the page opened): both fields empty; `/api/auth/me` → 401 | PASS | `R-04-form-empty-after-logout.jpg` |

Regression of UAT-02–04 on `fd43971` was not re-run; the re-test exercised join (UAT-01/02 path), call/serve and logout only.


**Final Sprint 1 decision for TH-018_P9, release `fd43971`:** **Accepted with documented minor limitations** — (1) the operator's waiting count is not refreshed after Call Next / Mark as Served until the page is reloaded; (2) `/health` shows no version, so the running commit is taken from the Product Team's release note and the changed page bundle. All Major defects (DEF-P-01, DEF-P-04) are fixed and re-tested. Decided by Sxr1n and Leviathan-c137 on 2026-11-29 (decision proposed by Claude, confirmed by both testers); sign-off (their plan §5 form, both testers named) sent to the Product Team on Discord by Leviathan-c137 at ~20:46 (Bangkok), 2026-11-29.
