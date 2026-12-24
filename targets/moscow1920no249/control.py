"""5,000-trial non-circular random column-permutation lexicon control for targets/moscow1920no249 (Catalogue 11183)."""
import json, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent


def decrypt(ciphertext, order):
    w = len(order)
    grid = [''] * len(ciphertext)
    off = 0
    for col in order:
        sz = len(grid[col::w])
        grid[col::w] = ciphertext[off:off + sz]
        off += sz
    return ''.join(grid)


def main():
    key = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
    ct = ''.join(t for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines()
                 for t in ln.partition('#')[0].split())
    order = key['order']
    vocab = ['admiralteistvu', 'bolgarii', 'byli', 'bylo', 'bytq', 'centrov', 'chem', 'chetverg', 'chtoby', 'dekabria', 'delegat', 'delo', 'desiat', 'dolgoty', 'drugih', 'dvuh', 'etogo', 'gosudarstva', 'gradusov', 'grecii', 'internirovannymi', 'iskliuchitelqno', 'kogda', 'kotorom', 'ministrov', 'minut', 'minuty', 'mira', 'mirnoi', 'mogli', 'mojet', 'nado', 'nahodiatsia', 'narva', 'nemedlenno', 'neobhodimo', 'noiabria', 'obezpechitq', 'osobenno', 'otnoshenii', 'otpravke', 'otpravleny', 'parohod', 'peredany', 'pervoi', 'petrograd', 'piat', 'podano', 'poetomu', 'polojenii', 'poluchali', 'poluchili', 'posle', 'posledstvii', 'posylku', 'povtorite', 'predlojenie', 'prihoditsia', 'prisutstvoval', 'prodoljenie', 'rabote', 'radio', 'rossiei', 'rumynii', 'sanitar', 'saratov', 'sebia', 'severnoi', 'shiroty', 'skajete', 'sleduet', 'soobscite', 'soobscitq', 'soveta', 'sovnarhoz', 'specialistami', 'stop', 'telegrafnyi', 'torgovyh', 'tvorcheskoi', 'uverena', 'voiti', 'vostochnoi', 'vozobnovlenii', 'vyiasnitq', 'zasedanii']

    def cov(pt):
        covered = [False] * len(pt)
        for w in vocab:
            start = 0
            while True:
                idx = pt.find(w, start)
                if idx < 0:
                    break
                for k in range(idx, idx + len(w)):
                    covered[k] = True
                start = idx + 1
        return sum(covered)

    real_pt = decrypt(ct, order)
    real_c = cov(real_pt)
    rng = random.Random(11183)
    nulls = []
    perm = list(order)
    for _ in range(5000):
        rng.shuffle(perm)
        nulls.append(cov(decrypt(ct, perm)))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls) or 1e-9
    mx = max(nulls)
    z = (real_c - mu) / sd
    exc = sum(1 for x in nulls if x >= real_c)
    print(f"moscow1920no249 (Cat 11183): real={real_c} chars vs null={mu:.4f}±{sd:.4f} (max={mx}), z={z:.2f}, exceedances={exc}/5000")
    assert exc == 0 and z > 6.0


if __name__ == '__main__':
    main()
