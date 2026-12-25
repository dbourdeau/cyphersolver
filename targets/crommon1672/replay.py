"""Replay adapter for docs/_replay.py: key.tsv applied to transcription_maastricht.txt, compared with reading_maastricht.md.
A passage is a run of cipher between clear stretches of the register copy; the clear word "lick" inside passage P2 is kept as an anchor.
python3 replay.py prints the mechanical decryption per passage (decryption_maastricht.txt)."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False          # the groups run on without word division; words are counted over the reading
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription_maastricht.txt'], 'reading': ['reading_maastricht.md']}


def key(codes=True):
    k = {}
    for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        s, n, v = r.split('\t')[:3]
        if s == 'code':
            if codes: k['code', n] = v
        else: k[s, n] = v
    return k


def passages():
    """-> list of passages; a passage is a list of tokens: ('cap', X), ('num', n) or ('clear', text)."""
    text = ' '.join(l.split(' ', 2)[2] for l in (HERE / 'transcription_maastricht.txt').read_text(encoding='utf-8').splitlines() if l and not l.startswith('#'))
    out, cur = [], []
    for t in re.findall(r'\[[^\]]*\]|\{.\}|\d+', text):
        if t[0] == '[':
            if len(t[1:-1].split()) == 1 and cur: cur.append(('clear', t[1:-1]))
            elif cur:
                while cur and cur[-1][0] == 'clear': cur.pop()
                out.append(cur); cur = []
        elif t[0] == '{': cur.append(('cap', t[1]))
        else: cur.append(('num', t))
    if cur: out.append(cur)
    out = [q[:-1] if q[-1][0] == 'clear' else q for q in out]   # a one-word clear stretch that ends a passage is not inside it
    return out


def mechanical(codes=True):
    k = key(codes); res = []
    for i, p in enumerate(passages(), 1):
        units, cap = [], None
        for kind, t in p:
            if kind == 'cap': cap = t; units.append((t, t.lower()))
            elif kind == 'clear': units.append((None, t))
            else: units.append((t, k.get(('code', t)) if int(t) > 96 else k[cap, t]))
        res.append((f'P{i}', [units]))
    return res


def reading():
    out = {}
    for r in (HERE / 'reading_maastricht.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'^(P\d+):\s*(.*)$', r)
        if m: out[m.group(1)] = m.group(2)
    return out


if __name__ == '__main__':
    for lab, ws in mechanical():
        print(lab + ': ' + ''.join(('<' + v + '>' if u is None else (v if v is not None else '?')) for w in ws for u, v in w))
