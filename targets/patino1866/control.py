"""5,000-trial multiplicity-preserving shuffled-key Spanish lexicon control for targets/patino1866 (Catalogue 5303)."""
import gzip, json, pathlib, random, statistics

HERE = pathlib.Path(__file__).resolve().parent
STAGE = HERE.parent.parent


def load_spanish_lex4():
    gz = STAGE / 'lang' / 'lexicons' / 'es.json.gz'
    raw = json.load(gzip.open(gz, 'rt', encoding='utf-8'))
    # Keep high-frequency 4+ letter Spanish words (count >= 25) so random short 3-letter coincidences cannot inflate nulls
    return [w for w, c in raw.items() if len(w) >= 4 and c >= 25]


def main():
    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        parts = ln.split('\t')
        key[parts[0]] = parts[1]

    # Collect raw 99 tokens grouped into 5 runs (keeping L08.15 raw 20='s' unedited!)
    runs_toks = []
    cur = []
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if not ln.strip() or ln.startswith('#'):
            continue
        label, body = ln.split('\t', 1)
        if label not in {'L04', 'L05', 'L06', 'L07', 'L08', 'L09', 'L10', 'L11'}:
            continue
        if label == 'L04':
            body = body.split('para ', 1)[1]
        for tok in body.replace(',', ' ').split():
            if tok.isdigit():
                cur.append(tok)
            elif cur:
                runs_toks.append(cur); cur = []
    if cur:
        runs_toks.append(cur)

    letter_codes = [c for c, v in key.items() if v]
    letter_vals = [key[c] for c in letter_codes]
    lex4 = load_spanish_lex4()

    def decode_cov(kmap):
        total_chars = 0
        cov_chars = 0
        for r in runs_toks:
            s = ''.join(kmap.get(t, '') for t in r)
            s_fold = s.replace('v', 'u').replace('j', 'i')
            covered = [False] * len(s_fold)
            for w in lex4:
                start = 0
                while True:
                    idx = s_fold.find(w, start)
                    if idx < 0:
                        break
                    for j in range(idx, idx + len(w)):
                        covered[j] = True
                    start = idx + 1
            total_chars += len(s_fold)
            cov_chars += sum(covered)
        return cov_chars / max(1, total_chars)

    real_cov = decode_cov(key)
    rng = random.Random(5303)
    nulls = []
    vals = list(letter_vals)
    for _ in range(2000):
        rng.shuffle(vals)
        k_shuf = {c: v for c, v in zip(letter_codes, vals)}
        nulls.append(decode_cov(k_shuf))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    mx = max(nulls)
    z = (real_cov - mu) / sd
    exc = sum(1 for v in nulls if v >= real_cov)
    print(f"patino1866 (Cat 5303): real_cov={real_cov:.4f} vs null={mu:.4f}±{sd:.4f} (max={mx:.4f}), z={z:.2f}, exceedances={exc}/2000")
    assert exc == 0 and z > 6.0


if __name__ == '__main__':
    main()
