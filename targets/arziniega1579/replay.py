"""Replay for docs/_replay.py: key.tsv (1-5 for the five vowels) on the coded words of transcription.txt against the
words between ** in reading.md (the rest of reading.md is what he wrote in plain). Word division is kept. Consonants and
other letters are written as themselves. A number written as a number has a leading = and is one plain unit."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key(name='key.tsv'):
    return {l.split('\t')[0]: l.split('\t')[1] for l in rd(name).splitlines()[1:] if l.strip()}
def units(word, doc):
    return [word] if word.startswith('=') else list(word)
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
    return u.lower() if u.isalpha() else None
def mechanical():
    k = key()
    return [(d, [[(u, value(u, k)) for u in w] for w in ws]) for d, ws in docs().items()]
def reading():
    out, d = {}, None
    for l in rd('reading.md').splitlines():
        m = re.match(r'## (\w+)$', l)
        if m: d = m.group(1); out[d] = ''
        elif d: out[d] += ' '.join(re.findall(r'\*\*(.+?)\*\*', l)) + ' '
    return out
if __name__ == '__main__':
    k = key()
    for d, ws in docs().items():
        print('##', d); print(' '.join(''.join(value(u, k) or '?' for u in w) for w in ws))
