"""The one test: reserved lines 43v L09-L20. Writes MEASURE.txt; refuses to run twice."""
import random
from keylib import *
out = H / 'MEASURE.txt'
assert not out.exists(), 'already measured'
res = [r for r in lines('transcription.txt') if r[0].startswith('43v') and int(r[0][-2:]) >= 9]
assert len(res) == 12
toks = [t for _, r in res for t in r]
ref = ' '.join(r.split('\t')[1] for r in (H / 'reference.txt').read_text(encoding='utf8').splitlines() if r[0] != '#')
ref = ref[ref.index('dexando de añadir'):]
whole, p = build()
val = decode(toks, whole, p)
txt = ''.join('?' if v is None else v for v in val)
a = agree(fold(txt), fold(ref))
rnd = random.Random(15810801); ctl = []
for _ in range(200):
    q = {}
    for k, d in p.items():
        vs = list(d.values()); rnd.shuffle(vs); q[k] = dict(zip(d, vs))
    ctl.append(agree(fold(''.join('?' if v is None else v for v in decode(toks, None, q))), fold(ref)))
L = [f'signs {len(toks)}; decoded {sum(v is not None for v in val)}; by whole sign {sum(t in whole for t in toks)}',
     f'reference {len(fold(ref))} letters; output {len(fold(txt))}',
     f'agreement {a:.4f}', f'best control {max(ctl):.4f}; mean {sum(ctl) / 200:.4f}; margin {a - max(ctl):.4f}',
     f'strict {agree(fold(txt, strict=True), fold(ref, strict=True)):.4f}; wide {agree(fold(txt, wide=True), fold(ref, wide=True)):.4f}',
     'criterion (>= 0.85 and margin >= 0.30): ' + ('met' if a >= .85 and a - max(ctl) >= .30 else 'NOT met'), 'no value: ' + ' '.join(t for t, v in zip(toks, val) if v is None), '']
L += [n + '\t' + ' '.join(f'[{t}]' if v is None else v or '-' for t, v in zip(r, decode(r, whole, p))) for n, r in res]
out.write_text('\n'.join(L) + '\n', encoding='utf8'); print('\n'.join(L))
