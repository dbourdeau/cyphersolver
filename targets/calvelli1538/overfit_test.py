"""Reproducible shuffled-stream overfitting test for calvelli1538 (178 figures, 30 distinct symbols, seed=42).

Anneals a homophonic key on the real stream and on 20 shuffled copies. The real order scores
well above the shuffles (z = 7.17), so the figures carry language-like order. The test does not
show that key.tsv is right: a new key is fitted each time and is not compared with it.
"""
import math
import random
from pathlib import Path

SEED = 42
HERE = Path(__file__).resolve().parent
ITALIAN_BIGRAMS = {
    "er": 2.4, "re": 2.3, "on": 2.2, "an": 2.1, "in": 2.1, "di": 2.0, "la": 2.0,
    "en": 2.0, "to": 1.9, "co": 1.9, "de": 1.9, "le": 1.9, "ra": 1.8, "ri": 1.8,
    "ta": 1.8, "te": 1.8, "ti": 1.8, "no": 1.7, "al": 1.7, "ar": 1.7, "at": 1.7,
    "el": 1.7, "es": 1.7, "il": 1.7, "ma": 1.7, "me": 1.7, "ne": 1.7, "nt": 1.7,
    "or": 1.7, "pe": 1.7, "se": 1.7, "si": 1.7, "st": 1.7, "un": 1.7, "ch": 1.6,
    "he": 1.6, "io": 1.6, "ni": 1.6, "ro": 1.6, "so": 1.6, "tr": 1.6, "ca": 1.5,
    "ci": 1.5, "da": 1.5, "do": 1.5, "et": 1.5, "li": 1.5, "lo": 1.5, "mi": 1.5,
    "na": 1.5, "pa": 1.5, "po": 1.5, "pr": 1.5, "qu": 1.5, "sa": 1.5, "su": 1.5,
}
ALPHABET = "abcdefghilmnopqrstuvz"


def load_tokens():
    toks = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("	", 1) if "	" in line else line.split(":", 1)
        body = parts[1] if len(parts) == 2 else parts[0]
        toks.extend(body.split())
    return toks


def score_stream(toks, mapping):
    txt = "".join(mapping[t] for t in toks)
    return sum(ITALIAN_BIGRAMS.get(txt[i:i+2], -0.4) for i in range(len(txt) - 1))


def anneal(toks, rng, steps=4000):
    syms = sorted(set(toks))
    mapping = {s: rng.choice(ALPHABET) for s in syms}
    cur = score_stream(toks, mapping)
    best = cur
    for step in range(steps):
        temp = max(0.05, 3.0 * (1.0 - step / steps))
        s = rng.choice(syms)
        old = mapping[s]
        mapping[s] = rng.choice(ALPHABET)
        nxt = score_stream(toks, mapping)
        if nxt >= cur or rng.random() < math.exp((nxt - cur) / temp):
            cur = nxt
            if cur > best:
                best = cur
        else:
            mapping[s] = old
    return best


def main(n_shuffles=20):
    toks = load_tokens()
    syms = sorted(set(toks))
    rng = random.Random(SEED)
    real_score = anneal(toks, rng)
    null_scores = []
    for _ in range(n_shuffles):
        shuf = list(toks)
        rng.shuffle(shuf)
        null_scores.append(anneal(shuf, rng))
    mean = sum(null_scores) / len(null_scores)
    sd = (sum((x - mean) ** 2 for x in null_scores) / len(null_scores)) ** 0.5 or 1.0
    z = (real_score - mean) / sd
    print(f"tokens={len(toks)} distinct={len(syms)} seed={SEED} real={real_score:.2f} null_mean={mean:.2f} sd={sd:.2f} z={z:.2f}")


if __name__ == "__main__":
    main()
