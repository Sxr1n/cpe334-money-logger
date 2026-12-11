"""NFR-07 durability check (TEST-NFR07-01): read bob's stored data before and after a redeployment.

    python deploy/nfr07_snapshot.py SERVICE_URL                # before: prints the snapshot and its fingerprint
    python deploy/nfr07_snapshot.py SERVICE_URL FINGERPRINT    # after: PASS if the data is unchanged

Read-only. The snapshot is bob's account balances, the overview, the transaction count and the newest
transaction (id, date, total, note). Password from BOB_PASSWORD or the prompt, never printed.
Standard library only; exit 1 on a mismatch.
"""
import getpass
import hashlib
import http.cookiejar
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

BASE = sys.argv[1].rstrip('/')
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def get(path, body=None):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body else None,
                                 method='POST' if body else 'GET', headers={'Content-Type': 'application/json'})
    with opener.open(req, timeout=60) as r:
        return json.loads(r.read())


version = get('/api/health').get('version')
print(f'NFR-07 snapshot {datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S} UTC, {BASE}, version {version}')
get('/api/auth/login', {'username': 'bob', 'password': os.environ.get('BOB_PASSWORD') or getpass.getpass('bob password: ')})
accounts = sorted((a['id'], a['name'], a['balance']) for a in get('/api/accounts')['items'])
page = get('/api/transactions?page=1&pageSize=1')
newest = page['items'][0] if page['items'] else {}
snapshot = {
    'accounts': accounts,
    'overview': get('/api/overview'),
    'transactions': page['total'],
    'newest': {k: newest.get(k) for k in ('id', 'date', 'total', 'note', 'status')},
}
for a in accounts:
    print(f'  account {a[0]} {a[1]}: {a[2]} satang')
print(f"  transactions: {snapshot['transactions']}; newest: {snapshot['newest']}")
fingerprint = hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()[:16]
print(f'fingerprint: {fingerprint}')
if len(sys.argv) > 2:
    ok = fingerprint == sys.argv[2]
    print(f"{'PASS' if ok else 'FAIL'} TEST-NFR07-01: data after the redeploy {'equals' if ok else 'differs from'} the snapshot {sys.argv[2]}")
    sys.exit(0 if ok else 1)
