"""Replay adapter for docs/_replay.py (addition of 24 December 2026).

Applies key.tsv (letters) and addition_2026-12-24/key_codes.tsv (code words) to transcription.txt and to Meerman's passage, and
compares the output with the five readings, section by section. doubtful_figures.tsv says which doubtful figures are left undecoded.
In a reading {braces} hold clear text of the page (left out), a ring marks a code word, [x] a letter or word the key does not give."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
ADD = HERE / 'addition_2026-12-24'
DIVIDED = False          # the cipher has no word division; words are counted over the reading
POLYPHONY = {}
DOCS = ['0603', '0610', '0614', '0614b', '0405']
SOURCES = {'key': ['key.tsv', 'addition_2026-12-24/key_codes.tsv'],
           'transcription': ['transcription.txt', 'addition_2026-12-24/transcription_meerman.txt', 'addition_2026-12-24/doubtful_figures.tsv'],
           'reading': [f'addition_2026-12-24/reading_{d}.md' for d in DOCS]}
# where each letter and section begins: (view and page, line) of transcription.txt or transcription_meerman.txt
STARTS = {('0154L', 'L26'): '0603 S1', ('0154R', 'L03'): '0603 S2', ('0154R', 'L25'): '0603 S3', ('0154R', 'L33'): '0603 S4',
          ('0155L', 'L12'): '0603 S5', ('0155R', 'L23'): '0603 S6', ('0156L', 'L22'): '0603 S7', ('0156R', 'L18'): '0603 S8',
          ('0158L', 'L35'): '0610 S1', ('0160L', 'L18'): '0610 S2',
          ('0161R', 'L05'): '0614 S1', ('0162L', 'L12'): '0614 S2', ('0162R', 'L09'): '0614 S3', ('0162R', 'L33'): '0614 S4',
          ('0163L', 'L02'): '0614 S5', ('0163L', 'L30'): '0614b S1', ('0005R', 'L01'): '0405 S1'}


def rows(path):
    return [r.split('\t') for r in path.read_text(encoding='utf-8').splitlines() if r and r[0] != '#'][1:]


def key():
    k = {r[0]: r[1] for r in rows(HERE / 'key.tsv') if r[0].isdigit()}
    k.update({r[0]: r[1] for r in rows(ADD / 'key_codes.tsv')})
    return k


def numbers(path):
    """-> [(page, line, n, number as transcribed)], with number '{' for a clear stretch."""
    out, page = [], None
    for l in path.read_text(encoding='utf-8').splitlines():
        m = re.match(r'# view (\d+) page (\w)', l)
        if m: page = m[1] + m[2]
        m = re.match(r'(L\d+): (.*)', l)
        if not m: continue
        n = 0
        for t in re.findall(r'\{[^}]*\}|\S+', m[2]):
            if t[0] == '{': out.append((page, m[1], n, '{'))
            else: n += 1; out.append((page, m[1], n, t))
    return out


def sections():
    """-> {'0603 S1': [number, ...]}; '?' = a figure left undecoded, '{' = a clear stretch."""
    fig = {(r[0], r[1], int(r[2])): r for r in rows(ADD / 'doubtful_figures.tsv')}
    out, cur, seen = {}, None, set()
    for page, line, n, t in numbers(HERE / 'transcription.txt') + numbers(ADD / 'transcription_meerman.txt'):
        s = STARTS.get((page, line))
        if s and s not in out: cur = out[s] = []
        f = fig.get((page, line, n)) if t != '{' else None
        if f:
            assert f[3] == t, f'{page} {line} {n}: {t} in the transcription, {f[3]} in doubtful_figures.tsv'
            seen.add((page, line, n)); t = '?' if f[4] == 'open' else f[4]
        assert t in '{?' or t.isdigit(), f'{page} {line} {n}: {t} is doubtful and not in doubtful_figures.tsv'
        cur.append(t)
    assert seen == set(fig), 'doubtful_figures.tsv names a place that does not exist'
    return out


def mechanical():
    k = key()
    return [(s, [[(t, k.get(t)) for t in ts if t != '{']]) for s, ts in sections().items()]


def reading():
    out = {}
    for d in DOCS:
        for r in (ADD / f'reading_{d}.md').read_text(encoding='utf-8').splitlines():
            m = re.match(r'^(S\d+): (.*)$', r)
            if m: out[f'{d} {m[1]}'] = re.sub(r'\{[^}]*\}', '', re.sub(r'(?<=\w)\{[^}]*\}(?=\w)', '', m[2]))
    return out


def decryption(d):
    k = key()
    L = ['# The key applied to the transcription, nothing corrected (count.py). | = clear text of the page; <word> = code word; <n> = code number without a value; ? = figure left open.']
    for s, ts in sections().items():
        if s.split()[0] != d: continue
        o = ''.join(' | ' if t == '{' else '?' if t == '?' else f' <{k.get(t, t)}> ' if len(t) == 3 else k[t] for t in ts)
        L.append(f'{s.split()[1]}: ' + re.sub(r'\s+', ' ', o).strip())
    return '\n'.join(L) + '\n'
