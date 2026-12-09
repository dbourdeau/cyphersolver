"""limantour-1905 — single held-out measure (see protocole/PREREG.md).
usage: /usr/bin/python3 -I measure.py <dir>   (dir = this target folder; in the working folder the inputs sat under cle/)
For every CODE token (kind C) of 12.86 and 12.106 that the FROZEN key covers (exact code word, or same code word
plus/minus an ending in ENDINGS), compare the frozen plain value with the contemporary decode at the aligned place.
Agreement: at least one content word (>=4 letters, not in STOP) of the frozen value equals, after normalisation
(lower case, letters/digits only, final 's'/"'s" removed), a word of the aligned decode phrase.
S = agreements / covered tokens.  Witnesses: 200 keys with the frozen plain values permuted at random among the
frozen code words (seed 1905), same rule.  PASS iff covered >= 4 and S >= 0.85 and S >= max(witness) + 0.30.
"""
import sys, os, re, random
ENDINGS = ('s', 'es', 'ed', 'd', 'as', 'a', 'o')
STOP = {'will', 'with', 'from', 'that', 'this', 'have', 'into', 'over', 'then', 'they', 'what', 'when', 'your'}

def norm(w):
    w = re.sub(r"[^a-z0-9]", '', w.lower().replace("'s", ''))
    return w[:-1] if len(w) > 4 and w.endswith('s') else w

def words(s):
    return {norm(x) for x in re.split(r"[\s,.;:()\[\]/-]+", s) if x}

def load_key(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or l.startswith('code\t') or not l.strip():
            continue
        c, v = l.rstrip('\n').split('\t')[:2]
        k[c] = v
    return k

def lookup(tok, key):
    if tok in key:
        return tok
    for c in key:
        for e in ENDINGS:
            if tok == c + e or c == tok + e:
                return c
    return None

def score(align, key):
    cov = agr = 0; rows = []
    for n, tok, kind, dec in align:
        if kind != 'C':
            continue
        c = lookup(tok, key)
        if c is None:
            continue
        cov += 1
        content = {w for w in words(key[c]) if len(w) >= 4 and w not in STOP}
        ok = bool(content & words(dec))
        agr += ok
        rows.append((tok, c, key[c], dec, ok))
    return cov, agr, rows

def main(d):
    key = load_key(os.path.join(d, 'key_frozen.tsv'))
    align = []
    for f in ('align_12.86.tsv', 'align_12.106.tsv'):
        for l in open(os.path.join(d, f), encoding='utf-8'):
            if l.startswith('#') or l.startswith('n\t') or not l.strip():
                continue
            align.append(l.rstrip('\n').split('\t'))
    ncode = sum(1 for a in align if a[2] == 'C')
    cov, agr, rows = score(align, key)
    for r in rows:
        print('HELDOUT\t%s\t%s\t%s\t%s\t%s' % (r[0], r[1], r[2], r[3], 'AGREE' if r[4] else 'DISAGREE'))
    S = agr / cov if cov else 0.0
    rnd = random.Random(1905); codes = list(key); vals = [key[c] for c in codes]; W = []
    for _ in range(200):
        v = vals[:]; rnd.shuffle(v)
        c2, a2, _ = score(align, dict(zip(codes, v)))
        W.append(a2 / c2 if c2 else 0.0)
    best = max(W)
    ok = cov >= 4 and S >= 0.85 and S >= best + 0.30
    print('code tokens %d ; covered by frozen key %d ; agree %d ; S = %.3f ; best witness = %.3f ; mean witness = %.3f' % (ncode, cov, agr, S, best, sum(W) / len(W)))
    print('VERDICT', 'PASS' if ok else 'FAIL')

if __name__ == '__main__':
    main(sys.argv[1])
