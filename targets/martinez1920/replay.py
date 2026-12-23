"""Replay for docs/_replay.py: key.tsv on transcription.txt against reading.md. Two figures = one letter."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {"15": ["n"], "25": ["m"], "35": ["q"]}  # the Mastache copy swaps m and n throughout; 35 stands for q in "que" in both telegrams
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key(name='key.tsv'): return {l.split('\t')[0]: l.split('\t')[1] for l in rd(name).splitlines()[1:]}
def docs():
    out = {}
    for l in rd('transcription.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        lab, body = l.split(' ', 1)
        toks = []
        for t in re.findall(r'\{[^}]*\}|[^\s{}]+', body):
            toks += [(None, t[1:-1])] if t[0] == '{' else [(x, None) for x in t.split('.') if x]
        out.setdefault(lab.split('.')[0], []).extend(toks)
    return out
def mechanical():
    k = key()
    return [(d, [[(None, v)] if u is None else [(u, k.get(u))] for u, v in t]) for d, t in docs().items()]
def reading():
    out, d = {}, None
    for l in rd('reading.md').splitlines():
        m = re.match(r'## (\w+)', l)
        if m: d = m.group(1); out[d] = ''
        elif d: out[d] += l.replace('**', '') + ' '
    return out
if __name__ == '__main__':
    k = key()
    for d, t in docs().items():
        print('##', d); print(''.join(k.get(u, '?') if u else ' {%s} ' % v for u, v in t))
