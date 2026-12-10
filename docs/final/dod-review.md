# Product Definition of Done — final review

| Item | Value |
|---|---|
| DoD reviewed | `docs/dod.md` v0.2 |
| Reviewed on | 2026-12-03, staging `a598ef3` (application code = `v0.3.0-rc1`) |
| Final release | `v1.0.0` — **not tagged yet**; rows marked *Pending v1.0.0* are filled from the final run (FN-Q1/FN-R1) and the final UAT re-test (FN-U1) |
| Document version | 0.1 |

Status: **Met** (evidence below) · **Met with exceptions** (exceptions listed) · **Pending v1.0.0** (the check runs on the final release) · **Not met**.

## 1. Features, fixes and changes (F-01–F-16, CHG-01, DEF-01–DEF-03)
| # | Criterion | Status | Evidence | Exceptions |
|---|---|---|---|---|
| 1 | Contract first | Met with exceptions | Contracts before code: Sprint 1 `7dbc7ec` before the first red `e9f9653`; Sprint 2 contracts PR #49 before F-07 red `e25946a`; Sprint 3 contracts PR #59 before F-15 red `7f2ea52`; CHG-01 contract #73 approved 2026-11-27 before red `f8a9b70`; DEF-01 spec `d628f1f` before red `85d87d1` | DEF-02 was fixed on 2026-11-07 (red `7785f76` → fix `b5154a9`) and registered only on 2026-11-28. DEF-03 (controlled exercise) reused the existing AC-F04-08, so it had no new spec commit |
| 2 | Behaviour implemented | Met | All 16 features TESTED; every AC in `docs/traceability.md` §2–§2c is PASS with a commit | — |
| 3 | Planned verification executed | Met with exceptions | All 120 automated TEST IDs in the traceability have a test of the same name in the code (both directions checked 2026-12-03) and passed on `a598ef3` | The 4 per-release NFR checks (TEST-NFR07-01, -08-01, -09-01, -11-01) run on `v1.0.0`; **NFR-08 has never been measured** |
| 4 | TDD for rules, defects, changes | Met with exceptions | Red and green outputs with commits in `evidence/d1`, `evidence/d2`, `evidence/lab7`, `evidence/lab6` (feature board in `docs/sessions/STATUS.md`) | Some ACs already passed in their red run because an earlier guard covered them (F-02: 3 tests; TEST-F08-05; TEST-F12-06), each disclosed in its session log. The CHG-01 red of TEST-F05-10 is a missing-function error; the behavioural red is in the API tests |
| 5 | Meaningful tests pass | Met (pre-final) | Run on `a598ef3`, 2026-12-03: server 140 passed, client 1 passed, E2E 20 passed; 0 failed, 0 skipped. No test was disabled or skipped | Final run on `v1.0.0`: *Pending v1.0.0* |
| 6 | Access rules tested | Met | `docs/traceability.md` §4b: every one of the 19 protected endpoints has 401, 403 and cross-user checks where they apply | The 401 and admin-403 list tests (TEST-F01-05, TEST-F02-04) cover only Sprint 1 endpoints; later endpoints rely on each feature's access AC (TD-06) |
| 7 | Reviewed by the teammate | Met | GitHub API, 2026-12-03: 67 of 67 PRs merged into `main` or `staging/*` have an approval by the other student; the ruleset `protect-main` (since 2026-11-20) requires 1 approval and the `test-and-docker` check | — |
| 8 | Integrated in staging | Met | Every feature PR merged into `staging/sprint-1` or `staging/sprint-2` with CI green (required check) | — |
| 9 | Documents current | Met | Contract revision histories; traceability v0.25; SRS, SDS and features updated with CHG-01; README and `docs/labs/lab05/deployment.md` | Final document versions are re-checked before the PDF |
| 10 | Incomplete work disclosed | Met | No feature or AC is INCOMPLETE. NFR-08 is shown as NOT RUN, not as PASS | — |

## 2. Release `v1.0.0`
| # | Criterion | Status | Evidence so far |
|---|---|---|---|
| R1 | All features meet §1 | Met (pre-final) | §1 above |
| R2 | Full suite on the release commit, counts recorded | Pending v1.0.0 | Earlier releases: `evidence/d1/release-v0.1.0-sprint1.txt`, `evidence/d2/release-v0.2.0-sprint2.txt`, `evidence/d2/release-v0.3.0-rc1.txt` |
| R3 | Acceptance check of the main journeys on the integrated build | Pending v1.0.0 | `v0.3.0-rc1`: TEST-F06-07 journey (`evidence/d2/A1-critical-journey-rc1.txt`) |
| R4 | Release PR reviewed, merged, tag never moved | Pending v1.0.0 | Tags `v0.1.0-sprint1`, `v0.2.0-sprint2`, `v0.3.0-rc1` unchanged |
| R5 | Fresh clone migrates, seeds, runs and tests (NFR-11) | Pending v1.0.0 | `docs/labs/lab05/C-03-fresh-clone.txt` (`v0.1.0-sprint1` era) |
| R6 | Known limitations, failed and skipped tests listed | Pending v1.0.0 | Defect and debt register in `docs/changes.md` |
| R7 | CI green on the release commit; deployed `/api/health` = release commit; post-deploy checks | Pending v1.0.0 | `v0.3.0-rc1`: Deploy demo run 46158159954, post-deploy 11/11 (`evidence/d2/post-deploy-v0.3.0-rc1.txt`) |
| R8 | Independent UAT re-test on the release | Pending v1.0.0 | `v0.3.0-rc1`: ACCEPTED by TH-018_P9 (Lab 6); UAT-05 step 6 still not run |

## 3. Revision history
| Ver | Date | Change | Reason |
|---|---|---|---|
| 0.1 | 2026-12-03 | First review against DoD v0.2 before `v1.0.0` | FN-T1 |
