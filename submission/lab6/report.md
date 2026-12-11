# CPE334 Lab 6 — Independent user acceptance testing and defect management

<!-- Build: STUDENT_IDS="<id A>,<id B>" PARTNER_STUDENTS="<name A> <id A>;<name B> <id B>" python submission/build_report.py submission/lab6/report.md submission/lab6/lab6.pdf
     Replace every ⟨TODO⟩ with real evidence. Fill the page column of the contents table after the first build. -->

| Item | Value |
|---|---|
| Students | นายศารินทร์ ไชยารัตน์ — {{ID_A}} — `Sxr1n` · นายตันติยวัตร จันทร์ศิริ — {{ID_B}} — `Leviathan-c137` |
| Theme | 7 — Personal Money and Expense Logging System (Money Logger) |
| Sprint 1 scope | F-01 Authentication and session, F-02 Administrator user access, F-03 Opening balance, F-04 Receive money, F-05 Make a payment or record a charge, F-06 Overview, summary and history |
| Repository | https://github.com/Sxr1n/cpe334-money-logger |
| Tested release | baseline `v0.1.0-sprint1` (`e1747cb`); deployed `v0.3.0-rc1` (`a56ebe5`) — a later main release with the approved changes D-10, CHG-01, DEF-01 (UAT cases v0.7) |
| Deployed URL / version | https://s87ce2df5-4d7hbszvwq-as.a.run.app — `/api/health` version `a56ebe5…`, Cloud Run revision `s87ce2df5-00007-lk8` |
| Partner team (both roles) | วอดส์ (TH-018_P9) — {{PARTNER_A}}, {{PARTNER_B}} |
| Independent UAT testers of our product | {{PARTNER_A}}, {{PARTNER_B}} (TH-018_P9) |
| **Final UAT decision on our Sprint 1** | **ACCEPTED** by both TH-018_P9 testers, 2026-11-29, on `v0.3.0-rc1` (`a56ebe5`, revision `s87ce2df5-00007-lk8`) |

## Contents
| Part | Title | Pages | Evidence IDs |
|---|---|---|---|
| A | UAT preparation and handoff (our product) | 1–3 | UAT-01–UAT-05 |
| B | Independent execution (partner's product) | 4–7 | E-B-.. |
| C | Defect reporting and triage | 7–8 | DEF-03 (#92), outgoing reports |
| D | Resolution and independent retest | 8–10 (appendix 11–22) | DEF-03 red/green, PR #93, `uat2` deploys, re-test |

## Version table
| Role | Version | Note |
|---|---|---|
| Sprint 1 baseline | `v0.1.0-sprint1` / `e1747cb` | Deliverable 1 release |
| Deployed for UAT | `v0.3.0-rc1` / `a56ebe5`, revision `s87ce2df5-00007-lk8` | Sprint 1 + approved changes + Sprint 2–3 (out of UAT scope); see UAT cases v0.4 header |
| Defective commit(s) | none in the accepted release; controlled exercise `98efb05` (branch `exercise/lab6-controlled` from `v0.3.0-rc1`) | deployed only as no-traffic revision `s87ce2df5-00008-yon`, tag `uat2` |
| Regression test (red) | TEST-F04-08 on `98efb05`, evidence commit `2783419` | `evidence/lab6/DEF03-red.txt` |
| Fix (green), merge | `34e35a7`, evidence `4769ba2`; PR #93 → `staging/sprint-2` `e855c57` | no release to `main`: the corrected code equals `v0.3.0-rc1` |
| Deployed corrected revision | `4769ba2` as `s87ce2df5-00009-jow`, tag `uat2` (0% traffic) | `/api/health` = `4769ba2…`, `/api/ready` 200; live `s87ce2df5-00007-lk8` (`a56ebe5`) stayed at 100% |

# Part A — UAT preparation and handoff (we are the Product Team)

Credentials were sent privately to the UAT Team through a Discord direct message on 2026-11-28 at 23:44 (UTC+7); this PDF names only account labels and roles.

<!-- include: docs/uat/sprint-1-uat-cases.md -->

# Part B — Independent execution (we are the UAT Team)

<!-- include: docs/uat/partner-uat-execution.md -->

# Part C — Defect reporting and triage

### Findings received about our product
No findings received. The UAT Team reported "Total Defects Reported: 0" and "Release-Blocking Defects: 0" (sign-off record §4) and confirmed no defects after the supplementary run (gap report §5). No `[UAT]` Issue was opened in our repository.

The UAT Team also re-tested **DEF-01** (found by us before UAT, fixed in `v0.3.0-rc1`): PASS on 2026-11-29, so DEF-01 is CLOSED. ### Finding from the controlled exercise (§3.5)
Because the accepted release had no finding, we ran the controlled exercise in Part D. The UAT Team reported **Issue #92** "[UAT] UAT-01 Step 3: Bank balance not updated immediately after Save (no reload)" on version `98efb05`, tester P.D. (`Patitta-23`). Triage (comment on #92, 2026-11-29 19:56): **accepted defect, DEF-03**, because it breaks F-04 AC-F04-08. The reporter rated it Major. We rated it minor, because only the display is wrong: the stored balance and the success message "Recorded ฿100.00 into Bank." are correct. It was fixed and re-tested either way.

The register follows.

<!-- include: docs/changes.md -->

### Outgoing reports
See Part B §4.

# Part D — Resolution and independent retest

### D.1 Controlled defect exercise (§3.5)
The UAT Team accepted `v0.3.0-rc1` with 0 findings, so we ran a controlled exercise. We did not get TA approval first; we chose this ourselves on 2026-11-29. To keep the accepted release healthy, we did the following:
- We reintroduced a defect that we had fixed before (DEF-01) with a new commit on an isolated branch.
- We deployed it as a separate Cloud Run revision with **0% traffic** and its own tag URL.
- The live URL stayed on the accepted revision `s87ce2df5-00007-lk8` (`a56ebe5`) at 100% for the whole exercise. We checked `/api/health` on both URLs after each deploy.
- We told the UAT Team there was a new test version, but not what the defect was.

| Time (UTC+7, 29 Nov) | Step | Evidence |
|---|---|---|
| before 19:46 | Inject: `98efb05` removes the 4-line DEF-01 reload from `ReceiveMoneyPage.tsx` on `exercise/lab6-controlled` (from `v0.3.0-rc1`) | commit `98efb05` |
| before 19:46 | Isolated deploy by Sxr1n (Cloud Shell: `docker build --build-arg APP_VERSION=98efb05…`, push, `gcloud run services update s87ce2df5 --no-traffic --tag=uat2`) → revision `s87ce2df5-00008-yon`, URL https://uat2---s87ce2df5-4d7hbszvwq-as.a.run.app | traffic: `00007-lk8` 100%, `00008-yon` tag `uat2`; `/api/health` = `98efb05…` |
| 19:46 | Report: Issue #92 by the UAT Team (P.D. (`Patitta-23`)), UAT-01 step 3 on `98efb05` | Issue #92 |
| 19:52 | RED: regression test TEST-F04-08 fails on `98efb05` | `evidence/lab6/DEF03-red.txt` (commit `2783419`) |
| 19:56 | Triage on #92: accepted, DEF-03; PR #93 opened | #92 comment, PR #93 |
| — | GREEN: fix `34e35a7` restores the 4 lines; full regression | `evidence/lab6/DEF03-green.txt` (commit `4769ba2`) |
| 20:11 | Review: Leviathan-c137 approved #93 on `4769ba2`; CI run 46264866431 success (6/6 checks) | PR #93 |
| 20:12 | Merge to `staging/sprint-2` (`e855c57`) | PR #93 |
| before 20:14 | Corrected deploy (same commands, `4769ba2`) → revision `s87ce2df5-00009-jow`, tag `uat2` | `/api/health` = `4769ba2…`; live still `a56ebe5` |
| 20:20 | Independent re-test by P.D. (`Patitta-23`) on `4769ba2`: **PASS** | comment on #92 with screenshot |

### D.2 Regression test and output
TEST-F04-08 was written for DEF-01 (`e2e/def01-receive-balance.spec.ts`). It reproduces the reported behaviour directly:

```ts
test('TEST-F04-08 after Save the Receiving account select shows the updated balance without a reload', async ({ page }) => {
  // … log in as alice, create a fresh CASH account, open /receive, select it …
  await page.locator('#totalInput').fill('1.00')
  await page.locator('input[placeholder="0.00"]').nth(1).fill('1.00')
  await page.getByRole('button', { name: 'Save' }).click()
  await expect(page.getByRole('alert')).toContainText('Saved')

  const updated = `${name} (${thb(wallet.balance + 100)})`
  await expect(select.locator('option', { hasText: updated })).toHaveCount(1)
  // … still shown after "Receive another payment" …
})
```

RED on `98efb05` (`npx playwright test --grep "TEST-F04-08"`, excerpt of `evidence/lab6/DEF03-red.txt`):
```
    Error: expect(locator).toHaveCount(expected) failed
    Expected: 1
    Received: 0
  1 failed
    [desktop] › e2e\def01-receive-balance.spec.ts:8:1 › TEST-F04-08 after Save the Receiving account select shows the updated balance without a reload
exit 1
```

GREEN on `34e35a7` (`evidence/lab6/DEF03-green.txt`): server `tsc --noEmit` exit 0, `npm test` 34 files / 140 tests passed; client 1 test passed, build OK; Playwright 20 passed. 0 failed, 0 skipped.

### D.3 Code diff
`98efb05` removes these lines and `34e35a7` restores them exactly (`client/src/pages/ReceiveMoneyPage.tsx`):
```diff
       setSuccessTxn(res)
+      // DEF-01: show the balances after the save without resetting the form; a failed refresh only leaves the old figures
+      api<{ items: AccountItem[] }>('/accounts')
+        .then((r) => setAccounts(r.items.filter((a) => !a.archived)))
+        .catch(() => {})
     } catch (err) {
```
After the fix, `git diff v0.3.0-rc1 4769ba2 -- client server e2e` is empty.

### D.4 Review (PR #93, Leviathan-c137, approved 2026-11-29 20:11 on `4769ba2`)
> This is the Lab 6 §3.5 controlled defect exercise, so the diff to staging is only the two evidence files. The application code after the fix is identical to v0.3.0-rc1 (git diff v0.3.0-rc1 HEAD -- client server e2e is empty).
> Suggested review path: 98efb05: the injected defect. It removes the 4-line DEF-01 reload in ReceiveMoneyPage.tsx; nothing else changes. evidence/lab6/DEF03-red.txt: TEST-F04-08 (the DEF-01 regression test) fails on 98efb05 (toHaveCount(1) → 0), matching #92 UAT-01 step 3. 34e35a7: restores those exact 4 lines. evidence/lab6/DEF03-green.txt: full regression on 34e35a7: server 140/140, client 1/1 + build, E2E 20/20, 0 skipped. CI on 4769ba2 is green 6/6.
> Deployment: both builds went only to the no-traffic uat2 tag (revision s87ce2df5-00008-yon); the live revision s87ce2df5-00007-lk8 (a56ebe5) stayed at 100% throughout.
> Note: Fixes #92 won't auto-close the issue because staging/sprint-2 isn't the default branch. That's intended: #92 stays open until @Patitta-23 re-tests the fixed build on uat2 and confirms.

### D.5 Independent re-test (UAT Team, comment on #92, 2026-11-29 20:20)
| Field | Value |
|---|---|
| Tester | P.D. (`Patitta-23`) (TH-018_P9) |
| Version | `4769ba2d2f26b75ef471e9c30f7ed99f0e6e5f67`, revision `s87ce2df5-00009-jow`, https://uat2---s87ce2df5-4d7hbszvwq-as.a.run.app |
| Actual | alice, Receive money, Bank, 29/11/2026, total 100.00, line Salary 100.00 → Save: "Saved — Recorded ฿100.00 into Bank." and the Receiving account list showed **Bank (฿33,900.00)** without a reload |
| Result | **PASS**; #92 closed, DEF-03 CLOSED |

Data check by the Product Team: alice's History on the live URL (same database) has one ฿100.00 receipt on 29 Nov, and Bank = ฿33,800.00 + ฿100.00 = ฿33,900.00. This matches the re-test. So the run on `98efb05` when #92 was opened left no saved receipt. We asked the UAT Team about that run on #92. The defect on `98efb05` is shown independently by the RED run above.

### Independent Sprint 1 acceptance record (written by the UAT Team)
| Field | Value |
|---|---|
| Decision | **ACCEPTED** (sign-off record §5 and gap report §5) |
| Release tested | `v0.3.0-rc1`, commit `a56ebe5`, Cloud Run revision `s87ce2df5-00007-lk8`, https://s87ce2df5-4d7hbszvwq-as.a.run.app (version confirmed by the testers through `/api/health` and the page footer) |
| Testers | {{PARTNER_A}}, {{PARTNER_B}} (TH-018_P9) |
| Date | 2026-11-29: initial run; supplementary run ~19:10–19:30 (UTC+7) on the same revision |
| Conditions / accepted minor limitations | None listed. The UAT Team notes that UAT-05 step 6 (re-enable bob) has not run and "does not affect the current acceptance decision" (gap report §3) |
| Evidence | Part A §4 result record; both UAT Team records in the Appendix |

## Contributions
| Task | Sxr1n | Leviathan-c137 |
|---|---|---|
| UAT cases and handoff | drafted the cases (with Claude), local rehearsal, reviewed every expected value, sent the handoff and credentials | reviewed and approved the UAT case PRs (#84, #87) |
| Testing the partner | tested the partner's release (Part B) | tested the partner's release (Part B); sent the defect report on Discord |
| Triage / fixes | chose and ran the controlled exercise: both `uat2` deploys, data check of the re-test | triage of the outgoing defect severities with Sxr1n; reviewed and approved PR #93 (DEF-03) |

## AI use
Claude Code helped with the following:
- drafted the UAT cases from the Sprint 1 contracts
- rehearsed them on a local build with a temporary Playwright script, which is not UAT evidence
- prepared the recording templates and this report

The team reviewed every expected value. All partner test results are entered by the testers themselves.

## Known limitations
- The controlled exercise was chosen by the team without asking the TA first (§3.5 asks for the instructor/TA).
- The exercise RED ran locally only: CI runs on `main` and `staging/**`, and the exercise branch is neither. The GREEN head ran in CI (run 46264866431).
- The exercise fix was not released to `main`: `main` already has the correct code (`v0.3.0-rc1`), and a release would move live traffic. Both exercise builds were deployed by hand as no-traffic revisions, not by the Deploy demo workflow.
- The exercise revisions share the live database, so the re-test receipt (฿100.00) also appears in alice's data on the live URL.
- UAT-05 step 6 (re-enable bob) had not been run by the UAT Team when this PDF was built.
- Some initial-run results have a date but no time (UAT-01, -02 steps 1–3, -04); the gap report's runs have times.

# Appendix — UAT Team records for our product
The UAT Team's sign-off record and gap report follow on the next pages, unchanged.

<!-- append-pdf: submission/lab6/appendix-partner-signoff.pdf -->
<!-- append-pdf: submission/lab6/appendix-partner-gap-report.pdf -->
