"""Calibration before the freeze (does NOT decode the letter with the real key).
1) null distribution on the real ciphertext (shuffled keys only);
2) planted control: a Latin text (Cicero, In Catilinam I 1-2) enciphered with the settled key, random homophones,
   nulls inserted at the letter's observed null rate, cut to the letter's length; scored with the real key and with shuffled keys.
usage: python3 -I calibrate.py key.tsv letter.txt lexicon.json.gz control.txt"""
import sys, random, re
sys.path.insert(0, __file__.rsplit('/', 1)[0]) if '/' in __file__ else None
from decode import load_key
from measure import lexicon, stream, coverage, shuffled, norm
k = load_key(sys.argv[1]); lex = lexicon(sys.argv[3])
lines = [l.rstrip('\n').partition('\t')[2] for l in open(sys.argv[2], encoding='utf-8') if l.strip() and not l.startswith('#')]
nul = sorted(coverage(stream(shuffled(k, s), lines), lex)[0] for s in range(1000))
print(f'real ciphertext, 1000 shuffled keys: mean {sum(nul)/1000:.3f} p99 {nul[989]:.3f} max {nul[-1]:.3f}')
inv = {}
for t, v in k.items(): inv.setdefault(v, []).append(t)
txt = re.sub('[^a-z]', '', norm(open(sys.argv[4]).read()))
txt = txt.replace('w', 'u').replace('y', 'i').replace('z', 's').replace('k', 'c')
ntok = sum(len([t for t in re.findall(r'\[[^\]]*\]|\S+', l) if not t.startswith('[')]) for l in lines)
rng = random.Random(7); toks = []
for ch in txt:
    if rng.random() < 0.08: toks.append(rng.choice(inv['null']))
    toks.append(rng.choice(inv[ch]))
toks = toks[:ntok]
plant = [' '.join(toks[i:i+35]) for i in range(0, len(toks), 35)]
r, tot = coverage(stream(k, plant), lex)
pn = sorted(coverage(stream(shuffled(k, s), plant), lex)[0] for s in range(200))
print(f'planted Latin control ({tot} letters): real key {r:.3f}; 200 shuffled keys mean {sum(pn)/200:.3f} max {pn[-1]:.3f}')
# planted control with 10% of tokens replaced by random key tokens (transcription noise)
alltok = [t for t in k]; toks2 = [t if rng.random() > 0.10 else rng.choice(alltok) for t in toks]
plant2 = [' '.join(toks2[i:i+35]) for i in range(0, len(toks2), 35)]
r2, _ = coverage(stream(k, plant2), lex)
print(f'planted control with 10% token noise: real key {r2:.3f}')
