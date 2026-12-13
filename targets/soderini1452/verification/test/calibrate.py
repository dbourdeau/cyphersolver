"""Calibration before the freeze: (1) null on blind reader B's and C's transcriptions; (2) positive control: 320 letters of
clear Italian of 1430 (reader B's best-effort clear text of R3764, another letter) enciphered with key 12 (random sign per
letter, seed 1), measured the same way. usage: python -I calibrate.py key.tsv lex.txt clearsource B.txt C.txt"""
import sys, re, random, os, tempfile, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key, permuted
from measure import segments, coverage, load_lex
keyf, lexf, src = sys.argv[1:4]
L, W, N = load_key(keyf); lex = load_lex(lexf)
for p in sys.argv[4:]:
    t = open(p, encoding='utf-8').read().replace('dot dot', 'dots2')
    fd, tmp = tempfile.mkstemp(suffix='.txt'); os.write(fd, t.encode()); os.close(fd)
    nl = sorted(coverage(segments([tmp], *permuted(L, W, s), N), lex)[0] for s in range(2001, 2201))
    print(f'null on {os.path.basename(p)} (200 shuffled keys, seeds 2001-2200): mean {statistics.mean(nl):.3f} p99 {nl[197]:.3f} max {nl[-1]:.3f}')
inv = {}
for g, v in L.items(): inv.setdefault(v, []).append(g)
clear = ' '.join(re.findall(r'\{([^}]*)\}', open(src, encoding='utf-8').read()))
clear = re.sub(r'clear, best effort:|\([^)]*\)|\.\.\.', ' ', clear).lower().replace('j', 'i').replace('k', 'c').replace('y', 'i').replace('x', 's')
rnd = random.Random(1); toks = []
for ch in clear:
    if ch in inv: toks.append(rnd.choice(sorted(inv[ch])))
    if len(toks) >= 320: break
fd, tmp = tempfile.mkstemp(suffix='.txt'); os.write(fd, ('L01 ' + ' '.join(toks) + '\n').encode()); os.close(fd)
print('positive control: %d letters enciphered; coverage %.3f' % (len(toks), coverage(segments([tmp], L, W, N), lex)[0]))
