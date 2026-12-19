"""Frozen measurement for R1369 (PROTOCOL.md).  usage: python3 -I measure.py key.tsv letter.txt lexicon.json.gz [N=1000] [--o-sign]
Score = share of decoded cipher letters covered by Latin lexicon words of 4+ letters in a best segmentation
(u/v and i/j merged; '?' breaks a word). Null: N keys made by shuffling the plaintext values among the key's
cipher tokens (nulls kept), seeds 0..N-1. Prints the real score, null mean, 99th percentile, max, rank."""
import sys, json, gzip, random, re
sys.path.insert(0, __file__.rsplit('/', 1)[0]) if '/' in __file__ else None
from decode import load_key, decode_line
def norm(s): return s.lower().replace('j', 'i').replace('v', 'u')
def lexicon(p):
    d = json.load(gzip.open(p, 'rt', encoding='utf-8'))
    return {norm(w) for w in d if re.fullmatch(r'[a-zA-Z]+', w) and len(w) >= 4}
def stream(k, lines):
    out = []
    for text in lines:
        d = decode_line(text, k)
        out.append(re.sub(r'\[[^\]]*\]', ' ', d))
    return norm(' '.join(out))
def coverage(s, lex, maxlen=18):
    segs = [x for x in re.split(r'[^a-z]+', s) if x]
    tot = sum(len(x) for x in segs); cov = 0
    for x in segs:
        n = len(x); best = [0]*(n+1)
        for i in range(1, n+1):
            b = best[i-1]
            for L in range(4, min(maxlen, i)+1):
                if x[i-L:i] in lex and best[i-L]+L > b: b = best[i-L]+L
            best[i] = b
        cov += best[n]
    return cov/tot if tot else 0.0, tot
def shuffled(k, seed):
    toks = [t for t, v in k.items() if v != 'null']; vals = [k[t] for t in toks]
    random.Random(seed).shuffle(vals)
    k2 = dict(k); k2.update(dict(zip(toks, vals))); return k2
if __name__ == '__main__':
    o = '--o-sign' in sys.argv; args = [a for a in sys.argv[1:] if not a.startswith('--')]
    k = load_key(args[0], o); lex = lexicon(args[2]); N = int(args[3]) if len(args) > 3 else 1000
    lines = [l.rstrip('\n').partition('\t')[2] for l in open(args[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
    real, tot = coverage(stream(k, lines), lex)
    nul = sorted(coverage(stream(shuffled(k, s), lines), lex)[0] for s in range(N))
    rank = sum(1 for x in nul if x >= real)
    print(f'letters {tot}  real {real:.3f}  null mean {sum(nul)/N:.3f}  p99 {nul[int(0.99*N)-1]:.3f}  max {nul[-1]:.3f}  null>=real {rank}/{N}')
