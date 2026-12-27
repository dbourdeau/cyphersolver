"""Replay for docs/_replay.py: key.tsv (digits 1-9 and 0 for ten letters, found from the coded words) on
transcription.txt against reading.md. & and &c are written as in plain (and, etc), and an apostrophe stands for itself. The code keeps word division. Letters that are not in the key are written as
themselves, so a plain letter of the transcription is its own value. A number the keeper wrote as a number in a
coded run (a date, a count, '2 years') is written with a leading = and is one plain unit: its value is its letters."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
CAPITAL_ROW = set()
PLAIN = {'&': 'and', '&c': 'etc', "'": ''}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key(name='key.tsv'):
    return {l.split('\t')[0]: l.split('\t')[1] for l in rd(name).splitlines()[1:] if l.strip()}
def units(word, doc):
    if word.startswith('=') or word in ('&', '&c'):
        return [word]
    out, i = [], 0
    while i < len(word):
        if doc in CAPITAL_ROW and word[i:i + 2] == '10':
            out.append('10'); i += 2
        else:
            out.append(word[i]); i += 1
    return out
def docs():
    out = {}
    for l in rd('transcription.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        lab, body = l.split(' ', 1)
        out.setdefault(lab, []).extend(units(w, lab) for w in body.split())
    return out
def value(u, k):
    if u.startswith('='): return ''.join(c for c in u if c.isalpha()).lower()
    if u in k: return k[u]
    if u in PLAIN: return PLAIN[u]
    return u.lower() if u.isalpha() else None
def mechanical():
    k = key()
    return [(d, [[(u, value(u, k)) for u in w] for w in ws]) for d, ws in docs().items()]
def reading():
    out, d = {}, None
    for l in rd('reading.md').splitlines():
        m = re.match(r'## (\w+)$', l)
        if m: d = m.group(1); out[d] = ''
        elif d: out[d] += l.replace('**', '') + ' '
    return out
if __name__ == '__main__':
    k = key()
    for d, ws in docs().items():
        print('##', d); print(' '.join(''.join(value(u, k) or '?' for u in w) for w in ws))
