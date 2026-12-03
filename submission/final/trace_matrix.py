"""Final requirement-to-verification matrix, generated from real test output.

Usage (repo root):
  python submission/final/trace_matrix.py <run-dir> <commit> [out.md]
<run-dir> holds the JSON reports of one run on <commit>:
  server.json, client.json  (vitest --reporter=json --outputFile=...)
  e2e.json                  (PLAYWRIGHT_JSON_OUTPUT_NAME=... npx playwright test --reporter=json)
  manual-checks.json        (optional) {"TEST-NFR07-01": {"result": "PASS", "evidence": "..."}, ...}
REQ → AC → TEST links come from docs/traceability.md; NFR targets from docs/srs.md §7.
A TEST ID is PASS only if every test whose title starts with that ID passed; no report entry → NOT RUN.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ID = re.compile(r'TEST-[A-Z0-9]+-\d+')
AC = re.compile(r'AC-F\d+-\d+')


def rows(text, first_cell):
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if line.startswith('|') and re.fullmatch(first_cell, cells[0]):
            yield cells


def section(text, start, end):
    return text[text.index(start):text.index(end)]


def results_from_reports(run):
    """TEST ID -> list of statuses ('passed' / 'failed' / 'skipped')."""
    out = {}

    def add(title, status):
        m = ID.match(title.strip())
        if m:
            out.setdefault(m.group(), []).append(status)

    for name in ('server.json', 'client.json'):
        p = run / name
        if p.exists():
            for f in json.loads(p.read_text(encoding='utf-8'))['testResults']:
                for a in f['assertionResults']:
                    add(a['title'], {'pending': 'skipped', 'todo': 'skipped'}.get(a['status'], a['status']))
    p = run / 'e2e.json'
    if p.exists():
        def walk(suite):
            for spec in suite.get('specs', []):
                for t in spec['tests']:
                    st = t['results'][-1]['status'] if t['results'] else 'skipped'
                    add(spec['title'], 'passed' if st == 'passed' else 'skipped' if st == 'skipped' else 'failed')
            for s in suite.get('suites', []):
                walk(s)
        for s in json.loads(p.read_text(encoding='utf-8'))['suites']:
            walk(s)
    return out


def verdict(statuses):
    if not statuses:
        return 'NOT RUN'
    if 'failed' in statuses:
        return 'FAIL'
    return 'SKIPPED' if 'skipped' in statuses else 'PASS'


def main():
    run, commit = Path(sys.argv[1]), sys.argv[2]
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    trace = (ROOT / 'docs/traceability.md').read_text(encoding='utf-8')
    srs = (ROOT / 'docs/srs.md').read_text(encoding='utf-8')
    found = results_from_reports(run)
    manual = json.loads((run / 'manual-checks.json').read_text(encoding='utf-8')) if (run / 'manual-checks.json').exists() else {}

    # AC -> (TEST IDs, file, last recorded result, commit) from the per-sprint AC tables
    ac_info = {}
    for c in rows(trace[trace.index('## 2. Sprint 1'):trace.index('## 3. Coverage gaps')], r'AC-F\d+-\d+'):
        ac_info[c[0]] = (ID.findall(c[2]), c[5], c[6], c[7])
    nfr_target = {c[0]: re.sub(r'\*\*', '', c[1]) for c in rows(section(srs, '## 7.', '## 8.'), r'NFR-\d+')}

    lines, totals = [], {}
    for title, start, end, pattern in [('Functional requirements', '### 1.1', '### 1.2', r'FR-\d+'),
                                       ('Business rules', '### 1.2', '### 1.3', r'BR-\d+'),
                                       ('Non-functional requirements', '### 1.3', '## 2. Sprint 1', r'NFR-\d+')]:
        lines += [f'### {title}', '| REQ | Feature / responsibility | Sprint | AC or target | Tests (file) | Last recorded result | Final result |', '|---|---|---|---|---|---|---|']
        for c in rows(section(trace, start, end), pattern):
            req, feat, sprint = c[0], c[1], c[2]
            acs = AC.findall(c[3])
            tests = ID.findall(c[4]) or [t for a in acs for t in ac_info.get(a, ([],))[0]]
            tests = list(dict.fromkeys(tests))
            linked = [a for a, info in ac_info.items() if a in acs or set(info[0]) & set(tests)]
            files = sorted({re.sub(r'::.*', '', f).strip('` ') for a in linked for f in ac_info[a][1].split(',') if f.strip()})
            last = sorted({f'{ac_info[a][2]} `{ac_info[a][3]}`' for a in acs if a in ac_info})
            per = {t: (manual[t]['result'] if t in manual else verdict(found.get(t, []))) for t in tests}
            final = 'NOT RUN' if not per else next((v for v in ('FAIL', 'NOT RUN', 'SKIPPED', 'INCOMPLETE') if v in per.values()), 'PASS')
            if not tests:
                final = 'INCOMPLETE (no test linked)'
            totals[final] = totals.get(final, 0) + 1
            detail = ', '.join(f'{t} {v}' for t, v in per.items() if v != 'PASS')
            target = nfr_target.get(req, ', '.join(acs) or c[3])
            ev = '; '.join(manual[t]['evidence'] for t in tests if t in manual)
            lines.append(f'| {req} | {feat} | {sprint} | {target} | {", ".join(tests)}{" (" + ", ".join(f"`{f}`" for f in files) + ")" if files else ""}{" — " + ev if ev else ""} | {"; ".join(last) or "—"} | **{final}**{" (" + detail + ")" if detail else ""} on `{commit}` |')
        lines.append('')
    counts = {v: sum(1 for s in found.values() if verdict(s) == v) for v in ('PASS', 'FAIL', 'SKIPPED')}
    head = [f'Generated by `submission/final/trace_matrix.py` from the test reports of commit `{commit}` ({run.name}).',
            f'Requirements: ' + ', '.join(f'{k} {v}' for k, v in sorted(totals.items())) + '.',
            f'TEST IDs in the reports: PASS {counts["PASS"]}, FAIL {counts["FAIL"]}, SKIPPED {counts["SKIPPED"]}; manual checks: {len(manual)}.', '']
    text = '\n'.join(head + lines)
    (out.write_text(text, encoding='utf-8') if out else print(text))
    print(head[1], head[2], file=sys.stderr)


if __name__ == '__main__':
    main()
