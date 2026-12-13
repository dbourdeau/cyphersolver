"""Frozen measurement (PROTOCOL.md): lexicon coverage of the decoded cipher text, real key against shuffled keys.
usage: python -I measure.py key_settled.tsv lex_italian.txt N_NULLS transcription1 [transcription2 ...]"""
import sys, re, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key, runs, decode_run, permuted

def segments(trans, pairs, codes, punct):
    """Decoded cipher text, split at punctuation, clear words and unread groups; code words kept as given."""
    segs = []
    for f in trans:
        for r in runs(f):
            if r.startswith('['): continue
            cur = ''
            for k, g, p in decode_run(r, pairs, codes, punct):
                if k == 'P' or p.startswith('<'):
                    if cur: segs.append(cur); cur = ''
                    continue
                cur += re.sub(r'[^a-z]', '', p.lower().replace('j', 'i').replace('v', 'u'))
            if cur: segs.append(cur)
    return segs

def coverage(segs, lex, minlen=3):
    tot = cov = 0
    for s in segs:
        n = len(s); best = [0] * (n + 1)
        for i in range(1, n + 1):
            best[i] = best[i-1]
            for L in range(minlen, min(16, i) + 1):
                if s[i-L:i] in lex and best[i-L] + L > best[i]: best[i] = best[i-L] + L
        tot += n; cov += best[n]
    return cov / tot if tot else 0.0, tot

if __name__ == '__main__':
    key, lexf, nn = sys.argv[1], sys.argv[2], int(sys.argv[3]); trans = [a for a in sys.argv[4:] if not a.startswith("--")]
    lex = {w.strip().lower().replace('j', 'i').replace('v', 'u') for w in open(lexf, encoding='utf-8') if w.strip()}
    pairs, codes, punct = load_key(key)
    nulls = []
    for seed in range(1, nn + 1):
        p2, c2 = permuted(pairs, codes, seed)
        nulls.append(coverage(segments(trans, p2, c2, punct), lex)[0])
    nulls.sort()
    print(f'null n={nn} mean={statistics.mean(nulls):.3f} sd={statistics.pstdev(nulls):.3f} p99={nulls[int(0.99*nn)-1]:.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, tot = coverage(segments(trans, pairs, codes, punct), lex)
        z = (real - statistics.mean(nulls)) / (statistics.pstdev(nulls) or 1)
        print(f'REAL coverage={real:.3f} over {tot} decoded letters; z={z:.1f}; nulls above real: {sum(x >= real for x in nulls)}')
