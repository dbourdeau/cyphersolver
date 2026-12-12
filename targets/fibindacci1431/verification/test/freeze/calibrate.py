"""Positive control: the clear Italian of the two letters (reader B's best-effort clear text), enciphered with the key
(each letter to one of its signs at random, seed 1), measured like the real text; and the null on reader B's
cipher transcriptions. usage: python -I calibrate.py key.tsv lex.txt clearsource1 [clearsource2 ...]"""
import sys, re, random, os, tempfile
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key
from measure import segments, coverage, load_lex
keyf, lexf = sys.argv[1], sys.argv[2]
L, W, N = load_key(keyf); lex = load_lex(lexf)
inv = {}
for g, v in L.items(): inv.setdefault(v, []).append(g)
clear = ' '.join(m for p in sys.argv[3:] for m in re.findall(r'\{([^}]*)\}', open(p, encoding='utf-8').read()))
clear = re.sub(r'\([^)]*\)|\.\.\.', ' ', clear).lower().replace('j', 'i').replace('v', 'u').replace('k', 'c').replace('y', 'i')
rnd = random.Random(1); toks = []
for ch in clear:
    if ch == 'u' and 'u' not in inv: ch = 'v'
    if ch in inv: toks.append(rnd.choice(sorted(inv[ch])))
fd, tmp = tempfile.mkstemp(suffix='.txt'); os.write(fd, ('P1L01 ' + ' '.join(toks) + '\n').encode()); os.close(fd)
print('positive control: %d letters enciphered; coverage %.3f' % (len(toks), coverage(segments([tmp], L, W, N), lex)[0]))
