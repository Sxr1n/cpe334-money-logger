"""Build the Final Delivery PDF: cover + Parts A–E (submission/final/part-*.md) + appendices taken from docs/.

Usage (repo root):  D1_STUDENT_IDS="<id A>,<id B>" python submission/final/build_pdf.py [release-tag]
Same needs as submission/d1/build_pdf.py (Chrome, pypdf, internet for cdnjs); this script reuses its renderer.
In the part files, `{{page:KEY}}` becomes the first PDF page of appendix KEY (see APPENDICES), so evidence
can point at pages inside the same PDF. The cover reads the deployed version from /api/health at build time.
"""
import html
import importlib.util
import re
import shutil
import sys
from pathlib import Path

from pypdf import PdfWriter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from directives import expand  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


d1 = _load('d1', 'submission/d1/build_pdf.py')
d2 = _load('d2', 'submission/d2/build_pdf.py')  # deployed_version()
d1.OUT = OUT = ROOT / 'submission' / 'final' / 'build'  # d1's print_pdf writes into its module-level OUT

TAG = sys.argv[1] if len(sys.argv) > 1 else 'v1.0.0'
DEPLOY_URL = d2.DEPLOY_URL

PARTS = [
    ('A', 'Final working product', 35, 'F-01–F-16, completion table, demonstrations, access restrictions'),
    ('B', 'Engineering process and team evidence', 15, 'releases, Issue/PR chains (F-04, F-15), contributions, AI use'),
    ('C', 'Final requirements and verification traceability', 20, 'FR-01–FR-28, BR-01–BR-18, NFR-01–NFR-11, final matrix'),
    ('D', 'Final QA and Product Definition of Done', 20, 'regression, NFR checks, UAT re-test, DEF/TD register, deployment, DoD'),
    ('E', 'Demonstration video', 10, 'YouTube link, assessed release, timestamps'),
]
_contract = lambda p: (p.stem.split('-')[0], f'Contract {p.stem}', p.relative_to(ROOT).as_posix())
APPENDICES = [
    ('SRS', 'Software Requirements Specification', 'docs/srs.md'),
    ('FEATURES', 'Feature inventory', 'docs/features.md'),
    ('SDS', 'System-Level SDS', 'docs/system-sds.md'),
    *[_contract(p) for s in (1, 2, 3) for p in sorted((ROOT / f'docs/sprints/sprint-{s}').glob('F*.md'))],
    ('TRACE', 'Traceability (design-time links and coverage gaps)', 'docs/traceability.md'),
    ('CHANGES', 'Change, defect and technical-debt register', 'docs/changes.md'),
    ('DOD', 'Product Definition of Done', 'docs/dod.md'),
    ('UAT1', 'Lab 6 UAT cases and results (Sprint 1)', 'docs/uat/sprint-1-uat-cases.md'),
    ('UATF', 'Final UAT cases and re-test records', 'docs/uat/final-uat-cases.md'),
    ('UATR', 'Final UAT sign-off record from TH-018_P9 (as received)', 'evidence/final/uat-final-record-TH018P9.pdf'),
    ('SETUP', 'README (setup, tests, Docker)', 'README.md'),
    ('DEPLOY', 'Deployment procedure', 'docs/labs/lab05/deployment.md'),
]


def render(name, body):
    return d1.pages(d1.print_pdf(d1.PAGE.format(title=name, body=body), name))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    texts = {l: expand((ROOT / f'submission/final/part-{l.lower()}.md').read_text(encoding='utf-8')) for l, *_ in PARTS}

    def part_body(letter, title, starts):
        text = re.sub(r'\{\{page:(\w+)\}\}', lambda m: str(starts[m.group(1)]), texts[letter])
        text = text.replace('](img/', '](../img/').replace('</script', '<\\/script')
        return f'<h1 class="part">Part {letter} — {html.escape(title)}</h1>\n<script type="text/markdown">{text}</script>'

    def appendix(i, k, t, f):
        if f.endswith('.pdf'):  # a received document is appended unchanged
            shutil.copyfile(ROOT / f, OUT / f'app-{k}.pdf')
            return d1.pages(OUT / f'app-{k}.pdf')
        return render(f'app-{k}', d1.part_body(f'Appendix {i}', t, [f], expand).replace('Part Appendix', 'Appendix', 1))

    app_counts = [appendix(i, *a) for i, a in enumerate(APPENDICES, 1)]

    def layout(first, part_counts):
        page, spans = first, []
        for n in [*part_counts, *app_counts]:
            spans.append((page, page + n - 1))
            page += n
        return spans, {k: spans[len(PARTS) + i][0] for i, (k, *_) in enumerate(APPENDICES)}

    tag_commit = d1.git('rev-list', '-n', '1', TAG)
    release = f'{TAG} — commit {tag_commit[:7]}' if tag_commit else f'{TAG} — tag not created yet'
    version = d2.deployed_version()
    match = '' if tag_commit and tag_commit.startswith(version) else ' (does not match the submitted tag)'
    team = ''.join(f'<tr><td>{html.escape(n)}</td><td>{sid}</td><td><code>{gh}</code></td></tr>' for n, sid, gh in d1.TEAM)

    def cover(spans):
        rows = [f'<tr><td>Part {l}</td><td>{html.escape(t)}</td><td>{pts}</td><td>{a}–{b}</td><td>{html.escape(ids)}</td></tr>'
                for (l, t, pts, ids), (a, b) in zip(PARTS, spans)]
        rows += [f'<tr><td>Appendix {i}</td><td>{html.escape(t)}</td><td></td><td>{a}–{b}</td><td><code>{html.escape(f)}</code></td></tr>'
                 for i, ((_, t, f), (a, b)) in enumerate(zip(APPENDICES, spans[len(PARTS):]), 1)]
        return f"""<h1>CPE334 Final Project Delivery — complete, integrated and verified product release</h1>
<p><b>Theme 7:</b> Personal Money and Expense Logging System · <b>Semester</b> 1/2026</p>
<table><tr><th>Student</th><th>ID</th><th>GitHub</th></tr>{team}</table>
<p><b>Repository:</b> https://github.com/Sxr1n/cpe334-money-logger<br>
<b>Submitted release:</b> {html.escape(release)}<br>
<b>Deployed application:</b> {DEPLOY_URL} — version {html.escape(version + match)}</p>
<h2>Contents and navigation</h2>
<table><tr><th>Part</th><th>Title</th><th>Points</th><th>Pages</th><th>Relevant IDs / source</th></tr>{''.join(rows)}</table>"""

    # Page numbers inside the parts depend on the part lengths: render once with guesses, then again.
    counts = [render(f'part-{l}', part_body(l, t, {k: 999 for k, *_ in APPENDICES})) for l, t, *_ in PARTS]
    cover_pages = render('cover', cover([(1, 1)] * (len(PARTS) + len(APPENDICES))))
    for _ in range(3):
        spans, starts = layout(1 + cover_pages, counts)
        new = [render(f'part-{l}', part_body(l, t, starts)) for l, t, *_ in PARTS]
        if new == counts:
            break
        counts = new
    else:
        raise SystemExit('page numbers did not settle')

    cover_pdf_pages = render('cover', cover(spans))
    if cover_pdf_pages != cover_pages:
        raise SystemExit(f'cover has {cover_pdf_pages} pages; set cover_pages = {cover_pdf_pages}')

    writer = PdfWriter()
    for name in ['cover', *[f'part-{l}' for l, *_ in PARTS], *[f'app-{k}' for k, *_ in APPENDICES]]:
        writer.append(str(OUT / f'{name}.pdf'))
    target = ROOT / 'submission' / 'final' / f'Final-{TAG}.pdf'
    with open(target, 'wb') as fh:
        writer.write(fh)
    print(f'{target} ({d1.pages(target)} pages = cover {cover_pages} + parts {counts} + appendices {app_counts})')


if __name__ == '__main__':
    main()
