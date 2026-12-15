"""Frozen measurement (PROTOCOL.md). usage: python3 -I measure2.py model.tsv N VALUES.tsv key_catalogue.tsv letter.txt [--null-only]
Statistic: mean trigram log-probability per spelled letter of the decode; null: N keys permuting spelled values (measure.shuffled)."""
import sys, statistics
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from decode import load_values, load_catalogue, load_letter, decode
from measure import segments, shuffled
from score import load_model, score
if __name__ == '__main__':
    lp = load_model(sys.argv[1]); nn = int(sys.argv[2]); values = load_values(sys.argv[3]); cat = sys.argv[4]; toks = load_letter(sys.argv[5])
    def run(vals): return score(segments(decode(toks, load_catalogue(cat, vals), vals)), lp)
    nulls = sorted(run(shuffled(values, s))[0] for s in range(1, nn + 1))
    mu = statistics.mean(nulls); sd = statistics.pstdev(nulls)
    print(f'{cat} on {sys.argv[5].rsplit("/",1)[-1]}: null n={nn} mean={mu:.3f} sd={sd:.3f} max={nulls[-1]:.3f}')
    if '--null-only' not in sys.argv:
        real, n = run(values)
        print(f'  REAL score={real:.3f} over {n} letters; z={(real-mu)/sd:.1f}; shuffled keys at or above: {sum(x >= real for x in nulls)}')
