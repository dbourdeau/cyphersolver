"""Frozen measurement: German lexicon coverage of the spelled-out text, real key vs shuffled keys.
usage: python -I measure.py key_settled.tsv lex_de.txt N settled.txt [--null-only]"""
import sys, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key, load_text, stream, permuted
def segments(res):
    segs, cur = [], ''
    for k, v in res:
        if k == 'V': cur += v
        elif k == 'N': continue          # nulls are dropped inside words
        else:
            if cur: segs.append(cur); cur = ''
    if cur: segs.append(cur)
    return [s.replace('j', 'i').replace('v', 'u') for s in segs]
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
    keyf, lexf, nn, tf = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
    lex = {w.strip() for w in open(lexf, encoding='utf-8') if w.strip()}
    key = load_key(keyf); lines = load_text(tf)
    nulls = sorted(coverage(segments(stream(lines, permuted(key, s))), lex)[0] for s in range(1, nn + 1))
    print(f'null n={nn} mean={statistics.mean(nulls):.3f} sd={statistics.pstdev(nulls):.3f} p99={nulls[int(0.99*nn)-1]:.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = coverage(segments(stream(lines, key)), lex)
        z = (real - statistics.mean(nulls)) / (statistics.pstdev(nulls) or 1)
        print(f'REAL coverage={real:.3f} over {tot} spelled letters; z={z:.1f}; nulls at or above real: {sum(x >= real for x in nulls)}')
