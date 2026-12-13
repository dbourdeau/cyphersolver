"""Frozen measurement (PROTOCOL.md). usage: python -I measure.py key.tsv lex.txt N_NULLS transcription [transcription ...] [--null-only]"""
import sys, re, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key, decode_runs, permuted

def norm(s):
    s = s.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('h', '')
    s = re.sub(r'[^a-z]', '', s)
    return re.sub(r'(.)\1+', r'\1', s)

def segments(paths, letters, words, nulls):
    segs = []
    for p in paths:
        for r in decode_runs(p, letters, words, nulls):
            cur = ''
            for k, v in r:
                if k == 'L': cur += v
                else:                       # word signs and unknown signs end a segment
                    if cur: segs.append(norm(cur)); cur = ''
            if cur: segs.append(norm(cur))
    return [s for s in segs if s]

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

def load_lex(path):
    return {norm(w) for w in open(path, encoding='utf-8') if w.strip()}

if __name__ == '__main__':
    keyf, lexf, nn = sys.argv[1], sys.argv[2], int(sys.argv[3])
    paths = [a for a in sys.argv[4:] if not a.startswith('--')]
    lex = load_lex(lexf); L, W, N = load_key(keyf)
    nulls = []
    for seed in range(1, nn + 1):
        l2, w2 = permuted(L, W, seed)
        nulls.append(coverage(segments(paths, l2, w2, N), lex)[0])
    nulls.sort()
    print(f'null n={nn} mean={statistics.mean(nulls):.3f} sd={statistics.pstdev(nulls):.3f} p99={nulls[int(0.99*nn)-1]:.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = coverage(segments(paths, L, W, N), lex)
        z = (real - statistics.mean(nulls)) / (statistics.pstdev(nulls) or 1)
        print(f'REAL coverage={real:.3f} over {tot} decoded letters; z={z:.1f}; nulls at or above real: {sum(x >= real for x in nulls)}')
