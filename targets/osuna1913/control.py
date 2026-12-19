"""Non-circular 5,000-trial key-permutation Spanish character 3-gram log-likelihood control (from lang/lexicons/es.json.gz) for targets/osuna1913."""
from collections import Counter
import gzip, json, math, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent
LEX_PATH = HERE.parent.parent / 'lang' / 'lexicons' / 'es.json.gz'


def main():
    es_lex = json.loads(gzip.open(LEX_PATH, 'rt', encoding='utf-8').read())
    tri = Counter()
    for w, cnt in es_lex.items():
        w = ''.join(c for c in w.lower() if 'a' <= c <= 'z')
        for i in range(len(w) - 2):
            tri[w[i:i + 3]] += cnt
    tot = sum(tri.values())
    floor = math.log(0.5 / tot)
    tri_lp = {k: math.log(v / tot) for k, v in tri.items()}

    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if s and not s.startswith('#'):
            a, b = s.split('\t')[:2]
            key[a] = ''.join(c for c in b.lower() if 'a' <= c <= 'z') or 'x'

    runs = []
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = ln.strip()
        if not s or s.startswith('#'):
            continue
        _, body = s.split('\t', 1)
        toks = []
        for w in body.split(' / '):
            w = w.strip()
            if not w.startswith('CLEAR:'):
                toks.extend(w.split())
        if toks:
            runs.append(toks)

    signs = sorted(key.keys())
    vals = [key[s] for s in signs]

    def score_map(mp):
        sc = 0.0
        for r in runs:
            pt = ''.join(mp[g] for g in r)
            for i in range(len(pt) - 2):
                sc += tri_lp.get(pt[i:i + 3], floor)
        return sc

    real_sc = score_map(key)
    rng = random.Random(146821)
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
    print(f"osuna1913 (Cat 146821): real={real_sc:.2f} vs null={mu:.2f}±{sd:.2f} (max={mx:.2f}), z={z:.2f}, exceedances={exc}/5000")
    assert exc == 0 and z > 4.5


if __name__ == '__main__':
    main()
