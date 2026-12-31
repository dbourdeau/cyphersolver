"""Check reading_words.txt against the decoded frozen signs, and count the cipher words."""
import os
from collections import Counter
from measure import key, table, dec
D = os.path.dirname(os.path.abspath(__file__)) + '/'
K, T = key(), table('transcription.tsv'); W = table('reading_words.txt'); C = Counter(); rows = []; half = None
for l in T:
    d = dec(T[l].split(), K); left = ''
    if l not in W:
        assert d == '', (l, d); continue
    for w in W[l].split():
        s, _, r = w.partition('>'); body = s.strip('=')
        left += K['N' + s[1:]][1] if s[0] == '@' else '' if s == '_' else body
        if s.endswith('='): half = body; continue            # counted with its second half on the next line
        if r == '-': C['clear text, not counted'] += 1; continue
        full = (half + body) if s[0] == '=' else body
        if s[0] == '=': half = None
        st = 'signs' if not r else 'unresolved' if r[0] == '<' else 'restored' if r[0] == '[' else 'probable' if r[-1] == '?' else 'gloss'
        C[st] += 1; rows.append((l, st, full, r.strip('?')))
    assert left == d, (l, left, d)
n = sum(C[k] for k in ('signs', 'gloss', 'probable', 'restored', 'unresolved'))
a, b = C['signs'], C['signs'] + C['gloss'] + C['probable']
print(dict(C)); print(f'cipher words: {n}')
print(f'strict (key and signs alone): {a}/{n} = {a / n:.3f}')
print(f'with the period gloss (#4889), probable included: {b}/{n} = {b / n:.3f}; without the probable: {b - C["probable"]}/{n} = {(b - C["probable"]) / n:.3f}')
for r in rows:
    if r[1] != 'signs': print('\t'.join(r))
