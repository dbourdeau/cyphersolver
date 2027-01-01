"""Shared helpers for applying George Lasry's requests of 31 Dec 2026."""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]; HERE = pathlib.Path(__file__).resolve().parent
TODAY = '2026-12-31'
LIST = "George Lasry's requests of 31 December 2026 (research/ww1ciphers_lasry_2026-12-31/requests.md)"
W = 'https://www.ww1ciphers.com/m/'
def rd(f): return (ROOT / f).read_text(encoding='utf-8')
def wr(f, s): (ROOT / f).write_text(s, encoding='utf-8', newline='\n')
def load(t): return json.loads(rd(f'targets/{t}/profile.json'))
def save(t, p):
    m = re.match(r'\{\n( *)', rd(f'targets/{t}/profile.json')); wr(f'targets/{t}/profile.json', json.dumps(p, ensure_ascii=False, indent=len(m[1]) if m else 1) + '\n')
def credit(p, c, before=None):
    """Add credit c, ahead of the first credit of `before` (who) when given; the same who/role/covers is updated."""
    cr = p['outcome'].get('credits') or []; p['outcome']['credits'] = cr
    for x in cr:
        if (x['who'], x['role'], x.get('covers')) == (c['who'], c['role'], c.get('covers')): x.update(c); return
    i = next((i for i, x in enumerate(cr) if x['who'] == before and x['role'] == 'solution'), len(cr)) if before else len(cr)
    cr.insert(i, c)
def step(p, what, kind='literature search'):
    if not any(x.get('what') == what for x in p['solution']): p['solution'].append({'date': TODAY, 'kind': kind, 'what': what, 'result': 'worked'})
def notes(t, head, body):
    n = rd(f'targets/{t}/NOTES.md')
    if head not in n: wr(f'targets/{t}/NOTES.md', n.rstrip('\n') + f'\n\n{head}\n\n{body.strip()}\n')
def sub(f, *pairs):
    s = rd(f)
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:90]); s = s.replace(a, b)
    wr(f, s)
