"""Positive controls (PROTOCOL.md): an Italian passage written for the purpose (not from the letter) is enciphered with
the settled key, then measured exactly as the letter will be; a noisy version replaces 12% of the tokens by tokens drawn
from the letter's own inventory and deletes 3% (transcription noise). usage: python -I calibrate.py key lex letter"""
import sys, random, re, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode_G import load_key, load_text, decode, permuted
from measure_G import segments, coverage
TEXT = ("illustrissimo signore el conte iacomo e venuto ad bologna con le gente sue et dice che vole passare in toscana "
        "bona et che la cosa se fara presto se vostra excellentia gli dara bona resposta ancora intendo che el duca de "
        "borbone et el conte de sancto polo se trovano ad parise et fanno gente per andare contra li inglesi li quali "
        "hanno armato certi navilii et dicono che vengono in normandia el re ha mandato le sue lettere ad tucte le "
        "terre del regno che stiano in ordine et che ognuno sia presto ad cavalcare quando sera chiamato de questo ne "
        "ho voluto avisare vostra excellentia alla quale me recomando")
def encipher(text, key, rnd):
    inv = collections.defaultdict(list)
    for s, v in key.items():
        if re.fullmatch(r'[a-z]{1,2}', v): inv[v].append(s)
    t = text.replace(' ', '').replace('j', 'i').replace('y', 'i'); out = []; i = 0
    while i < len(t):
        two = t[i:i+2]
        if two in inv and rnd.random() < 0.7: out += list(rnd.choice(inv[two])); i += 2; continue
        c = t[i]; c = 'v' if c == 'u' and 'u' not in inv else c
        if c in inv: out += list(rnd.choice(inv[c]))
        i += 1
    return out
if __name__ == '__main__':
    key = load_key(sys.argv[1]); lex = {w.strip().lower().replace('j','i').replace('v','u') for w in open(sys.argv[2]) if w.strip()}
    inventory = load_text(sys.argv[3])
    for seed in (1, 2, 3):
        rnd = random.Random(seed); toks = encipher(TEXT, key, rnd)
        clean = coverage(segments(decode(toks, key)), lex)[0]
        noisy = [rnd.choice(inventory) if rnd.random() < 0.12 else t for t in toks if rnd.random() >= 0.03]
        nz = coverage(segments(decode(noisy, key)), lex)[0]
        nulls = sorted(coverage(segments(decode(noisy, permuted(key, s))), lex)[0] for s in range(1, 101))
        print(f'seed {seed}: clean {clean:.3f}  noisy {nz:.3f}  shuffled-key on noisy: max {nulls[-1]:.3f}')
