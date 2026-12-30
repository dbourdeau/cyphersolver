"""Statistical control for basel1365 (Basel, UB, F II 25, f. 121r, Otto von Passau Alphabetum Kaldeorum).

Collapses capital O_BAR and minuscule O to one base class (14 distinct base letter classes across 34 signs)
and compares the recovered Alphabetum Kaldeorum mapping against 2,000 random 14-letter monoalphabetic
bijections into the 23-letter medieval Latin alphabet (deterministic seed = 1365).
Scored with repository lang/lm.py (la) when available, otherwise a disjoint classical Latin bigram fallback.
"""
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
LATIN_23 = list('abcdefghiklmnopqrstuxyz')

# Top 45 classical Latin bigrams (corpus-derived, disjoint from target)
LATIN_BIGRAMS = (
    'er in is re qu um ti us it en nt at te es ue ri on ui or an tu ra et ta li '
    'de st di se ar am ni em iu si ne ic co ae ur ia ua al th ci'
).split()


def base_class(tok):
    return 'O' if tok == 'O_BAR' else tok


def load_words():
    words = []
    for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = line.strip()
        if not s or s.startswith('#') or s.startswith('@'):
            continue
        for grp in s.split(' / '):
            toks = grp.split()
            if toks:
                words.append(toks)
    return words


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
        chunks = [w for w in s.split() if w]
        pairs = sum(max(len(w) - 1, 0) for w in chunks)
        hits = sum(1 for w in chunks for i in range(len(w) - 1) if w[i:i + 2] in bg)
        letters = ''.join(chunks)
        vfrac = sum(1 for ch in letters if ch in vset) / max(len(letters), 1)
        return (hits / max(pairs, 1)) - abs(vfrac - 0.43) * 3.0

    return 'embedded-latin-bigram-fallback', score


def render(words, mp, spaced=True):
    sep = ' ' if spaced else ''
    return sep.join(''.join(mp[base_class(t)] for t in w) for w in words)


def main():
    words = load_words()
    key = load_key()
    model_name, score_fn = load_scorer()
    base_map = {base_class(t): key[t] for w in words for t in w}
    uniq = sorted(base_map)
    n_signs = sum(len(w) for w in words)

    true_sp = render(words, base_map, spaced=True)
    true_co = render(words, base_map, spaced=False)
    sc_sp = score_fn(true_sp)
    sc_co = score_fn(true_co)

    rng = random.Random(1365)
    rand_sp, rand_co = [], []
    for _ in range(2000):
        mp = dict(zip(uniq, rng.sample(LATIN_23, len(uniq))))
        rand_sp.append(score_fn(render(words, mp, spaced=True)))
        rand_co.append(score_fn(render(words, mp, spaced=False)))

    print(f'target: basel1365 | scorer={model_name} | words={len(words)} signs={n_signs} classes={len(uniq)} trials=2000')
    for lbl, val, arr in [('spaced', sc_sp, rand_sp), ('continuous', sc_co, rand_co)]:
        mu = statistics.mean(arr)
        sd = statistics.pstdev(arr)
        z = (val - mu) / sd if sd else 0.0
        beats = sum(1 for x in arr if x >= val)
        p = (1 + beats) / (len(arr) + 1)
        print(f'  {lbl:10s}: score={val:.4f} mean={mu:.4f} sd={sd:.4f} z={z:+.2f} p={p:.4f} ({beats}/2000 random >= true)')


if __name__ == '__main__':
    main()
