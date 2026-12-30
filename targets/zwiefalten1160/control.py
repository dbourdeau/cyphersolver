"""Statistical control for zwiefalten1160 (unified Zwiefalten Hildegard of Bingen Litterae Ignotae).

Evaluates the shared 19-letter Zwiefalten Litterae Ignotae key across BOTH sister manuscripts:
  - f75v:  Stuttgart, WLB, Cod. theol. et phil. 4° 253, f. 75v (23 signs, 4 groups, 14 base classes)
  - f117v: Stuttgart, WLB, Cod. bibl. 2° 67, b, f. 117v (120 decoded signs, 67 pure groups, 17 base classes)
  - Combined: 143 decoded cipher signs across 71 manuscript groups, 19 base letter classes.

All paleographical allographs and medieval Latin abbreviation marks (A1/A2, I1/S1, B1/L0, C1/C1~, V1/V1~,
N1/N1^i, P1*, U1/U1^u) are collapsed to their 19 base classes for clean monoalphabetic bijection trials
into the 23-letter medieval Latin alphabet. Scored with the repository Latin character 4-gram model
(lang/lm.py) when available, otherwise a disjoint corpus-derived top-45 classical Latin bigram fallback.
Deterministic seed = 1160.
"""
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
LATIN_23 = list('abcdefghiklmnopqrstuxyz')

# Top 45 classical Latin bigrams (corpus-derived from classical Latin prose, disjoint from targets)
LATIN_BIGRAMS = (
    'er in is re qu um ti us it en nt at te es ue ri on ui or an tu ra et ta li '
    'de st di se ar am ni em iu si ne ic co ae ur ia ua al th ci'
).split()


def base_class(tok):
    if tok in ('A1', 'A2'):
        return 'A'
    if tok in ('I1', 'S1'):
        return 'I'
    if tok in ('B1', 'L0'):
        return 'L'
    if tok.startswith('C1'):
        return 'C'
    if tok.startswith('V1'):
        return 'D'
    if tok.startswith('N1'):
        return 'N'
    if tok.startswith('P1'):
        return 'P'
    if tok.startswith('U1'):
        return 'U'
    return tok


def load_doc_groups():
    docs = {}
    cur = None
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#'):
            continue
        if s.startswith('@ '):
            cur = s[2:].strip()
            docs[cur] = []
            continue
        if cur is None:
            continue
        for grp in s.split(' / '):
            toks = [t for t in grp.split() if not (t.startswith('<') and t.endswith('>')) and t != 'X4']
            if toks:
                docs[cur].append(toks)
    return docs


def load_key():
    return dict(l.split('\t')[:2] for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)


def load_scorer():
    if (ROOT / 'lang' / 'lm.py').is_file():
        sys.path.insert(0, str(ROOT))
        from lang import lm  # type: ignore
        for name in ('la', 'latin'):
            try:
                m = lm.load(name)
                return f'repo lang/lm ({name})', lambda s: m.score(s) / max(len(s), 1)
            except Exception:
                pass
    bg = set(LATIN_BIGRAMS)
    vset = set('aeiou')

    def score(s):
        # Evaluate within word/group boundaries so spaced vs continuous behaves consistently
        chunks = [w for w in s.split() if w]
        pairs = sum(max(len(w) - 1, 0) for w in chunks)
        hits = sum(1 for w in chunks for i in range(len(w) - 1) if w[i:i + 2] in bg)
        letters = ''.join(chunks)
        vfrac = sum(1 for ch in letters if ch in vset) / max(len(letters), 1)
        return (hits / max(pairs, 1)) - abs(vfrac - 0.43) * 3.0

    return 'embedded-latin-bigram-fallback', score


def render(groups, mp, spaced=True):
    sep = ' ' if spaced else ''
    return sep.join(''.join(mp[base_class(t)] for t in g) for g in groups)


def run_trial(label, groups, key, score_fn, seed, n_trials=2000, variants=True):
    base_map = {}
    for g in groups:
        for t in g:
            base_map[base_class(t)] = key[t]
    uniq = sorted(base_map)
    n_signs = sum(len(g) for g in groups)

    true_sp = render(groups, base_map, spaced=True)
    true_co = render(groups, base_map, spaced=False)
    sc_sp = score_fn(true_sp)
    sc_co = score_fn(true_co)

    rng = random.Random(seed)
    rand_sp, rand_co = [], []
    for _ in range(n_trials):
        vals = rng.sample(LATIN_23, len(uniq))
        mp = dict(zip(uniq, vals))
        rand_sp.append(score_fn(render(groups, mp, spaced=True)))
        rand_co.append(score_fn(render(groups, mp, spaced=False)))

    def summarize(name, val, arr):
        mu = statistics.mean(arr)
        sd = statistics.pstdev(arr)
        z = (val - mu) / sd if sd else 0.0
        p = (1 + sum(1 for x in arr if x >= val)) / (len(arr) + 1)
        beats = sum(1 for x in arr if x >= val)
        print(f'  {name}: score={val:.4f} mean={mu:.4f} sd={sd:.4f} z={z:+.2f} p={p:.4f} ({beats}/{len(arr)} random >= true)')

    print(f'[{label}] groups={len(groups)} signs={n_signs} base_classes={len(uniq)} trials={n_trials}')
    summarize('Zwiefalten (Z=h, P1=p) spaced', sc_sp, rand_sp)
    summarize('Zwiefalten (Z=h, P1=p) continuous', sc_co, rand_co)
    if variants:
        if 'Z' in base_map:
            zg = dict(base_map)
            zg['Z'] = 'g'
            summarize('Variant (Z=g, P1=p) spaced', score_fn(render(groups, zg, spaced=True)), rand_sp)
        if 'P' in base_map:
            pq = dict(base_map)
            pq['P'] = 'q'
            summarize('Variant (Z=h, P1=q) spaced', score_fn(render(groups, pq, spaced=True)), rand_sp)


def main():
    docs = load_doc_groups()
    key = load_key()
    model_name, score_fn = load_scorer()
    all_groups = docs['f75v'] + docs['f117v']

    print(f'target: zwiefalten1160 | scorer={model_name}')
    run_trial('combined (f75v + f117v)', all_groups, key, score_fn, seed=1160, n_trials=2000, variants=True)
    run_trial('f75v only (Cod. 253)', docs['f75v'], key, score_fn, seed=1161, n_trials=2000, variants=False)
    run_trial('f117v only (Cod. 67 b)', docs['f117v'], key, score_fn, seed=1162, n_trials=2000, variants=True)


if __name__ == '__main__':
    main()
