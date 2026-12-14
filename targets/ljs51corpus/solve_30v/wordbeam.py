"""Dictionary beam search for 30v.7: every word group must be a word of the Arabic corpora (lang/corpora/ar-*.txt,
28-letter spelling), one letter per sign, no letter on two signs. Groups are taken most-constrained first; a group may
be left out of the dictionary at a fixed penalty (SKIP) so that one mis-transcribed sign does not kill the true key.
Run: python wordbeam.py [beam] [skip_penalty] [fixed, e.g. S11=ا,S2=ل]"""
import os, sys, re, glob, math, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
from lang import lm
import importlib; GROUPS = importlib.import_module(os.environ.get("CHAIN", "chain")).GROUPS

BEAM = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
SKIP = float(sys.argv[2]) if len(sys.argv) > 2 else 16.0
FIXED = dict(kv.split('=') for kv in sys.argv[3].split(',')) if len(sys.argv) > 3 and sys.argv[3] else {}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
cnt = collections.Counter()
for p in sorted(glob.glob(os.path.join(ROOT, 'lang', 'corpora', 'ar-*.txt'))):
    w = 1 if 'classical-poetry' in p else 3          # the Mamluk prose and verse count three times
    for line in open(p, encoding='utf8'):
        for t in lm.norm_arabic(line).split():
            cnt[t] += w
tot = sum(cnt.values())
MINC = 3
bylen = collections.defaultdict(list)
for t, c in cnt.items():
    if c >= MINC: bylen[len(t)].append((t, math.log(c / tot)))
print('words', sum(len(v) for v in bylen.values()), file=sys.stderr)


def pattern(seq):
    d = {}; return tuple(d.setdefault(x, len(d)) for x in seq)


bypat = collections.defaultdict(list)
for L, ws in bylen.items():
    for t, lp in ws: bypat[pattern(t)].append((t, lp))

order = sorted(range(len(GROUPS)), key=lambda i: len(bypat[pattern(GROUPS[i])]) / (1 + 2 * len(GROUPS[i])))
# take groups so that each new one shares signs with those already placed where possible
done, seq = set(), []
left = list(order)
while left:
    best = max(left, key=lambda i: (len(set(GROUPS[i]) & done) / len(set(GROUPS[i])), -order.index(i))) if done else left[0]
    seq.append(best); left.remove(best); done |= set(GROUPS[best])
beam = [(0.0, dict(FIXED), {})]
for gi in seq:
    g = GROUPS[gi]; cands = bypat[pattern(g)]; nxt = []
    for sc, key, words in beam:
        used = set(key.values())
        nxt.append((sc - SKIP, key, {**words, gi: None}))
        for t, lp in cands:
            ok = True; add = {}
            for s, c in zip(g, t):
                k = key.get(s) or add.get(s)
                if k is None:
                    if c in used or c in add.values(): ok = False; break
                    add[s] = c
                elif k != c: ok = False; break
            if ok:
                nk = dict(key); nk.update(add)
                nxt.append((sc + lp, nk, {**words, gi: t}))
    nxt.sort(key=lambda x: -x[0])
    seen, beam = set(), []
    for sc, key, words in nxt:
        sig = tuple(sorted(key.items()))
        if (sig, tuple(sorted((k, v is None) for k, v in words.items()))) in seen: continue
        seen.add((sig, tuple(sorted((k, v is None) for k, v in words.items())))); beam.append((sc, key, words))
        if len(beam) >= BEAM: break
    print(f'group {gi+1:2d} ({len(g)} signs, {len(cands)} words): beam {len(beam)}, best {beam[0][0]:.1f}', file=sys.stderr)
for sc, key, words in beam[:15]:
    out = []
    for i, g in enumerate(GROUPS):
        out.append(words[i] if words[i] else '[' + ''.join(key.get(s, '·') for s in g) + ']')
    print(f'{sc:8.1f} skips {sum(v is None for v in words.values())}  ' + ' '.join(out))
    print('          ' + ' '.join(f'{s}={c}' for s, c in sorted(key.items(), key=lambda kv: int(kv[0][1:]))))
