"""Statistical control for egloff1519 (München, BSB, Cgm 4200, f. 23r, Jacob Egloff calligraphic cipher).

Evaluates the 16-letter mapping attested in the 6-word, 30-sign German motto and signature
against 2,000 random 16-letter monoalphabetic bijections into the 23-letter German chart alphabet
(a..z excluding j, x, y; deterministic seed = 1519).
Scored with repository lang/lm.py (de-1500s / de) when available, otherwise a disjoint German bigram fallback.
"""
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CHART_23 = list('abcdefghiklmnopqrstuvwz')

# Top 45 standard German bigrams (corpus-derived, disjoint from target)
GERMAN_BIGRAMS = (
    'en er ch de ei te in nd ie ge st ne be es un re an he au di si sc ni da '
    'se zu it li is ar ri em al me us ng on ra or ta la so ti ur we'
).split()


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
        for name in ('de-1500s', 'de'):
            try:
                m = lm.load(name)
                return f'repo lang/lm ({name})', lambda s: m.score(s) / max(len(s), 1)
            except Exception:
                pass
    bg = set(GERMAN_BIGRAMS)
    vset = set('aeiou')

    def score(s):
        chunks = [w for w in s.split() if w]
        pairs = sum(max(len(w) - 1, 0) for w in chunks)
        hits = sum(1 for w in chunks for i in range(len(w) - 1) if w[i:i + 2] in bg)
        letters = ''.join(chunks)
        vfrac = sum(1 for ch in letters if ch in vset) / max(len(letters), 1)
        return (hits / max(pairs, 1)) - abs(vfrac - 0.38) * 3.0

    return 'embedded-german-bigram-fallback', score


def render(words, mp, spaced=True):
    sep = ' ' if spaced else ''
    return sep.join(''.join(mp[t] for t in w) for w in words)


def main():
    words = load_words()
    key = load_key()
    model_name, score_fn = load_scorer()
    base_map = {t: key[t] for w in words for t in w}
    uniq = sorted(base_map)
    n_signs = sum(len(w) for w in words)

    true_sp = render(words, base_map, spaced=True)
    true_co = render(words, base_map, spaced=False)
    sc_sp = score_fn(true_sp)
    sc_co = score_fn(true_co)

    rng = random.Random(1519)
    rand_sp, rand_co = [], []
    for _ in range(2000):
        mp = dict(zip(uniq, rng.sample(CHART_23, len(uniq))))
        rand_sp.append(score_fn(render(words, mp, spaced=True)))
        rand_co.append(score_fn(render(words, mp, spaced=False)))

    print(f'target: egloff1519 | scorer={model_name} | words={len(words)} signs={n_signs} classes={len(uniq)} trials=2000')
    for lbl, val, arr in [('spaced', sc_sp, rand_sp), ('continuous', sc_co, rand_co)]:
        mu = statistics.mean(arr)
        sd = statistics.pstdev(arr)
        z = (val - mu) / sd if sd else 0.0
        beats = sum(1 for x in arr if x >= val)
        p = (1 + beats) / (len(arr) + 1)
        print(f'  {lbl:10s}: score={val:.4f} mean={mu:.4f} sd={sd:.4f} z={z:+.2f} p={p:.4f} ({beats}/2000 random >= true)')


if __name__ == '__main__':
    main()
