"""Statistical control for mainz1330 (Mainz, Wissenschaftliche Stadtbibliothek, Hs I 280, f. 51vb).

Evaluates the medieval next-consonant vowel rule (b->a, f->e, k->i, p->o, x->u) on the 80 cipher letters
against:
  1. All 5! = 120 permutations assigning {b, f, k, p, x} to {a, e, i, o, u}.
  2. 1,000 random 5-symbol vowel-shift rules chosen uniformly from the 18 distinct letters present in the text.

Uses the repository Latin character 4-gram model (lang/lm.py) when available, otherwise an embedded
classical/medieval Latin character bigram model. Deterministic seed = 1330.
"""
import itertools
import math
import pathlib
import random
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

VOWELS = ('a', 'e', 'i', 'o', 'u')
TRUE_CIPHER_VOWELS = ('b', 'f', 'k', 'p', 'x')

# Top 45 classical Latin bigrams (corpus-derived, disjoint from target; fallback outside repo checkout)
LATIN_BIGRAMS = (
    'er in is re qu um ti us it en nt at te es ue ri on ui or an tu ra et ta li '
    'de st di se ar am ni em iu si ne ic co ae ur ia ua al th ci'
).split()


def load_cipher_letters():
    lines = [
        l.strip() for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
        if l.strip() and not l.strip().startswith(('#', '@'))
    ]
    return ''.join(ch.lower() for ch in ' '.join(lines) if ch.isalpha())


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
    # Fallback: Latin vowel-consonant transition + common bigram log-score
    bg = set(LATIN_BIGRAMS)
    vset = set(VOWELS)

    def score(s):
        if len(s) < 2:
            return -10.0
        hits = sum(1 for i in range(len(s) - 1) if s[i:i + 2] in bg)
        vfrac = sum(1 for c in s if c in vset) / len(s)
        # Latin prose vowel fraction is ~0.43
        vpen = -abs(vfrac - 0.43) * 4.0
        return (hits / (len(s) - 1)) + vpen

    return 'embedded-latin-bigram-fallback', score


def apply_rule(ct, c_vowels):
    mp = dict(zip(c_vowels, VOWELS))
    return ''.join(mp.get(c, c) for c in ct)


def main():
    ct = load_cipher_letters()
    model_name, score_fn = load_scorer()
    # Evaluate true key (note: ambiguous consonants b/f/k/p/x map to vowels in mechanical output)
    true_pt = apply_rule(ct, TRUE_CIPHER_VOWELS)
    true_sc = score_fn(true_pt)

    # 1. Exhaustive 5! = 120 permutations of {b, f, k, p, x} -> {a, e, i, o, u}
    perm_scores = [score_fn(apply_rule(ct, p)) for p in itertools.permutations(TRUE_CIPHER_VOWELS)]
    rank_120 = 1 + sum(1 for sc in perm_scores if sc > true_sc)
    mu_120 = statistics.mean(perm_scores)
    sd_120 = statistics.pstdev(perm_scores)
    z_120 = (true_sc - mu_120) / sd_120 if sd_120 else 0.0

    # 2. 1,000 random 5-letter subsets from alphabet of ciphertext
    rng = random.Random(1330)
    alpha = sorted(set(ct))
    rand_scores = []
    for _ in range(1000):
        cand = tuple(rng.sample(alpha, 5))
        rand_scores.append(score_fn(apply_rule(ct, cand)))
    mu_r = statistics.mean(rand_scores)
    sd_r = statistics.pstdev(rand_scores)
    z_r = (true_sc - mu_r) / sd_r if sd_r else 0.0
    p_r = (1 + sum(1 for sc in rand_scores if sc >= true_sc)) / (len(rand_scores) + 1)

    print(f'target: mainz1330 | letters={len(ct)} distinct={len(alpha)} | scorer={model_name}')
    print(f'true key (b=a,f=e,k=i,p=o,x=u): score={true_sc:.4f}')
    print(f'120 vowel-slot permutations: rank={rank_120}/120 mean={mu_120:.4f} sd={sd_120:.4f} z={z_120:.2f}')
    print(f'1000 random 5-letter keys:   mean={mu_r:.4f} sd={sd_r:.4f} z={z_r:.2f} p={p_r:.4f}')


if __name__ == '__main__':
    main()
