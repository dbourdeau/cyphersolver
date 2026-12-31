"""Checks the pairs against the transcription and the decipherment, writes key_whole.tsv and key_parts.tsv."""
from keylib import *
tr = dict(lines('transcription.txt'))
got = {}
for n, s, v, w in pairs(): got.setdefault(n, []).append(s)
for n in got: assert got[n] == tr[n], (n, [x for x in zip(got[n], tr[n]) if x[0] != x[1]][:3])
assert len(got) == 26
t = fold(''.join(v for _, s, v, w in list(pairs())[6:] if v != '~'))
ref = ' '.join(r.split('\t')[1] for r in (H / 'reference.txt').read_text(encoding='utf8').splitlines() if r[0] != '#')
i = ref.index('dexando de añadir'); r = fold(ref[:i])
print('training pairs against the decipherment: agreement', round(agree(t, r), 4))
whole, p = build()
c = Counter((s, v) for _, s, v, w in pairs()); W = {s for _, s, v, w in pairs() if w}
with open(H / 'key_whole.tsv', 'w', encoding='utf8') as f:
    f.write('sign\tvalue\tkind\tplaces\tother_values\n')
    for s in sorted(whole): f.write('\t'.join([s, whole[s] or '(null)', 'word' if s in W else 'syllable', str(c[s, whole[s]]), ', '.join(f'{v} {n}' for (x, v), n in c.items() if x == s and v not in (whole[s], '~'))]) + '\n')
with open(H / 'key_parts.tsv', 'w', encoding='utf8') as f:
    f.write('kind\tsign\tvalue\n')
    for k in p:
        for s in sorted(p[k]): f.write(f'{k}\t{s}\t{p[k][s]}\n')
bad = [(s, whole[s], compose(s, p)) for s in whole if compose(s, p) != whole[s]]
print(len(whole), 'whole signs;', {k: len(v) for k, v in p.items()}); print('whole value differs from the parts:', bad)
