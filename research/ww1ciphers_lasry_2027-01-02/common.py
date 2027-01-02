"""Shared helpers for applying George Lasry's requests of 2 January 2027 (after those of 2026-12-31/common.py)."""
import json, re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; HERE = pathlib.Path(__file__).resolve().parent
OLD = HERE.parent / 'ww1ciphers_lasry_2026-12-31'
TODAY = '2027-01-02'; DAY = '2 January 2027'
LIST = f"George Lasry's requests of {DAY} (research/ww1ciphers_lasry_2027-01-02/requests.md)"
W = 'https://www.ww1ciphers.com/m/'
def rd(f): return (ROOT / f).read_bytes().decode('utf-8').replace('\r\n', '\n')
def wr(f, s): (ROOT / f).write_bytes(s.encode('utf-8'))
def req(): return json.loads((HERE / 'records.json').read_text(encoding='utf-8'))['requests']
def out(f, x): (HERE / f).write_bytes((json.dumps(x, ensure_ascii=False, indent=0) + '\n').encode('utf-8'))
def inp(f): return json.loads((HERE / f).read_text(encoding='utf-8'))
def cat(): d = json.loads(rd('catalogue.json')); return d, {e['id']: e for e in d['entries']}
def load(t): return json.loads(rd(f'targets/{t}/profile.json'))
def save(t, p):
    m = re.match(r'\{\n( *)', rd(f'targets/{t}/profile.json')); wr(f'targets/{t}/profile.json', json.dumps(p, ensure_ascii=False, indent=len(m[1]) if m else 1) + '\n')
def credit(p, c, before=None):
    """before: ids of later solvers; the new credit goes ahead of the first of them."""
    cr = p['outcome'].setdefault('credits', [])
    for x in cr:
        if (x['who'], x['role'], x.get('covers')) == (c['who'], c['role'], c.get('covers')): x.update(c); return
    cr.insert(next((i for i, x in enumerate(cr) if x['who'] in (before or ()) and x['role'] != 'pointer'), len(cr)), c)
def step(p, what, kind='literature search'):
    if not any(x.get('what') == what for x in p['solution']): p['solution'].append({'date': TODAY, 'kind': kind, 'what': what, 'result': 'worked'})
def notes(t, head, body):
    n = rd(f'targets/{t}/NOTES.md')
    if head not in n: wr(f'targets/{t}/NOTES.md', n.rstrip('\n') + f'\n\n{head}\n\n{body.strip()}\n')
