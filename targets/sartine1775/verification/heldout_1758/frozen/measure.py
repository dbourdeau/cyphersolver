"""Held-out measure for the Sartine key on a settled transcription (no reference plaintext needed).

S = share of decoded characters covered by French dictionary words of 4 or more letters (best non-overlapping cover,
dynamic programming), over the gap-free segments of the decode. Tokens that are doubtful (x, ? or a|b), figures
({figure}), struck ({struck}) or absent from the key are gaps; null values (key value 0) are dropped without a gap.
Controls: K value-shuffled keys (the key's values permuted over its groups) and K token-order shuffles of each run
decoded with the true key. Report S, token coverage, both control maxima, 99th percentiles and z-scores.

Usage: python3 -I measure.py <key.tsv> <dictionary.txt> <transcription> [--k 1000] [--seed 1758]
       [--exclude f75v.1,f78r.1] [--decode out.txt]"""
import sys, re, random, unicodedata, statistics
MINLEN = int(sys.argv[sys.argv.index("--minlen") + 1]) if "--minlen" in sys.argv else 6

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

def load_key(p):
    key = {}
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        f = l.rstrip('\n').split('\t')
        if f[0] == 'group':
            continue
        key[f[0]] = '' if f[1] == '0' else norm(f[1])
    return key

def load_runs(p, exclude=()):
    """Runs = maximal sequences of cipher lines not interrupted by a CLEAR line. Token = (label, base, scorable)."""
    runs, cur = [], []
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        if l.startswith('CLEAR'):
            if cur:
                runs.append(cur); cur = []
            continue
        parts = l.split('  #')[0].split()
        lab = parts[0]
        for g in parts[1:]:
            base = re.split(r'[_^{]', g)[0]
            bad = bool(re.search(r'[x?|]', g)) or '{figure}' in g or '{struck}' in g or lab in exclude
            if '{struck}' in g:
                continue
            cur.append((lab, base, not bad))
    if cur:
        runs.append(cur)
    return runs

def decode_run(run, key):
    """Gap-free segments, each a list of the non-empty token values."""
    segs, s = [], []
    for lab, b, ok in run:
        if ok and b in key:
            if key[b]:
                s.append(key[b])
        else:
            if s:
                segs.append(s)
            s = []
    if s:
        segs.append(s)
    return segs

def cover(vals, words, maxlen):
    """Most characters coverable by non-overlapping dictionary words that each SPAN a token boundary
    (a word lying inside one token's value earns nothing: whole-word code values would otherwise score under any key)."""
    s = ''.join(vals); n = len(s)
    starts, p = [], 0
    for v in vals:
        starts.append(p); p += len(v)
    tok_start = [0] * n
    for t, st in enumerate(starts):
        for k in range(st, st + len(vals[t])):
            tok_start[k] = st
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        b = best[i - 1]
        for j in range(max(0, i - maxlen), i - MINLEN + 1):
            if tok_start[j] == tok_start[i - 1]:
                continue                       # word lies within a single token
            if s[j:i] in words:
                c = best[j] + (i - j)
                if c > b:
                    b = c
        best[i] = b
    return best[n]

def score(runs, key, words, maxlen):
    tot = cov = 0
    for r in runs:
        for seg in decode_run(r, key):
            tot += sum(len(v) for v in seg); cov += cover(seg, words, maxlen)
    return cov / tot if tot else 0.0

def main():
    a = sys.argv
    keyp, dictp, trp = a[1], a[2], a[3]
    K = int(a[a.index('--k') + 1]) if '--k' in a else 1000
    seed = int(a[a.index('--seed') + 1]) if '--seed' in a else 1758
    excl = tuple(a[a.index('--exclude') + 1].split(',')) if '--exclude' in a else ()
    key = load_key(keyp)
    words = set(w.strip() for w in open(dictp, encoding='utf-8') if len(w.strip()) >= MINLEN)
    maxlen = max(len(w) for w in words)
    runs = load_runs(trp, excl)
    toks = [t for r in runs for t in r]
    scor = [t for t in toks if t[2]]
    known = [t for t in scor if t[1] in key]
    S = score(runs, key, words, maxlen)
    rng = random.Random(seed)
    groups, vals = list(key), list(key.values())
    nv = []
    for _ in range(K):
        v = vals[:]; rng.shuffle(v)
        nv.append(score(runs, dict(zip(groups, v)), words, maxlen))
    rng2 = random.Random(seed + 1)
    no = []
    for _ in range(K):
        sr = []
        for r in runs:
            r2 = r[:]; rng2.shuffle(r2); sr.append(r2)
        no.append(score(sr, key, words, maxlen))
    def summ(x):
        x = sorted(x)
        return x[-1], x[int(0.99 * len(x)) - 1], statistics.mean(x), statistics.pstdev(x)
    mv, pv, muv, sdv = summ(nv); mo, po, muo, sdo = summ(no)
    print(f'file\t{trp}')
    print(f'tokens\t{len(toks)}\tscorable\t{len(scor)}\tknown_in_key\t{len(known)}\tcoverage\t{len(known)/max(1,len(scor)):.4f}')
    print(f'S\t{S:.4f}')
    print(f'value_shuffle\tmax\t{mv:.4f}\tp99\t{pv:.4f}\tmean\t{muv:.4f}\tsd\t{sdv:.4f}\tz\t{(S-muv)/sdv if sdv else 0:.1f}\tK\t{K}\tseed\t{seed}')
    print(f'order_shuffle\tmax\t{mo:.4f}\tp99\t{po:.4f}\tmean\t{muo:.4f}\tsd\t{sdo:.4f}\tz\t{(S-muo)/sdo if sdo else 0:.1f}\tK\t{K}\tseed\t{seed+1}')
    if '--decode' in a:
        with open(a[a.index('--decode') + 1], 'w', encoding='utf-8') as f:
            for r in runs:
                lab0 = None; line = []
                for lab, b, ok in r:
                    if lab != lab0 and line:
                        f.write(lab0 + '\t' + ' '.join(line) + '\n'); line = []
                    lab0 = lab
                    line.append((key[b] if key[b] else '·') if ok and b in key else f'[{b}]')
                if line:
                    f.write(lab0 + '\t' + ' '.join(line) + '\n')
                f.write('--\n')

if __name__ == '__main__':
    main()
