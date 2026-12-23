"""Frozen measurement (PROTOCOL_K.md). usage: python3 -I measure_K.py lex N key letter [mapping]"""
import sys, re, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode_K import load_key, load_text, load_map, decode, permuted, spelling
def segments(res):
    segs = []; cur = ''
    for k, s, v in res:
        if k == 'V' and spelling(v): cur += v
        elif k == 'S' and s[0] != '{clear-text}': continue
        else:
            if cur: segs.append(cur); cur = ''
    if cur: segs.append(cur)
    return [x.replace('j', 'i').replace('v', 'u').replace('y', 'i') for x in segs]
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
def holes(res): return sum(1 for r in res if r[0] == 'H')
if __name__ == '__main__':
    lex = {w.strip().lower().replace('j', 'i').replace('v', 'u') for w in open(sys.argv[1]) if w.strip()}
    nn = int(sys.argv[2]); key = load_key(sys.argv[3])
    m = load_map(sys.argv[5]) if len(sys.argv) > 5 and not sys.argv[5].startswith('--') else {}
    toks = load_text(sys.argv[4], m)
    nulls = sorted(coverage(segments(decode(toks, permuted(key, s))), lex)[0] for s in range(1, nn + 1))
    res = decode(toks, key)
    print(f'{sys.argv[3]} map={len(m)} tokens={len(toks)} holes={holes(res)}: null n={nn} mean={statistics.mean(nulls):.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = coverage(segments(res), lex)
        print(f'REAL coverage={real:.3f} over {tot} spelled letters; nulls at or above: {sum(x >= real for x in nulls)}')
