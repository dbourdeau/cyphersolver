"""Positive control (PROTOCOL_H.md): an Italian passage written for the purpose, enciphered with one reader's key
(letters only), 12% tokens replaced from the reader's own letter tokens, 3% dropped; measured as the letter will be.
usage: python -I calibrate_H.py lex key letter"""
import sys, random, re, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode_H import load_key, load_text, decode, permuted, spelling
from measure_H import segments, coverage
TEXT = ("illustrissimo signore el conte iacomo e venuto ad bologna con le gente sue et dice che vole passare in toscana "
        "et messer tiberto ha mandato uno suo ad dire che vole venire ad servire la vostra signoria quando sera chiamato "
        "de questo ne ho voluto avisare la vostra signoria alla quale me recomando")
lex = {w.strip().lower().replace('j','i').replace('v','u') for w in open(sys.argv[1]) if w.strip()}
key = load_key(sys.argv[2]); inv = collections.defaultdict(list)
for s, v in key.items():
    if re.fullmatch(r'[a-z]', v): inv[v].append(s)
inventory = load_text(sys.argv[3])
for seed in (1, 2, 3):
    rnd = random.Random(seed); toks = []
    for c in TEXT.replace(' ', ''):
        c = {'j': 'i', 'v': 'u', 'k': 'c', 'w': 'u'}.get(c, c)
        if c in inv: toks += list(rnd.choice(inv[c]))
    clean = coverage(segments(decode(toks, key)), lex)[0]
    noisy = [rnd.choice(inventory) if rnd.random() < 0.12 else t for t in toks if rnd.random() >= 0.03]
    nz = coverage(segments(decode(noisy, key)), lex)[0]
    nulls = sorted(coverage(segments(decode(noisy, permuted(key, s))), lex)[0] for s in range(1, 101))
    print(f'{sys.argv[2]} seed {seed}: clean {clean:.3f} noisy {nz:.3f} shuffled-key max {nulls[-1]:.3f}')
