# Product Definition of Done — final review

| Item | Value |
|---|---|
| DoD reviewed | `docs/dod.md` v0.2 |
| Reviewed on | 2026-12-03, staging `a598ef3` (application code = `v0.3.0-rc1`); release rows updated 2026-12-12 on `v1.0.0` |
| Final release | `v1.0.0` = `7358faa` (release PR #98, approved by Leviathan-c137), deployed as revision `s87ce2df5-00011-dph`; final UAT re-test 7/7 PASS on 2026-12-13 |
| Document version | 0.3 |

Status: **Met** (evidence below) · **Met with exceptions** (exceptions listed) · **Pending v1.0.0** (the check runs on the final release) · **Not met**.

## 1. Features, fixes and changes (F-01–F-16, CHG-01, DEF-01–DEF-03)
| # | Criterion | Status | Evidence | Exceptions |
|---|---|---|---|---|
| 1 | Contract first | Met with exceptions | Contracts before code: Sprint 1 `7dbc7ec` before the first red `e9f9653`; Sprint 2 contracts PR #49 before F-07 red `e25946a`; Sprint 3 contracts PR #59 before F-15 red `7f2ea52`; CHG-01 contract #73 approved 2026-11-27 before red `f8a9b70`; DEF-01 spec `d628f1f` before red `85d87d1` | DEF-02 was fixed on 2026-11-07 (red `7785f76` → fix `b5154a9`) and registered only on 2026-11-28. DEF-03 (controlled exercise) reused the existing AC-F04-08, so it had no new spec commit |
| 2 | Behaviour implemented | Met | All 16 features TESTED; every AC in `docs/traceability.md` §2–§2c is PASS with a commit | — |
| 3 | Planned verification executed | Met | All 120 automated TEST IDs in the traceability have a test of the same name in the code (both directions checked 2026-12-03) and passed on `7358faa`; the 4 per-release NFR checks PASS on the deployed `v1.0.0` (`docs/final/verification-matrix.md`: 57/57 requirements PASS) | — |
| 4 | TDD for rules, defects, changes | Met with exceptions | Red and green outputs with commits in `evidence/d1`, `evidence/d2`, `evidence/lab7`, `evidence/lab6` (feature board in `docs/sessions/STATUS.md`) | Some ACs already passed in their red run because an earlier guard covered them (F-02: 3 tests; TEST-F08-05; TEST-F12-06), each disclosed in its session log. The CHG-01 red of TEST-F05-10 is a missing-function error; the behavioural red is in the API tests |
| 5 | Meaningful tests pass | Met | Run on the tag commit `7358faa`, 2026-12-12: server 140 passed, client 1 passed, E2E 20 passed; 0 failed, 0 skipped (`evidence/final/regression-v1.0.0-7358faa.txt`). No test was disabled or skipped | — |
| 6 | Access rules tested | Met | `docs/traceability.md` §4b: every one of the 19 protected endpoints has 401, 403 and cross-user checks where they apply | The 401 and admin-403 list tests (TEST-F01-05, TEST-F02-04) cover only Sprint 1 endpoints; later endpoints rely on each feature's access AC (TD-06) |
| 7 | Reviewed by the teammate | Met | GitHub API, 2026-12-03: 67 of 67 PRs merged into `main` or `staging/*` have an approval by the other student; the ruleset `protect-main` (since 2026-11-20) requires 1 approval and the `test-and-docker` check | — |
| 8 | Integrated in staging | Met | Every feature PR merged into `staging/sprint-1` or `staging/sprint-2` with CI green (required check) | — |
| 9 | Documents current | Met | Contract revision histories; traceability v0.25; SRS, SDS and features updated with CHG-01; README and `docs/labs/lab05/deployment.md` | Final document versions are re-checked before the PDF |
| 10 | Incomplete work disclosed | Met | No feature or AC is INCOMPLETE; no requirement is NOT RUN on `v1.0.0` | — |

## 2. Release `v1.0.0`
| # | Criterion | Status | Evidence so far |
|---|---|---|---|
| R1 | All features meet §1 | Met | §1 above |
| R2 | Full suite on the release commit, counts recorded | Met | `7358faa`: tsc OK, server 34 files / 140, client 1 + build, E2E 20, Docker build OK; 0 failed, 0 skipped (`evidence/final/regression-v1.0.0-7358faa.txt`, JSON reports in `evidence/final/run-7358faa/`); CI run 48870952525 6/6 |
| R3 | Acceptance check of the main journeys on the integrated build | Met | E2E journeys of every feature (incl. TEST-F06-07) passed on `7358faa`; post-deploy checks on the deployed release (R7) |
| R4 | Release PR reviewed, merged, tag never moved | Met | PR #98 approved by Leviathan-c137 on `df888e7`, merged 2026-12-11 as `7358faa`; annotated tag `v1.0.0`; earlier tags unchanged |
| R5 | Fresh clone migrates, seeds, runs and tests (NFR-11) | Met | Fresh clone of tag `v1.0.0`: 4 migrations, seed, health = `7358faa`, login 200 (`evidence/final/nfr11-v1.0.0.txt`); the tests run on a fresh CI checkout of `7358faa` (run 48870952525) |
| R6 | Known limitations, failed and skipped tests listed | Met | 0 failed, 0 skipped on `7358faa`; DEF-01–03 CLOSED, TD-01–TD-07 open with next actions (`docs/changes.md`) |
| R7 | CI green on the release commit; deployed `/api/health` = release commit; post-deploy checks | Met with exceptions | Deploy demo run 48870952727: `/api/health` = `7358faa`, smoke 4/4; post-deploy 11/11 (`evidence/final/post-deploy-v1.0.0.txt`); NFR-07 redeploy + retrieve PASS, NFR-08 p95 37 ms | Attempt 1 failed at the migration job: Cloud SQL `s87ce2df5-pg` refused connections (409 invalidState) and the live `/api/ready` was 503 on the old release too; the instance was RUNNABLE again shortly after and attempt 2 passed with no change |
| R8 | Independent UAT re-test on the release | Met | TH-018_P9 on `v1.0.0` (`/api/health` = `7358faa`), 2026-12-13: UAT-02–UAT-08 7/7 PASS incl. UAT-05 step 6, no defect (`docs/uat/final-uat-cases.md` §4, `evidence/final/uat-final-record-TH018P9.pdf`); inputs in UAT-07/08 differed from the plan, noted in Part D.3 |

## 3. Revision history
| Ver | Date | Change | Reason |
|---|---|---|---|
| 0.1 | 2026-12-03 | First review against DoD v0.2 before `v1.0.0` | FN-T1 |
| 0.2 | 2026-12-12 | Release rows R1–R7 on `v1.0.0`; items 3, 5, 10 updated | FN-R1 |
| 0.3 | 2026-12-13 | R8 Met: final UAT re-test 7/7 PASS | FN-U1 |
