"""NFR-08 responsiveness measurement (TEST-NFR08-01) on a deployed release.

    python deploy/nfr08_measure.py SERVICE_URL [TARGET_TRANSACTIONS=5000]

SRS NFR-08: with 5,000 transactions for one user, GET /api/overview and the first history page (50 rows)
respond in <= 500 ms at the 95th percentile, 20 requests each, on the deployed environment.
Uses bob (synthetic data). First tops bob up to TARGET transactions with small receipts (฿1.00, Bank <- Salary,
note "NFR-08 load"), so a re-run adds nothing. One warm-up request per endpoint is sent first and not counted
(Cloud Run cold start). Time = client-side round trip from Cloud Shell or the caller's machine.
Password from BOB_PASSWORD or the prompt, never printed. Standard library only; exit 1 if a target is missed.
"""
import getpass
import http.cookiejar
import json
import math
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

BASE = sys.argv[1].rstrip('/')
TARGET = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={'Content-Type': 'application/json'})
    try:
        with opener.open(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b'null')
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b'null')


def p95(samples):
    """Nearest-rank 95th percentile: for 20 samples, the 19th smallest."""
    s = sorted(samples)
    return s[math.ceil(0.95 * len(s)) - 1]


assert p95(list(range(1, 21))) == 19 and p95([5]) == 5

status, health = call('GET', '/api/health')
print(f'NFR-08 measurement {datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC against {BASE}, version {health.get("version")}')
password = os.environ.get('BOB_PASSWORD') or getpass.getpass('bob password: ')
if call('POST', '/api/auth/login', {'username': 'bob', 'password': password})[0] != 200:
    sys.exit('login failed for bob')

_, accts = call('GET', '/api/accounts')
ids = {a['name']: a['id'] for a in accts['items']}
_, page = call('GET', '/api/transactions?page=1&pageSize=1')
need = max(0, TARGET - page['total'])
print(f"bob has {page['total']} transactions; adding {need} to reach {TARGET}")
today = (datetime.now(timezone.utc) + timedelta(hours=7)).strftime('%Y-%m-%d')  # Asia/Bangkok
receipt = {'form': 'RECEIPT', 'primaryAccountId': ids['Bank'], 'date': today, 'total': 100,
           'lines': [{'accountId': ids['Salary'], 'amount': 100}], 'note': 'NFR-08 load'}
def post_receipt(_):
    # Cloud Shell DNS can fail for a moment under load (URLError); retry. A rare duplicate only adds one ฿1.00 receipt.
    for attempt in range(5):
        try:
            return call('POST', '/api/transactions', receipt)[0]
        except urllib.error.URLError:
            time.sleep(2 * (attempt + 1))
    return 'network error'


with ThreadPoolExecutor(4) as pool:
    codes = list(pool.map(post_receipt, range(need)))
if any(c != 201 for c in codes):
    sys.exit(f'seeding failed: {sum(c != 201 for c in codes)} of {need} requests did not return 201')
_, page = call('GET', '/api/transactions?page=1&pageSize=1')
print(f"bob now has {page['total']} transactions")

failures = 0
for name, path, rows in [('overview', '/api/overview', None), ('history page 1', '/api/transactions?page=1&pageSize=50', 50)]:
    call('GET', path)  # warm-up, not counted
    times = []
    for _ in range(20):
        t0 = time.perf_counter()
        status, body = call('GET', path)
        times.append((time.perf_counter() - t0) * 1000)
        if status != 200 or (rows and len(body['items']) != rows):
            sys.exit(f'{name}: unexpected response {status}')
    ok = p95(times) <= 500
    failures += 0 if ok else 1
    print(f"{'PASS' if ok else 'FAIL'} {name} | 20 requests | p95 {p95(times):.0f} ms (target <= 500) | "
          f"min {min(times):.0f}, median {sorted(times)[9]:.0f}, max {max(times):.0f} | all: {', '.join(f'{t:.0f}' for t in times)}")
print(f'{2 - failures}/2 passed')
sys.exit(1 if failures else 0)
