## D.1 Final build and regression

**TO FILL** with the CI run on the `v1.0.0` merge commit (Deploy demo workflow: CI 6/6, deploy, smoke). The local release run below was made on staging `dc3874a` before the release PR. `git diff dc3874a <v1.0.0> -- server client e2e Dockerfile package.json playwright.config.ts deploy .github` is expected to be empty (**TO FILL**: verified result).

| Item | Value |
|---|---|
| Commit | `dc3874a` (staging, merged into `main` by release PR #98) |
| Commands | `cd server && npx tsc --noEmit && npx vitest run` · `cd client && npm test && npm run build` · `npx playwright test` · `docker build .` |
| Server | tsc OK; 34 files, **140 passed**, 0 failed, 0 skipped |
| Client | **1 passed**; build OK |
| E2E | **20 passed**, 0 failed, 0 skipped |
| Docker | image build OK |

<!-- code: evidence/final/release-v1.0.0.txt -->

## D.2 Test excerpts

**TO FILL**: two short excerpts with their run output on the final commit:
1. a cross-feature domain rule — TEST-NFR05-01 (1,000 operations, stored balances = SQL recomputation) or TEST-F11-04 (D-12: an edit that would leave Bank negative is rejected, the exact boundary is accepted);
2. an access restriction — TEST-F15-05 (401 without a session, 403 for the administrator on `/api/reports/categories`).

TDD red/green evidence per feature is listed in the feature contracts (§9 of each, Appendices 4–19) and in Part B.2–B.3.

## D.3 Independent UAT and re-test

Tester: UAT Team TH-018_P9 (students P.D. and N.K.; full names in the appendix of the submitted Lab 6 PDF).

| Round | Cases | Version | Result |
|---|---|---|---|
| Lab 6 (2026-11-29) | UAT-01–UAT-05 (Sprint 1 scope) | `v0.3.0-rc1` (`a56ebe5`, revision `s87ce2df5-00007-lk8`) | UAT-01–04 PASS; UAT-05 PASS for steps 1–4 and 7, step 6 not run; DEF-01 re-test PASS; ACCEPTED (pages from {{page:UAT1}}) |
| Lab 6 controlled exercise (2026-11-29) | Issue #92 → DEF-03 | `98efb05` → corrected `4769ba2` (no-traffic tag `uat2`) | re-test PASS at 20:20 |
| Final (**TO FILL** date) | UAT-02–UAT-05 reused (incl. UAT-05 step 6), UAT-06–UAT-08 new for Sprint 2–3 | `v1.0.0` (**TO FILL** commit, revision) | **TO FILL** (pages from {{page:UATF}}) |

## D.4 Defects

| ID | Affected behaviour | Severity | Fix / re-test version | Status |
|---|---|---|---|---|
| DEF-01 | Receive money showed the old balance after Save | minor | fixed in `v0.3.0-rc1`; partner re-test PASS | CLOSED |
| DEF-02 | Seed reset user status on container restart | major | fixed in `v0.1.0-sprint1`; developer re-test PASS | CLOSED |
| DEF-03 | DEF-01 reintroduced on purpose (Lab 6 controlled exercise) | minor (reporter: Major) | corrected build `4769ba2`; partner re-test PASS | CLOSED |
| Final UAT findings | **TO FILL** | | | |

No open defect and no blocker at the time of writing. Full register with sources, reasons and evidence: page {{page:CHANGES}}.

## D.5 Known limitations and technical debt

<!-- include: docs/changes.md | ## Technical debt (TD) -->

## D.6 Deployment and post-deployment checks

**TO FILL** after the deploy:
- Deploy demo run ID, revision, `/api/health` version = the `v1.0.0` commit;
- `deploy/post_deploy_checks.py` result on `v1.0.0`;
- NFR-07: data written before a redeploy is retrieved after it (same record IDs and balances);
- NFR-11: fresh clone from GitHub reaches a running app with the README commands.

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

Definition of Done: page {{page:DOD}}. **TO FILL**: the release rows below are completed after the deploy and the final UAT.

<!-- include: docs/final/dod-review.md -->
