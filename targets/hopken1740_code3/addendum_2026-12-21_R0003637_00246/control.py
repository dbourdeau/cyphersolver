"""Shuffled-key control test (1,000 trials) scored with Swedish character trigrams (lang/lexicons/sv.json.gz)."""
import gzip, json, math, pathlib, random, re, collections

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent
KEY_FILE = HERE.parent / 'key.tsv'
LEX_FILE = REPO / 'lang/lexicons/sv.json.gz'

def load_trigram_model():
    raw = json.loads(gzip.open(LEX_FILE, 'rt', encoding='utf-8').read())
    words = raw if isinstance(raw, list) else (raw.get('words') or list(raw.keys()))
    counts = collections.Counter()
    total = 0
    for w in words:
        s = re.sub(r'[^a-zåäö]', '', str(w).lower())
        s = s.replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
        if len(s) < 3:
            continue
        for i in range(len(s) - 2):
            counts[s[i:i+3]] += 1
            total += 1
    vocab = 26 ** 3
    return counts, total, vocab

def score_text(text, counts, total, vocab):
    s = re.sub(r'[^a-z]', '', text.lower())
    if len(s) < 3:
        return -15.0
    ll = 0.0
    n = len(s) - 2
    denom = total + 0.5 * vocab
    for i in range(n):
        c = counts.get(s[i:i+3], 0)
        ll += math.log((c + 0.5) / denom)
    return ll / n

def main():
    key = {}
    for line in KEY_FILE.read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        parts = line.split('\t')
        if len(parts) >= 2 and re.match(r'^\d{4}$', parts[0]):
            key[parts[0]] = parts[1]

    groups = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('#') or not line.strip():
            continue
        body = line.split(':', 1)[1] if ':' in line else line
        groups.extend(re.findall(r'\b\d{4}\b', body))

    counts, total, vocab = load_trigram_model()
    real_txt = ''.join(key.get(g, '') for g in groups)
    real_score = score_text(real_txt, counts, total, vocab)

    keys_list = list(key.keys())
    vals_list = list(key.values())
    rng = random.Random(20261221)
    null_scores = []
    exceeded = 0
    trials = 1000
    for _ in range(trials):
        shuf = vals_list[:]
        rng.shuffle(shuf)
        smap = dict(zip(keys_list, shuf))
        t = ''.join(smap.get(g, '') for g in groups)
        sc = score_text(t, counts, total, vocab)
        null_scores.append(sc)
        if sc >= real_score:
            exceeded += 1

    mean = sum(null_scores) / trials
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / trials)
    z = (real_score - mean) / sd if sd > 0 else 0.0
    res = {
        'groups': len(groups),
        'trials': trials,
        'real_score': round(real_score, 4),
        'null_mean': round(mean, 4),
        'null_sd': round(sd, 4),
        'z_score': round(z, 2),
        'exceeded': exceeded,
        'p_upper': f'< {1/trials:.4f}' if exceeded == 0 else f'{exceeded/trials:.4f}',
    }
    (HERE / 'control_results.json').write_text(json.dumps(res, indent=2) + '\n', encoding='utf-8')
    print(HERE.name, res)

if __name__ == '__main__':
    main()
