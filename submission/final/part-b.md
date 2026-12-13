## B.1 Engineering chain and release history

Every feature followed the same chain: Issue → contract (`spec(Fxx)` commit, reviewed in a PR before code) → failing tests (`test(Fxx): red`, output in `evidence/`) → implementation (`feat(Fxx)`) → teammate-reviewed PR into `staging/sprint-N` with the required CI check `test-and-docker` → release PR to `main` → tag → automatic deploy. The `main` and `staging/**` branches are protected by ruleset `protect-main`: no force-push or deletion, a PR with one approval, merge commits only, and the required check. Up to 2026-12-12, 69 PRs were merged into `main` or `staging/*`, and every one has an approval from the other student (GitHub API).

| Release | Date | `main` commit | Release PR (approved by) | Content | Deployed revision |
|---|---|---|---|---|---|
| `v0.1.0-sprint1` | 2026-11-14 | `e1747cb` | #32 (Leviathan-c137) | Sprint 1: F-01–F-06 (D1) | not deployed as tagged (no cloud yet); the course cloud opened for Lab 5 and the first deploy was release `b903e00` (2026-11-21), then `0831d0b` |
| `v0.2.0-sprint2` | 2026-11-28 | `76aaabc` | #77 (Leviathan-c137) | Sprint 2 F-07–F-12, Sprint 3 F-13–F-16, CHG-01 | `s87ce2df5-00006-bbr` |
| `v0.3.0-rc1` | 2026-11-28 | `a56ebe5` | #85 (Leviathan-c137) | DEF-01 fix, F-08 AC-F08-07 (NFR-05), test clean-up (D2 candidate; Lab 6 UAT) | `s87ce2df5-00007-lk8` |
| `v1.0.0` | 2026-12-11 | `7358faa` | #98 (Leviathan-c137) | Final: application code identical to `v0.3.0-rc1`; final evidence, traceability, DoD review | `s87ce2df5-00010-5nc`, redeployed as `s87ce2df5-00011-dph` (NFR-07 check) |

The Lab 6 controlled-defect exercise (DEF-03) was deployed only as no-traffic revisions `s87ce2df5-00008-yon` / `-00009-jow` and never released to `main` (Part D.4).

## B.2 Issue/PR chain 1 — Sprint 1, F-04 Receive money (author Leviathan-c137, reviewer Sxr1n)

| Step | ID | Date (UTC) | Who | Evidence |
|---|---|---|---|---|
| Issue | #4 "[F-04] Receive money" | opened 2026-11-06, closed 2026-11-13 | opened by Sxr1n, assigned to Leviathan-c137 | |
| Contract | `7dbc7ec` `spec(F01-F06)` in PR #8 | 2026-11-07; PR #8 merged 2026-11-12 | Sxr1n; approved by Leviathan-c137 | `docs/sprints/sprint-1/F04-receive-money.md` (Appendix, page {{page:F04}}) |
| Red | `295c90b` `test(F04): red` | 2026-11-13 | Leviathan-c137 | `evidence/d1/F04-red.txt` (5 API-DB tests fail) |
| Green | `b2a4f70` `feat(F04)` | 2026-11-13 | Leviathan-c137 | `evidence/d1/F04-green.txt` (server 34/34, E2E 4/4) |
| Review | PR #17 `feature/F04-receive-money` → `staging/sprint-1` | review 18:16, approval 18:57 | Sxr1n | substantive findings below |
| Fix after review | `bee70c4` `fix(F04): address PR review …` | 2026-11-13 | Leviathan-c137 | CI run 43482356555 green |
| Staging | merge `edf597b` | 2026-11-13 18:57 | | |
| Release | PR #32 → `main` `e1747cb`, tag `v0.1.0-sprint1` | 2026-11-14 | Sxr1n; approved by Leviathan-c137 | CI run 43585303434 |

Review findings by Sxr1n on PR #17 (quoted from the review):
1. *"`transactions.ts` contains `if (typeof (prisma.account.update as any).mock !== 'undefined')`. That's test-only code in a production route, and it calls the global `prisma` outside `tx`, so a non-throwing spy would apply the balance increment twice."* — fixed: TEST-F04-06 now spies on `postingSteps.updatePrimaryBalance`.
2. *"BR-04 in the contract requires accounts to be 'not archived', but the `findMany` has no `archivedAt: null`."* — fixed in the same commit.
3. Contract header still `SPECIFIED` — changed to TESTED.

## B.3 Issue/PR chain 2 — Sprint 3, F-15 Category spending (author Sxr1n, reviewer Leviathan-c137)

| Step | ID | Date (UTC) | Who | Evidence |
|---|---|---|---|---|
| Issue | #61 "F-15 Category spending (RC workflow)" | opened 2026-11-25, closed 2026-11-27 by release PR #77 | Sxr1n | |
| Contract | `5854c8b` `spec(F15)` in PR #59 | 2026-11-25; PR #59 merged 18:39 | Sxr1n; approved by Leviathan-c137 | `docs/sprints/sprint-3/F15-category-spending.md` (Appendix, page {{page:F15}}) |
| Red | `7f2ea52` `test(F15): red` | 2026-11-25 | Sxr1n | `evidence/d2/F15-red.txt` (6 fail, no route) |
| Green | `0e291ae` `feat(F15)` | 2026-11-25 | Sxr1n | `evidence/d2/F15-green.txt` (server 21 files / 87, E2E 10/10) |
| Review | PR #64 `feature/F15-category-spending` → `staging/sprint-2` | approved 17:16 | Leviathan-c137 | checked the USER guard on `/api/reports` (TEST-F15-05), BR-06 (POSTED EXPENSE lines only), `percentOf` on integer satang, red/green evidence |
| Staging | merge `c10c9b0` | 2026-11-25 18:47 (after the contract PR #59) | | |
| Release | PR #77 → `main` `76aaabc`, tag `v0.2.0-sprint2` | 2026-11-28 | Sxr1n; approved by Leviathan-c137 | Deploy demo run 46064946596 |

## B.4 Contributions

Confirmed by both students on 2026-12-13 (Leviathan-c137 in the PR #99 review, Sxr1n in the team chat). Counts from `git log` and the GitHub API on 2026-12-12:

| Student | Features and work owned | Reviews | Commits |
|---|---|---|---|
| Sxr1n (ศารินทร์) | F-01, F-02, F-06, F-07, F-08, F-12, F-13–F-16; CHG-01 (Lab 7); DEF-01, DEF-03; Lab 5 Docker/CI/CD; releases; SRS/SDS/traceability; PDF builders | 7 PRs by Leviathan-c137 reviewed | 165 |
| Leviathan-c137 (ตันติยวัตร) | F-03, F-04, F-05, F-09, F-10, F-11; Lab 5 rollback (C-05); D1 Part F | 62 PRs by Sxr1n reviewed and approved | 33 |
| Both | Lab 6 UAT of team TH-018_P9 (testing, triage); final UAT handoff; video | | |

## B.5 AI-use declaration

Claude (Anthropic) was used throughout as a coding and writing assistant: it drafted contracts, tests, code, documents and these PDF builders, and ran tests and scripts that produced the evidence files. Students chose every design decision (recorded as D-xx and SD-xx), reviewed each other's PRs themselves (Claude never wrote a review or approved a PR), ran the cloud commands, and checked results against real output. The per-session log is `docs/ai-use.md` in the repository.

## B.6 Known limitations

Listed once in Part D.5 (defects, limitations and technical debt).
