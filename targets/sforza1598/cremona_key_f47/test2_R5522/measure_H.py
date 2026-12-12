"""Frozen measurement (PROTOCOL_H.md). usage: python -I measure_H.py lex N key_Hn.tsv letter_Hn.txt [--null-only]"""
import sys, re, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode_H import load_key, load_text, decode, permuted, spelling
def segments(res):
    segs = []; cur = ''
    for k, s, v in res:
        if k in ('V', 'F') and spelling(v): cur += v
        elif k == 'S': continue
        else:
            if cur: segs.append(cur); cur = ''
    if cur: segs.append(cur)
    return [x.replace('j', 'i').replace('v', 'u') for x in segs]
def coverage(segs, lex, minlen=4):
    tot = cov = 0
    for s in segs:
        n = len(s); best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i-1]
            for L in range(minlen, min(16, i) + 1):
                if s[i-L:i] in lex and best[i-L] + L > best[i]: best[i] = best[i-L] + L
        tot += n; cov += best[n]
    return (cov / tot if tot else 0.0), tot
if __name__ == '__main__':
    lex = {w.strip().lower().replace('j', 'i').replace('v', 'u') for w in open(sys.argv[1]) if w.strip()}
    nn = int(sys.argv[2]); key = load_key(sys.argv[3]); toks = load_text(sys.argv[4])
    nulls = sorted(coverage(segments(decode(toks, permuted(key, s))), lex)[0] for s in range(1, nn + 1))
    print(f'{sys.argv[3]}: null n={nn} mean={statistics.mean(nulls):.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = coverage(segments(decode(toks, key)), lex)
        print(f'REAL coverage={real:.3f} over {tot} spelled letters; nulls at or above: {sum(x >= real for x in nulls)}')
