"""Calibration before the freeze: shuffled keys on the settled text (no real decode), and positive controls
(German passages written for the purpose, enciphered with this key; 0/10% token noise). usage: python -I calibrate.py"""
import random, statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_key, load_text, stream, permuted
from measure import segments, coverage
key = load_key('key_settled.tsv'); lex = {w.strip() for w in open('lex_de.txt') if w.strip()}
lines = load_text('settled.txt')
nl = sorted(coverage(segments(stream(lines, permuted(key, 5000 + s))), lex)[0] for s in range(200))
print(f'shuffled keys on the letter (seeds 5000-5199): mean={statistics.mean(nl):.3f} max={nl[-1]:.3f}')
inv = {}
for g, v in key.items(): inv.setdefault(v, []).append(g)
P = ["meinem gnedigen fursten und herrn hiemit underthenig zu berichten das der feind noch zu coln liegt",
     "ich habe ewer schreiben empfangen und wolle euch berichten was alhie vorgehet mit dem volck"]
for ptxt in P:
    for noise in (0.0, 0.10):
        sc = []
        for seed in range(20):
            r = random.Random(seed); toks = []
            for ch in ptxt.replace(' ', '').replace('v', 'u'):
                toks.append(r.choice(inv[ch]))
                if r.random() < 0.15: toks.append(r.choice(inv['']))
                if r.random() < noise: toks[-1] = r.choice(list(key))
            res = stream({'T1': [], 'T2': [], 'C1': toks, 'C2': [], 'C3': [], 'C4': []}, key)
            sc.append(coverage(segments(res), lex)[0])
        print(f'positive control noise={noise:.2f}: mean={statistics.mean(sc):.3f} min={min(sc):.3f}  [{ptxt[:30]}...]')
