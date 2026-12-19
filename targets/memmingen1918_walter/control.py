"""5,000-trial non-circular random digit-permutation control for memmingen1918_walter (cat 5457, HCPortal 926).

Tests the 10-digit substitution key (0=s, 1=a, 2=e, 3=i, 4=o, 5=u, 6=l, 7=m, 8=n, 9=r)
against 5,000 uniform random permutations of the 10 plaintext targets {a,e,i,o,u,l,m,n,r,s}
scored on German lexicon (lang/lexicons/de.json.gz) word-hit count and log-frequency sum.
Kurrent consonants are held identically fixed across both the true key and every null trial
(with f=ch fixed so the test isolates the statistical power of the 10-digit key).
"""
import gzip
import json
import math
from pathlib import Path
import random
import re

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent.parent
LEX_PATH = REPO / 'lang' / 'lexicons' / 'de.json.gz'

TRUE_DIGITS = {
    '0': 's', '1': 'a', '2': 'e', '3': 'i', '4': 'o',
    '5': 'u', '6': 'l', '7': 'm', '8': 'n', '9': 'r',
}
DIGITS = sorted(TRUE_DIGITS.keys())
TARGETS = [TRUE_DIGITS[d] for d in DIGITS]


def load_tokens():
    toks = []
    for raw in (ROOT / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if not s or s.startswith('#'):
            continue
        for tok in s.split():
            toks.append(re.sub(r'[.,!?;:]+$', '', tok))
    return toks


def decode(tokens, dmap):
    out = []
    for tok in tokens:
        buf = []
        for ch in tok:
            if ch in dmap:
                buf.append(dmap[ch])
            elif ch == 'f':
                buf.append('ch')
            else:
                buf.append(ch.lower())
        out.append(''.join(buf))
    return out


def score(words, lex):
    hits = 0
    lfreq = 0.0
    for w in words:
        c = lex.get(w, 0)
        if c > 0:
            hits += 1
            lfreq += math.log1p(c)
    return hits, lfreq


def main():
    with gzip.open(LEX_PATH, 'rt', encoding='utf-8') as f:
        lex = json.load(f)
    tokens = load_tokens()
    true_words = decode(tokens, TRUE_DIGITS)
    true_hits, true_lfreq = score(true_words, lex)

    rng = random.Random(20261219)
    n_trials = 5000
    exceed_hits = 0
    exceed_lfreq = 0
    max_null_hits = 0
    max_null_lfreq = 0.0
    sum_null_hits = 0.0
    sum_null_lfreq = 0.0

    for _ in range(n_trials):
        perm = TARGETS[:]
        rng.shuffle(perm)
        dmap = dict(zip(DIGITS, perm))
        w = decode(tokens, dmap)
        h, lf = score(w, lex)
        sum_null_hits += h
        sum_null_lfreq += lf
        if h > max_null_hits:
            max_null_hits = h
        if lf > max_null_lfreq:
            max_null_lfreq = lf
        if h >= true_hits:
            exceed_hits += 1
        if lf >= true_lfreq:
            exceed_lfreq += 1

    print(f'lexicon: {LEX_PATH.name} ({len(lex)} words)')
    print(f'tokens: {len(tokens)}')
    print(f'true key: word_hits={true_hits}/{len(tokens)}, log_freq={true_lfreq:.2f}')
    print(f'null ({n_trials} random 10-digit permutations):')
    print(f'  word_hits: mean={sum_null_hits/n_trials:.2f}, max={max_null_hits}, exceedances(>={true_hits})={exceed_hits}/{n_trials}')
    print(f'  log_freq:  mean={sum_null_lfreq/n_trials:.2f}, max={max_null_lfreq:.2f}, exceedances(>={true_lfreq:.2f})={exceed_lfreq}/{n_trials}')
    verdict = 'pass' if (exceed_hits == 0 and exceed_lfreq == 0) else 'fail'
    print(f'verdict: {verdict}')
    return 0 if verdict == 'pass' else 1


if __name__ == '__main__':
    raise SystemExit(main())
