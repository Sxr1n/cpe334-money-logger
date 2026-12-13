## D.1 Final build and regression

| Item | Value |
|---|---|
| Commit | `7358faa` = tag `v1.0.0` on `main` (release PR #98). Application code identical to `v0.3.0-rc1`: `git diff a56ebe5 7358faa -- server/src client/src server/prisma e2e Dockerfile package.json playwright.config.ts .github` is empty |
| CI on the release commit | run 48870952525 (and the `test` job of Deploy demo run 48870952727): server tests, client build, E2E, Docker image build, secret scan — 6/6 success |
| Local run (JSON reports for the matrix) | 2026-12-12, Windows, `PW_CHANNEL=chrome`; reports in `evidence/final/run-7358faa/` |
| Commands | `cd server && npx tsc --noEmit && npx vitest run` · `cd client && npx vitest run && npm run build` · `npx playwright test` · `docker build .` |
| Server | tsc OK; 34 files, **140 passed**, 0 failed, 0 skipped |
| Client | **1 passed**; build OK |
| E2E | **20 passed**, 0 failed, 0 skipped |
| Docker | image build OK |

The two "Failed to … Simulated … failure" lines in the server output are logged by the atomicity tests TEST-F04-06 and TEST-F11-09, which inject a failure on purpose; both tests pass.

<!-- code: evidence/final/regression-v1.0.0-7358faa.txt -->

## D.2 Test excerpts

Both tests run against a real PostgreSQL test database through the HTTP API (Supertest), with no mocks. Run output at the end of this section. The "14 skipped" in that output are the other tests of the two files, filtered out by `-t`; in the full regression (D.1) nothing is skipped.

### Cross-feature rule — TEST-F11-04 (F-04 receipt + F-05 payment + F-11 edit; D-12 / BR-07)

Setup: alice receives ฿5,000.00 into Bank, then pays ฿4,000.00 from Bank (Bank ฿1,000.00). Editing the receipt down to ฿3,999.99 would leave Bank at −฿0.01, so it must be rejected with no change. ฿4,000.00 exactly is allowed (Bank = ฿0.00 boundary).

<!-- code: server/tests/f11-corrections.api.test.ts:148-181 -->

### Access restriction — TEST-F15-05 (F-15, NFR-01/NFR-02)

Setup (every test): alice has ฿1,200.00 of November spending; `report()` calls `GET /api/reports/categories` with alice's session cookie by default. The test adds ฿9,999.99 of spending for bob, then checks 401 without a session, 403 for the administrator, and that alice's report still totals only her own ฿1,200.00.

<!-- code: server/tests/f15-categories.api.test.ts:39-50 -->

<!-- code: server/tests/f15-categories.api.test.ts:108-113 -->

<!-- code: evidence/final/D2-excerpts-run.txt -->

TDD red/green evidence per feature is listed in the feature contracts (§9 of each, Appendices 4–19) and in Part B.2–B.3.

## D.3 Independent UAT and re-test

Tester: UAT Team TH-018_P9 (Lab 6: students P.D. and N.K., full names in the appendix of the submitted Lab 6 PDF; final round: วอดส์ of the same team).

| Round | Cases | Version | Result |
|---|---|---|---|
| Lab 6 (2026-11-29) | UAT-01–UAT-05 (Sprint 1 scope) | `v0.3.0-rc1` (`a56ebe5`, revision `s87ce2df5-00007-lk8`) | UAT-01–04 PASS; UAT-05 PASS for steps 1–4 and 7, step 6 not run; DEF-01 re-test PASS; ACCEPTED (pages from {{page:UAT1}}) |
| Lab 6 controlled exercise (2026-11-29) | Issue #92 → DEF-03 | `98efb05` → corrected `4769ba2` (no-traffic tag `uat2`) | re-test PASS at 20:20 |
| Final (2026-12-13, 13:30–14:12 Bangkok) | UAT-02–UAT-05 reused (incl. UAT-05 step 6), UAT-06–UAT-08 new for Sprint 2–3 | `v1.0.0` (`7358faa`, revision `s87ce2df5-00011-dph`; the tester read `7358faa…` at `/api/health` before starting) | 7/7 PASS, no defect; cases from page {{page:UATF}}, signed-off record as received from page {{page:UATR}} (`evidence/final/uat-final-record-TH018P9.pdf`) |

Deviations in the final round, recorded as the tester reported them: in UAT-07 the note and the search text were `Dining` instead of `UAT07 lunch` / `UAT07`; in UAT-08 the category was `Electricity` and the note `Groceries (Expense)` instead of `Groceries` / `UAT08 market`. The steps and expected balances were the same, so the checks still apply; the expected-value columns name the planned inputs. The screenshots named in the record stay with the UAT Team.

## D.4 Defects

| ID | Affected behaviour | Severity | Fix / re-test version | Status |
|---|---|---|---|---|
| DEF-01 | Receive money showed the old balance after Save | minor | fixed in `v0.3.0-rc1`; partner re-test PASS | CLOSED |
| DEF-02 | Seed reset user status on container restart | major | fixed in `v0.1.0-sprint1`; developer re-test PASS | CLOSED |
| DEF-03 | DEF-01 reintroduced on purpose (Lab 6 controlled exercise) | minor (reporter: Major) | corrected build `4769ba2`; partner re-test PASS | CLOSED |
| Final UAT findings | none (7/7 PASS, no `[UAT]` Issue) | — | — | — |

No open defect and no blocker at the time of writing. Full register with sources, reasons and evidence: page {{page:CHANGES}}.

## D.5 Known limitations and technical debt

<!-- include: docs/changes.md | ## Technical debt (TD) -->

## D.6 Deployment and post-deployment checks

| Step | Evidence | Result |
|---|---|---|
| Deploy through the pipeline | Deploy demo run 48870952727 on `7358faa`. Attempt 1 failed at the migration job because Cloud SQL `s87ce2df5-pg` refused connections (`409 invalidState`; the live `/api/ready` of the previous release also returned 503 then). The instance was `RUNNABLE` shortly after; attempt 2 (failed jobs re-run, no change) passed | migration `s87ce2df5-migrate-7xlc8` OK, revision `s87ce2df5-00010-5nc` 100% traffic, smoke 4/4 PASS |
| Version check | `GET /api/health` → `7358faa3e7b69e228e5b4454ad508f4b50ee3cf8`; `/api/ready` → `{"status":"ready","db":"connected"}` | PASS |
| Post-deploy checks (CHG-01 behaviour and Sprint 1 paths, incl. 401/403/404) | `deploy/post_deploy_checks.py`, Cloud Shell, 2026-12-11 22:00 UTC | **11/11 PASS** |
| NFR-08 | `deploy/nfr08_measure.py`, 5,001 transactions, 20 timed requests each | p95 **37 ms** / **37 ms** (≤ 500) PASS |
| NFR-07 redeploy + retrieve | snapshot → full re-run of the Deploy demo run (attempt 3: new migration execution, revision `s87ce2df5-00011-dph`, smoke 4/4) → snapshot | same fingerprint `2cbf9dc57859f68a`: PASS |
| NFR-11 fresh clone | clone of tag `v1.0.0`, `docker compose build --no-cache` + `up` | 4 migrations, seed, health `7358faa`, login 200: PASS |

<!-- code: evidence/final/post-deploy-v1.0.0.txt -->

<!-- code: evidence/final/nfr08-v1.0.0.txt -->

<!-- code: evidence/final/nfr07-v1.0.0.txt -->

<!-- code: evidence/final/nfr11-v1.0.0.txt -->

## D.7 Reproducible setup summary

Full instructions: README (page {{page:SETUP}}) and deployment procedure (page {{page:DEPLOY}}).

- **Dependencies:** Node.js 24 with npm, Docker Desktop (PostgreSQL 16 container). Stack: React 19 + Vite + TypeScript + Bootstrap; Express 5 + TypeScript + Prisma 7; PostgreSQL 16.
- **Environment variables** (names only; values are never committed; examples in `server/.env.example` and `.env.example`):
  - `server/.env`: `PORT`, `NODE_ENV`, `APP_VERSION`, `DATABASE_URL`, `TEST_DATABASE_URL`, `JWT_SECRET`, `SEED_USER_PASSWORD`, `SEED_ADMIN_PASSWORD`;
  - Docker compose (`.env`): `APP_VERSION`, `POSTGRES_PASSWORD`, `JWT_SECRET`, `COOKIE_SECURE`, `SEED_ON_START`, `SEED_USER_PASSWORD`, `SEED_ADMIN_PASSWORD`.
- **Run locally:** `docker compose up -d postgres` (port 5434); `cd server && npm install && npx prisma migrate deploy && npx prisma generate && npx prisma db seed && npm run dev` (API on :4000); `cd client && npm install && npm run dev` (UI on :5173).
- **Run with Docker:** `cp .env.example .env` (set the secrets), then `docker compose up -d --build`. One image (Express serves the React build) at http://localhost:8080. The entrypoint runs `prisma migrate deploy`, then the seed when `SEED_ON_START=true`; the seed only creates missing users (DEF-02).
- **Tests:** `cd server && npm test`; `cd client && npm test && npm run build`; `npx playwright test` at the repo root.
- **Seed data:** synthetic users alice and bob (USER) and admin (ADMIN) with default accounts; passwords come from the environment. Test accounts for graders are given through the private course handoff.
- **Deployment:** a release PR to `main` (one approval, required check `test-and-docker`) runs the "Deploy demo" workflow: CI, image build and push, migration job `s87ce2df5-migrate`, Cloud Run service `s87ce2df5` through Workload Identity Federation with secrets from Secret Manager, then the smoke test. `deploy/post_deploy_checks.py URL SHA` runs afterwards from Cloud Shell.

No real passwords or tokens appear in this document or the repository.

## D.8 Product Definition of Done review

Definition of Done: page {{page:DOD}}. The release checks R1–R8 ran on the deployed `v1.0.0`.

<!-- include: docs/final/dod-review.md -->
