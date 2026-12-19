"""Non-circular 5,000-trial key-permutation French trigram log-likelihood control (from lang/lexicons/fr.json.gz) for targets/figaro1880sep19."""
from collections import Counter
import gzip, json, math, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent
LEX_PATH = HERE.parent.parent / 'lang' / 'lexicons' / 'fr.json.gz'
SERIES = ['6mh2m9609msmg93p5sys6m5s7mg9836', 'mh67583686355mgp93p5sys6mh2m9', '83692dgph637bg83omh693p5sys', '6mh2m9gd2hr3oo8mgoa9t793p4t25sys', 'ym6h2m93y73pt66mg962dgp8365sys', '6m58365ssy32ro5ioyss9mgp93p9iu', 'mghpl92tgbomy93p4i6mh2m995sys', '3y3pt693997y839adut76mh2m95sys']


def main():
    fr_lex = json.loads(gzip.open(LEX_PATH, 'rt', encoding='utf-8').read())
    tri = Counter()
    for w, cnt in fr_lex.items():
        if w.isascii() and w.isalpha():
            for i in range(len(w) - 2):
                tri[w[i:i + 3]] += cnt
    tot_tri = sum(tri.values())
    floor = math.log(0.5 / tot_tri)
    tri_lp = {k: math.log(v / tot_tri) for k, v in tri.items()}

    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if s and not s.startswith('#'):
            a, b = s.split('\t')[:2]
            key[a] = b
    key['i'] = 'g'; key['r'] = 'f'; key['l'] = 'h'

    signs = sorted(key.keys())
    vals = [key[s] for s in signs]

    def score_map(mp):
        sc = 0.0
        for line in SERIES:
            pt = ''.join(mp[c] for c in line)
            for i in range(len(pt) - 2):
                sc += tri_lp.get(pt[i:i + 3], floor)
        return sc

    real_sc = score_map(key)
    rng = random.Random(5571)
    nulls = []
    pvals = list(vals)
    for _ in range(5000):
        rng.shuffle(pvals)
        nulls.append(score_map(dict(zip(signs, pvals))))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) or 1e-9
    mx = max(nulls)
    z = (real_sc - mu) / sd
    exc = sum(1 for v in nulls if v >= real_sc)
    print(f"figaro1880sep19 (Cat 5571): real={real_sc:.2f} vs null={mu:.2f}±{sd:.2f} (max={mx:.2f}), z={z:.2f}, exceedances={exc}/5000")
    assert exc == 0 and z > 4.5


if __name__ == '__main__':
    main()
