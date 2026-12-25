"""Rebuild key.tsv from the keyword ATHLONE by both of G.H.Q.'s 1921 set-ups and check the layout's rules on the telegrams.
9 Mar 1921 layout: keyword, unused letters to 13 (J left out), the other twelve reversed beneath, the 13th for itself.
22 Jan 1921 set-up: keyword letters paired in order with letters taken from Z upward (skipping used ones), then the
first unused letter from A down paired with the next unused from Z up, and so on; a letter left over stands for itself."""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def kw(w): o = []; [o.append(c) for c in w.replace('J', 'I') if c in A25 and c not in o]; return o
def layout(w):
    top = kw(w); top += [c for c in A25 if c not in top][:13 - len(top)]
    bot = sorted([c for c in A25 if c not in top], reverse=True); k = {top[12]: top[12]}
    for a, b in zip(top[:12], bot): k[a], k[b] = b, a
    return k
def firstway(w):
    used = set(); k = {}; rev = A25[::-1]
    for c in kw(w):
        if c in used: continue
        p = next(r for r in rev if r not in used and r != c); used |= {c, p}; k[c], k[p] = p, c
    rest = [c for c in A25 if c not in used]
    while len(rest) >= 2: a = rest.pop(0); b = rest.pop(); k[a], k[b] = b, a
    for c in rest: k[c] = c
    return k
key = {}
for l in open(os.path.join(UP, 'key.tsv')):
    if l.startswith(('#', 'cipher')) or not l.strip(): continue
    c, p = l.split('\t')[:2]; key[c] = p.upper()
a, b = layout('ATHLONE'), firstway('ATHLONE')
print('9 Mar layout = key.tsv:', a == key, '| 22 Jan set-up = key.tsv:', b == key)
print('self-paired letters:', [c for c in A25 if key[c] == c], '| J in the copy:', 'J' in open(os.path.join(UP, 'transcription.txt')).read().split('E1\t')[1])
T = {l.split('\t')[0]: l.split('\t')[1].replace(' ', '').strip() for l in open(os.path.join(UP, 'transcription.txt')) if l[:2] in ('E1', 'E2')}
for lab, ct in T.items():
    body = ct[3:-3]; d = ''.join(key[c] for c in body)
    print(lab, len(ct), 'letters; dummies', ct[:3], ct[-3:], '->', ''.join(key[c] for c in ct[:3]).lower(), ''.join(key[c] for c in ct[-3:]).lower())
    print('   body', d.lower(), '| cipher I (plain i) at body positions', [i for i, c in enumerate(body) if c == 'I'])
