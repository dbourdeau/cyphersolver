"""Frozen decode and score for the Carpi test (written 28 Nov 2026 before any held-out decoding).
Decoding: each group -> tokens (tokens_pair: ties fused to the next sign, marks fused to the sign before, any two
adjacent circles o/s read as one token OO); codes first passed through COLLAPSE (CX1->d, +->t, s->o: shape pairs the two blind transcribers split differently, merged so that the key and the single-entry held-out transcription share one code set; BX5->CX3 and BX6->q/ by adjudicator rules 6-7); each token -> its key value; a token
with no key value -> '?'.
Score: share of decoded letters (letters, not '?') that are covered when each group's decoded string is cut into
words of the fixed lists (lex_latin.txt + lex_italian.txt, words of 3+ letters, plus the two- and three-letter words in SHORT; single letters never count) by the cut that covers
most letters; '?' is never covered. Control: the same score for 1,000 tables made by shuffling the key's values among
its signs (random seed 20261128). Pass: real score above the 99th percentile of the 1,000 shuffled scores AND at
least 0.30.
Strict count (reported, no pass role): groups whose whole decoded string has no '?' and is one listed word.
Gloss check (reported, no pass role): share of glossed groups whose decoded string equals the normalized gloss.
usage: decode_test.py key.tsv transcription.tsv letters lexdir outdir"""
import csv, sys, os, random, re
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from tokens_pair import toks
COLLAPSE = {'CX1': 'd', 'BX5': 'CX3', 'BX6': 'q/', '+': 't', 's': 'o'}  # coarse code set: shape pairs the blind transcribers split differently
SHORT = set('et in ad ut de ex si se me te ne ac ab ob per non il la di da che lo le el al'.split())
def norm(w):
    w = w.lower().replace('j', 'i').replace('v', 'u').replace('y', 'i').replace('k', 'c').replace('ae', 'e').replace('oe', 'e')
    return re.sub('[^a-z]', '', w)
def load_key(p): return {r['sign']: r['value'] for r in csv.DictReader(open(p, encoding='utf8'), delimiter='\t')}
def groups(p, letters):
    out = []
    for r in csv.DictReader(open(p, encoding='utf8'), delimiter='\t'):
        if r['letter'] not in letters: continue
        s = ' '.join(COLLAPSE.get(t, t) for t in r['signs'].split())
        t = toks(s)
        if t: out.append((r, t))
    return out
def lex(d):
    W = set()
    for f in ('lex_latin.txt', 'lex_italian.txt'):
        W |= {w.strip() for w in open(os.path.join(d, f)) if len(w.strip()) >= 3}
    return W | SHORT
def cover(s, W, maxw=16):
    n = len(s); best = [0] * (n + 1)
    for i in range(1, n + 1):
        b = best[i - 1]
        for k in range(1, min(maxw, i) + 1):
            w = s[i - k:i]
            if '?' not in w and w in W: b = max(b, best[i - k] + k)
        best[i] = b
    return best[n]
def score(G, key, W):
    cov = tot = 0
    for r, t in G:
        s = ''.join(key.get(x, '?') for x in t)
        tot += sum(c != '?' for c in s); cov += cover(s, W)
    return cov / tot if tot else 0.0
if __name__ == '__main__':
    kp, tp, letters, lexdir, out = sys.argv[1], sys.argv[2], set(sys.argv[3].split(',')), sys.argv[4], sys.argv[5]
    os.makedirs(out, exist_ok=True)
    key = load_key(kp); G = groups(tp, letters); W = lex(lexdir)
    real = score(G, key, W)
    rnd = random.Random(20261128); signs = sorted(key); vals = [key[s] for s in signs]; sh = []
    for _ in range(1000):
        v = vals[:]; rnd.shuffle(v); sh.append(score(G, dict(zip(signs, v)), W))
    sh.sort(); p99 = sh[989]
    strict = hit_g = glossed = 0
    with open(os.path.join(out, 'decoded.tsv'), 'w', encoding='utf8') as f:
        f.write('letter\timage\tline\tgrp\ttokens\tdecoded\tgloss\n')
        for r, t in G:
            s = ''.join(key.get(x, '?') for x in t)
            if '?' not in s and s in W: strict += 1
            g = norm(re.sub(r'\[[^\]]*\]', '', r.get('gloss') or '').replace('?', ''))
            if g and g != '>':
                glossed += 1; hit_g += (s == g)
            f.write('\t'.join([r['letter'], r['image'], r['line'], r['grp'], ' '.join(t), s, r.get('gloss') or '']) + '\n')
    res = {'groups': len(G), 'real_score': round(real, 4), 'shuffled_p99': round(p99, 4), 'shuffled_max': round(sh[-1], 4),
           'shuffled_median': round(sh[500], 4), 'pass': real > p99 and real >= 0.30, 'strict_words': strict,
           'glossed_groups': glossed, 'gloss_exact': hit_g}
    open(os.path.join(out, 'RESULT.txt'), 'w').write('\n'.join('%s\t%s' % kv for kv in res.items()) + '\n')
    print(res)
