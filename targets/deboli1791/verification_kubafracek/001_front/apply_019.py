"""Despatch 019 with the values of key_additions_001.tsv. Run from targets/deboli1791: python verification_kubafracek/001_front/apply_019.py [--write]
Builds texts/019_pl.txt from 019_pl_before.txt and reading_changes_019_v2.tsv, checks every changed sure word against the decode, counts the words."""
import difflib, re, sys
sys.path.insert(0, 'scripts')
from decode_019 import corrected, key_a, key_k4, key_new, value
D = 'verification_kubafracek/001_front/'
rows = [l.rstrip('\n').split('\t') for l in open(D + 'key_additions_001.tsv', encoding='utf8') if l[0] != '#' and not l.startswith('group\t')]
X = {r[0]: r[1] for r in rows}
keys = (X, key_new(), key_a(), key_k4()); old = keys[1:]
P2 = {g: X[g] for g in ('483', '1490')}
plain = lambda s: re.sub('[^a-z0-9]', '', s.lower().translate(str.maketrans('ąćęłńóśźż', 'acelnoszz')))
G = corrected()
def words(t):
    w = [w for l in t.split('\n') if l[:1] != '#' for w in l.split()]
    return [x for x in w if re.search(r'\w|\[', x)]
kind = lambda w: 'unread' if '[' in w else 'probable' if '?' in w else 'sure'
def count(name, t):
    w = words(t); c = {k: sum(kind(x) == k for x in w) for k in ('sure', 'probable', 'unread')}
    print(f'{name}: {len(w)} words {c}; sure {c["sure"] / len(w):.1%}'); return w
def support(name, w, ks):
    dec = plain(''.join(value(g, ks) or '' for _, gs in G for g in gs)); text = ''; own = []
    for i, x in enumerate(w):
        s = plain(re.sub(r'\[.*?\]', '', x)); text += s; own += [i] * len(s)
    hit = [0] * len(w)
    for m in difflib.SequenceMatcher(None, text, dec, autojunk=False).get_matching_blocks():
        for k in range(m.a, m.a + m.size): hit[own[k]] += 1
    s = [i for i, x in enumerate(w) if kind(x) == 'sure']
    print(f'  {name}: sure words with every letter in the decode {sum(hit[i] == own.count(i) for i in s)} of {len(s)}; letters {sum(hit[i] for i in s)} of {sum(own.count(i) for i in s)}')
t = open(D + '019_pl_before.txt', encoding='utf8').read(); w = count('before', t); support('old keys', w, old)
ch = [l.rstrip('\n').split('\t') for l in open(D + 'reading_changes_019_v2.tsv', encoding='utf8') if l[0] != '#']
for piece, name in (('2', 'after 483 and 1490 only'), ('1', 'after the values of 001')):
    for p, n, a, b, why in ch:
        if p != piece: continue
        assert t.count(a) == int(n), (a, t.count(a)); t = t.replace(a, b)
    w = count(name, t); support('with the additions', w, (P2,) + old if piece == '2' else keys)
occ = [g for _, gs in G for g in gs if g in X]
print(f'additions: {len(X)} values, {len({*occ})} of them in 019 at {len(occ)} places')
if '--write' in sys.argv:
    t = t.replace('\n', '\n# 25 Dec 2026: changed by verification_kubafracek/001_front/apply_019.py; the text before is 019_pl_before.txt there.\n', 1)
    open('texts/019_pl.txt', 'w', encoding='utf8', newline='\n').write(t)
    with open(D + 'decoded_019_v2.txt', 'w', encoding='utf8', newline='\n') as f:
        f.write('# Raw decode of despatch 019 with key_additions_001.tsv, key_additions_019.tsv, key A and K4, in that order. | between groups; <n> = no value.\n')
        for ln, gs in G: f.write(ln + ' ' + '|'.join(value(x, keys) if value(x, keys) is not None else f'<{x}>' for x in gs) + '\n')
