"""The results ledger: ../results.json, one record per finished or attempted target, grouped by outcome method.

Edit results.json and regenerate RESULTS.md. Other tools read the ledger through rows().

  python docs/_results.py                 rewrite the RESULTS.md tables from results.json
  python docs/_results.py --check         exit 1 when the RESULTS.md tables differ from results.json, or a record is malformed
  python docs/_results.py --add <key> <record.json>
                                          put one record at the head of a section (key: ct extpt adjpt extkey known
                                          deciph notsolved na active); the file holds one JSON object with the
                                          section's fields ("-" reads it from stdin). Replaces the record that links
                                          the same write-up page or the same single folder, in whatever section it was.
  python docs/_results.py --from-readme   one-way import: rebuild results.json from legacy README tables (the migration of
                                          2 Dec 2026; also for a branch that still added its row to the README)

Shape of results.json:
  {"sections": [{"key": "ct", "heading": "Key recovered from ciphertext-only", "intro": "...", ("after": "...",)
                 "columns": ["Target", "Date", "Landed", "Extent", "Result", "Where"],
                 "rows": [{"target": "...", "date": "...", "landed": "...", "extent": "...", "result": "...",
                           "where": "[`targets/x/`](targets/x/) · [write-up](https://cyphersolver.com/x.html)"}]}]}
A record's fields are its section's columns in lower case, each a Markdown table cell (so no "|" and no line break).
The sections are the outcome methods of docs/_methods.py in their order, then "In progress" (key "active").
"""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
PATH = ROOT / 'results.json'
RESULTS = ROOT / 'RESULTS.md'
README = ROOT / 'README.md'
START, END = '<!-- results:start -->', '<!-- results:end -->'
BANNER = '<!-- These tables are generated from results.json by docs/_results.py. Edit results.json, not this file. -->'
SITE_RE = r'(?:cyphersolver\.com|dbourdeau\.github\.io/cyphersolver)/'   # the site's address, or the one before 3 Nov 2026

sys.path.insert(0, str(HERE))
import _methods as M

ACTIVE = 'active'
KEYS = [M.KEY[m] for m in M.METHODS] + [ACTIVE]                           # section keys, in display order
METHOD_OF = {M.KEY[m]: m for m in M.METHODS}                              # section key -> outcome method (none for 'active')
HEADING = {M.KEY[m]: M.SECTION[m][4:] for m in M.METHODS} | {ACTIVE: 'In progress'}


def fields(columns):
    return [c.lower() for c in columns]


def load(path=None):
    try: return json.loads((path or PATH).read_text(encoding='utf-8'))
    except FileNotFoundError: return {'sections': []}


def save(data, path=None):
    (path or PATH).write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')


def line_of(sec, row):
    return '| ' + ' | '.join(row.get(f, '') for f in fields(sec['columns'])) + ' |'


def rows(data=None):
    """Every record, in ledger order, with what its readers need:
    key (section key: ct ... na, active), method (outcome method or None), section (the heading), columns, cells (in
    column order), the record's own fields, line (its Markdown row), slugs (site pages its Where links), folders
    (targets/ folders its Where links) and dirs (any repository folder its Where links, without the targets/ prefix)."""
    out = []
    for sec in (data or load())['sections']:
        cols = sec['columns']
        for r in sec['rows']:
            where = r.get('where', '')
            out.append(dict(r, key=sec['key'], method=METHOD_OF.get(sec['key']), section=sec['heading'], columns=cols,
                            cells=[r.get(f, '') for f in fields(cols)], line=line_of(sec, r),
                            slugs=set(re.findall(SITE_RE + r'([a-z0-9_-]+)\.html', where)),
                            folders=re.findall(r'targets/([\w.-]+)/', where),
                            dirs=set(re.findall(r'\]\((?:targets/)?([A-Za-z0-9_/-]+?)/\)', where))))
    return out


def section(data, key):
    return next(s for s in data['sections'] if s['key'] == key)


def problems(data=None):
    """Malformed records: an unknown section, a missing or extra field, a cell that would break the table."""
    data, out = data or load(), []
    keys = [s.get('key') for s in data['sections']]
    if keys != [k for k in KEYS if k in keys] or set(keys) != set(KEYS):
        out.append(f'sections are {keys}, expected {KEYS}')
    for sec in data['sections']:
        want = fields(sec.get('columns') or [])
        if 'target' not in want or 'where' not in want: out.append(f'{sec.get("key")}: columns need Target and Where')
        for i, r in enumerate(sec.get('rows') or []):
            name = f'{sec.get("key")} row {i + 1} ({str(r.get("target", ""))[:50]})'
            if sorted(r) != sorted(want): out.append(f'{name}: fields {sorted(r)}, expected {sorted(want)}')
            for f, v in r.items():
                if not isinstance(v, str): out.append(f'{name}: {f} is not text')
                elif '|' in v or '\n' in v: out.append(f'{name}: {f} holds "|" or a line break')
                elif v != v.strip(): out.append(f'{name}: {f} has spaces at an end')
            if not str(r.get('target', '')).strip(): out.append(f'{name}: no target')
    return out


def render(data=None):
    """Generate the entire results document, including the navigation links."""
    data = data or load()
    out = ['# Results', '', BANNER, '',
           '[Project overview](README.md) · [Reading conventions](README.md#conventions) · [Source data](results.json)', '',
           'Each row covers a document or group of documents. **Date** refers to the document. '
           '**Landed** marks the first commit that recorded the finding in this repository.', '',
           START, '']
    for sec in data['sections']:
        out += ['## ' + sec['heading'], '']
        if sec.get('intro'): out += [sec['intro'], '']
        out += ['| ' + ' | '.join(sec['columns']) + ' |', '|' + '---|' * len(sec['columns'])]
        out += [line_of(sec, r) for r in sec['rows']]
        out.append('')
        if sec.get('after'): out += [sec['after'], '']
    out.extend([END, ''])
    return '\n'.join(out)


def sync_results(data=None, check=False):
    """Return whether RESULTS.md needs updating and write it unless checking."""
    new = render(data)
    if RESULTS.exists() and RESULTS.read_text(encoding='utf-8') == new:
        return False
    if not check:
        RESULTS.write_text(new, encoding='utf-8', newline='\n')
    return True


def add(data, key, record):
    """Put a record at the head of section key. A record already linking the same write-up page for the same folder, or
    the same single folder and no page, is replaced (and leaves its old section: a result that changes method moves). Returns the
    records removed."""
    sec = section(data, key)
    want = fields(sec['columns'])
    if sorted(record) != sorted(want): raise SystemExit(f'the record has fields {sorted(record)}; section {key} takes {want}')
    links = lambda r: (set(re.findall(SITE_RE + r'([a-z0-9_-]+)[.]html', r.get('where', ''))), re.findall(r'targets/([\w.-]+)/', r.get('where', '')))
    slugs, folders = links(record)
    def same(r):
        s, f = links(r)
        if slugs or s:   # one page can hold several folders, each with its own record: only the same folder replaces it
            return bool(slugs & s) and (not folders or not f or bool(set(folders) & set(f)))
        return len(folders) == 1 and f == folders
    gone = [r for s in data['sections'] for r in s['rows'] if same(r)]
    for s in data['sections']: s['rows'] = [r for r in s['rows'] if not same(r)]
    sec['rows'].insert(0, {f: record[f] for f in want})
    return gone


def parse_tables(text):
    """Parse RESULTS.md or a legacy README into the results.json shape. Rows that do not have their
    table's number of cells are reported and refused: fix them in the source first."""
    standalone = text.startswith('# Results\n')
    heading = '## ' if standalone else '### '
    by_heading = {h: k for k, h in HEADING.items()}
    secs, cur, bad, in_results = {}, None, [], standalone
    for line in text.splitlines():
        if not standalone and line.startswith('## '): in_results, cur = line.strip() == '## Results', None; continue
        if not in_results or line.strip() in (START, END, BANNER): continue
        if line.startswith(heading):
            key = by_heading.get(line.removeprefix(heading).strip())
            cur = secs.setdefault(key, dict(key=key, heading=line.removeprefix(heading).strip(), intro=[], columns=[], rows=[], after=[])) if key else None
            continue
        if cur is None or not line.strip(): continue
        if not line.startswith('|'):
            cur['after' if cur['rows'] else 'intro'].append(line.strip()); continue
        if line.startswith('|---'): continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0] == 'Target': cur['columns'] = cells; continue
        cur['rows'].append(cells)                      # a row may stand above its header (three did, 2 Dec 2026)
    for s in secs.values():
        fit = [c for c in s['rows'] if len(c) == len(s['columns'])]
        bad += [(s['heading'], len(c), ' | '.join(c)[:110]) for c in s['rows'] if len(c) != len(s['columns'])]
        s['rows'] = [dict(zip(fields(s['columns']), c)) for c in fit]
        s['after'] = '\n'.join(s['after'])
        if not s['after']: del s['after']
    for s in secs.values(): s['intro'] = ' '.join(s['intro'])
    return {'sections': [secs[k] for k in KEYS if k in secs]}, bad


if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    a = sys.argv[1:]
    if a[:1] == ['--from-readme']:
        data, bad = parse_tables(README.read_text(encoding='utf-8'))
        if not any(s['rows'] for s in data['sections']):
            raise SystemExit('No legacy results tables in README.md. Nothing written.')
        for head, n, line in bad: print(f'  {head}: a row of {n} cells does not fit its table: {line}')
        if bad: raise SystemExit(f'result: {len(bad)} row(s) refused; nothing written')
        save(data)
        print(f'results.json: {sum(len(s["rows"]) for s in data["sections"])} records in {len(data["sections"])} sections')
    elif a[:1] == ['--add']:
        if len(a) != 3 or a[1] not in KEYS: raise SystemExit(f'usage: python docs/_results.py --add <{"|".join(KEYS)}> <record.json or ->')
        record = json.loads(sys.stdin.read() if a[2] == '-' else pathlib.Path(a[2]).read_text(encoding='utf-8'))
        data = load()
        gone = add(data, a[1], record)
        bad = problems(data)
        for b in bad[:40]: print('  ' + b)
        if bad: raise SystemExit('result: invalid; nothing written')
        save(data)
        sync_results(data)
        for r in gone: print(f'  replaced: {r["target"][:90]}')
        print(f'results.json: record added to "{HEADING[a[1]]}"; RESULTS.md rewritten')
    else:
        data = load()
        bad = problems(data)
        for b in bad[:40]: print('  ' + b)
        stale = sync_results(data, check='--check' in a)
        n = sum(len(s['rows']) for s in data['sections'])
        if '--check' in a:
            if stale: print('  RESULTS.md differs from results.json: run python docs/_results.py')
            print(f'result: {"valid" if not bad and not stale else "invalid"} ({n} records)')
            sys.exit(1 if bad or stale else 0)
        if bad: raise SystemExit('result: invalid')
        print(f'RESULTS.md {"rewritten" if stale else "already in step"} ({n} records)')
