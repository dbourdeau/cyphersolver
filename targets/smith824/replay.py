"""Replay for docs/_replay.py: key.tsv on transcription.txt against the words between ** in reading.md."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
def rd(n): return open(os.path.join(H, n), encoding='utf-8').read()
def key(): return {l.split('\t')[0]: l.split('\t')[1] for l in rd('key.tsv').splitlines()[1:] if l.strip()}
def mechanical():
    k = key(); out = []
    for l in rd('transcription.txt').splitlines():
        if l.startswith('#') or not l.strip(): continue
        d, b = l.split(' ', 1)
        out.append((d, [[(u, 'j' if u == "J'" else k.get(u)) for u in w.split()] for w in b.split('  ') if w.strip() != '&']))
    return out
def reading():
    out, d = {}, None
    for l in rd('reading.md').splitlines():
        m = re.match(r'## (\w+)$', l)
        if m: d = m.group(1); out[d] = ''
        elif d: out[d] += ' '.join(re.findall(r'\*\*(.+?)\*\*', l)) + ' '
    return out
