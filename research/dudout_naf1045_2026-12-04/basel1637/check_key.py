# Enciphers each gloss of the sample with the key rebuilt from the glosses and compares it with our reading of the cipher word.
# This is an agreement check between key and glosses, not a blind measure (the readings were revised with the key in view).
import csv, os
D = os.path.dirname(os.path.abspath(__file__))
P2C = dict(a='g', b='m', c='w', d='x', e='n', f='y', g='a', h='l', i='k', k='i', l='h', m='b', n='e',
           o='r', p='t', r='o', s='u', t='p', u='s', v='s', w='e', y='f', z='g', ü='s', ö='r')
rows = [r for r in csv.reader((l for l in open(os.path.join(D, "glossed_pairs_sample.tsv"), encoding="utf-8") if not l.startswith("#")), delimiter="\t")][1:]
tot = ok = 0
for fol, c, g, *_ in rows:
    enc = "".join(P2C.get(ch, "?") for ch in g)
    n = sum(a == b for a, b in zip(enc, c)); m = max(len(enc), len(c))
    tot += m; ok += n
    print(f"{fol:4} {g:14} -> {enc:14} read {c:14} {n}/{m}")
print(f"letters agreeing: {ok}/{tot} = {ok/tot:.1%}")
