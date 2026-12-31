"""The one run on the second pair (AMENDMENT-1.md): the frozen table of the first pair on the first 40 cipher lines of EST,LEG,1415,44.
Writes MEASURE2.txt; refuses to run twice. Same decoding, folding and agreement as measure.py (keylib.py)."""
import random, sys
from keylib import *
def ends(ref_words):
    """folded reference and the position of each word end"""
    s, e = '', []
    for w in ref_words:
        s += fold(w); e.append(len(s))
    return s, e
def dists(a, b):
    """Levenshtein distance of a to every prefix of b (bit-parallel, Myers/Hyyro)."""
    m = len(a); mask = (1 << m) - 1; top = 1 << (m - 1); peq = defaultdict(int)
    for i, c in enumerate(a): peq[c] |= 1 << i
    pv, mv, d, out = mask, 0, m, [m]
    for c in b:
        eq = peq.get(c, 0); xv = eq | mv; xh = (((eq & pv) + pv) ^ pv) | eq
        ph = mv | ~(xh | pv) & mask; mh = pv & xh
        if ph & top: d += 1
        elif mh & top: d -= 1
        ph = (ph << 1 | 1) & mask; mh = mh << 1 & mask
        pv = mh | ~(xv | ph) & mask; mv = ph & xv; out.append(d)
    return out
def best(txt, s, e):
    """best agreement over the word ends of the reference: (agreement, end)"""
    D = dists(txt, s)
    return max((1 - D[k] / max(len(txt), k), k) for k in e)
def dec(t, whole, p):
    try: return decode([t], whole, p)[0]
    except ValueError: return None
def selftest():
    r = random.Random(1)
    for _ in range(300):
        a = ''.join(r.choice('abc?') for _ in range(r.randint(1, 40))); b = ''.join(r.choice('abc') for _ in range(r.randint(1, 60)))
        assert dists(a, b) == [lev(a, b[:k]) for k in range(len(b) + 1)]
    print('selftest ok')
def main():
    out = H / 'MEASURE2.txt'; assert not out.exists(), 'already measured'
    rows = lines('transcription_44.txt'); assert len(rows) == 40
    toks = [t for _, r in rows for t in r]
    words = ' '.join(l.split('\t')[1] for l in (H / 'reference_41.txt').read_text(encoding='utf8').splitlines() if l[0] != '#').split()
    s, e = ends(words)
    whole, p = build()
    val = [dec(t, whole, p) for t in toks]
    txt = ''.join('?' if v is None else v for v in val)
    a, k = best(fold(txt), s, e)
    rnd = random.Random(15810805); ctl = []
    for _ in range(200):
        q = {}
        for kk, d in p.items():
            vs = list(d.values()); rnd.shuffle(vs); q[kk] = dict(zip(d, vs))
        ctl.append(best(fold(''.join('?' if v is None else v for v in (dec(t, None, q) for t in toks))), s, e)[0])
    ref = words[:e.index(k) + 1]; R = ' '.join(ref)
    miss = Counter(t for t, v in zip(toks, val) if v is None)
    L = [f'signs {len(toks)}; decoded {sum(v is not None for v in val)}; by whole sign {sum(t in whole for t in toks)}',
         f'reference {k} letters, to "... {" ".join(ref[-6:])}"; output {len(fold(txt))}',
         f'agreement {a:.4f}', f'best control {max(ctl):.4f}; mean {sum(ctl) / 200:.4f}; margin {a - max(ctl):.4f}',
         f'same end of the reference: strict {agree(fold(txt, strict=True), fold(R, strict=True)):.4f}; wide {agree(fold(txt, wide=True), fold(R, wide=True)):.4f}',
         'criterion (>= 0.85 and margin >= 0.30): ' + ('met' if a >= .85 and a - max(ctl) >= .30 else 'NOT met'),
         f'no value ({sum(miss.values())} signs): ' + ' '.join(f'{t} {n}' for t, n in miss.most_common()), '']
    L += [n + '\t' + ' '.join(f'[{t}]' if dec(t, whole, p) is None else dec(t, whole, p) or '-' for t in r) for n, r in rows]
    out.write_text('\n'.join(L) + '\n', encoding='utf8'); print('\n'.join(L))
if __name__ == '__main__': selftest() if sys.argv[1:] == ['selftest'] else main()
