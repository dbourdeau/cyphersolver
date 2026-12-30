"""Shared helpers for applying George Lasry's 30 Dec 2026 credit requests."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).resolve().parent
TODAY = '2026-12-30'
EMAIL = "George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md)"


def records():
    return json.loads((HERE / 'records.json').read_text(encoding='utf8'))


def load(target):
    return json.loads((ROOT / 'targets' / target / 'profile.json').read_text(encoding='utf8'))


def save(target, p):
    f = ROOT / 'targets' / target / 'profile.json'
    old = f.read_text(encoding='utf8')
    second = old.split('\n', 2)[1]
    indent = len(second) - len(second.lstrip(' ')) or 1
    f.write_text(json.dumps(p, ensure_ascii=False, indent=indent) + '\n', encoding='utf8', newline='\n')


def add_credit(p, credit):
    """Append a credit unless the same who/role/covers is already there; return True if added."""
    cr = p['outcome'].setdefault('credits', [])
    for c in cr:
        if c['who'] == credit['who'] and c['role'] == credit['role'] and c.get('covers') == credit.get('covers'):
            c.update(credit)
            return False
    cr.append(credit)
    return True


def add_step(p, what, kind='literature search', result='worked', technique=None):
    s = {'date': TODAY, 'kind': kind, 'what': what, 'result': result}
    if technique:
        s['technique'] = technique
    if not any(x.get('what') == what for x in p['solution']):
        p['solution'].append(s)


def append_notes(target, heading, body):
    f = ROOT / 'targets' / target / 'NOTES.md'
    t = f.read_text(encoding='utf8')
    if heading in t:
        return
    f.write_text(t.rstrip('\n') + f'\n\n{heading}\n\n{body.strip()}\n', encoding='utf8', newline='\n')
