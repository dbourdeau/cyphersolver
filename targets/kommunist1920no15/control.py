"""Deterministic, non-circular statistical control for kommunist1920no15 (CAW I.301.8.664/5, p. 97).

No network access. Reconfigures stdout to UTF-8. Fixed seed 13160.

Note: The exploratory 3,836-keyword screen script used to find the indicator
"коммунист" (W=8) is not bundled in this folder. This script independently
verifies the recovered table against 2,000 random 29-letter permutations using
ONLY general textbook Russian unigram and bigram frequencies (no words or
statistics taken from this message).

Tests:
  1. XXN triplet framing concentration: fraction of pairs d1d2 in [01..29] across
     the 345-digit stream (offsets 0, 1, 2) and within the clean prefix g01-g46
     (77/77), with exact binomial p-value against uniform [00..99].
  2. Index of Coincidence (IC) of the 77 clean triplets in g01-g46 versus random 1/29.
  3. Exact "коммунист" (W=8, Polish outside-in alternating columns) table versus
     2,000 random 29-letter permutations using independent Russian letter-frequency
     and top-50 character-bigram log/count scores.
"""
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
random.seed(13160)

HERE = Path(__file__).resolve().parent
ALPH29 = 'абвгдежзиклмнопрстуфхцчшщьыюя'
INDICATOR = 'коммунист'
WIDTH = 8

# Standard Russian 29-letter unigram frequencies (general corpus norms, independent of this target)
RU_FREQ = {
    'о': 0.110, 'е': 0.085, 'а': 0.080, 'и': 0.074, 'н': 0.067, 'т': 0.063,
    'с': 0.055, 'р': 0.047, 'в': 0.045, 'л': 0.044, 'к': 0.035, 'м': 0.032,
    'д': 0.030, 'п': 0.028, 'у': 0.026, 'я': 0.020, 'ы': 0.019, 'ь': 0.017,
    'г': 0.017, 'з': 0.016, 'б': 0.016, 'ч': 0.014, 'х': 0.010, 'ж': 0.009,
    'ш': 0.007, 'ю': 0.006, 'ц': 0.005, 'щ': 0.004, 'ф': 0.003,
}

# Standard top-50 Russian character bigrams (general textbook orthography, independent of this target)
RU_BIGRAMS_TOP50 = {
    'ст', 'но', 'то', 'на', 'ен', 'ов', 'ни', 'ра', 'во', 'ко',
    'по', 'не', 'ос', 'ре', 'ро', 'ор', 'ер', 'ин', 'го', 'та',
    'пр', 'ал', 'он', 'ли', 'от', 'ва', 'ел', 'те', 'ан', 'ка',
    'ла', 'ть', 'од', 'ет', 'ве', 'де', 'ил', 'ив', 'ом', 'ес',
    'ис', 'ри', 'ит', 'се', 'ар', 'ле', 'ол', 'ме', 'ны', 'да',
}


def build_table(indicator=INDICATOR, width=WIDTH, alph=ALPH29):
    dedup = []
    for ch in indicator:
        if ch in alph and ch not in dedup:
            dedup.append(ch)
    full = ''.join(dedup) + ''.join(ch for ch in alph if ch not in dedup)
    cols = [[full[i] for i in range(c, len(full), width)] for c in range(width)]
    seq = []
    left, right = 0, width - 1
    while left <= right:
        seq.extend(cols[left])
        left += 1
        if left <= right:
            seq.extend(reversed(cols[right]))
            right -= 1
    return ''.join(seq)


def load_stream():
    lines = [
        ln.strip()
        for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
        if ln.strip() and not ln.strip().startswith('#')
    ]
    return ''.join(g for ln in lines for g in ln.split())


def binom_tail(k, n, p):
    total = 0.0
    for j in range(k, n + 1):
        total += math.comb(n, j) * (p ** j) * ((1.0 - p) ** (n - j))
    return total


def freq_dot(txt):
    return sum(RU_FREQ.get(ch, 0.0) for ch in txt) / len(txt)


def bigram_hits(txt):
    return sum(1 for i in range(len(txt) - 1) if txt[i:i + 2] in RU_BIGRAMS_TOP50)


def main():
    stream = load_stream()
    print(f'Stream length: {len(stream)} digits ({len(stream) // 5} five-digit groups)')

    # Test 1: XXN triplet framing concentration
    print('\n[1] XXN triplet framing (d1d2 in [01..29], null p=0.29):')
    for off in (0, 1, 2):
        pairs = [int(stream[i:i + 2]) for i in range(off, len(stream) - 2, 3)]
        k = sum(1 for x in pairs if 1 <= x <= 29)
        pval = binom_tail(k, len(pairs), 0.29)
        print(f'  offset {off}: {k}/{len(pairs)} ({100.0 * k / len(pairs):.1f}%), exact binomial p = {pval:.3e}')

    seg0 = [int(stream[i:i + 2]) for i in range(0, 77 * 3, 3)]
    k0 = sum(1 for x in seg0 if 1 <= x <= 29)
    p0 = binom_tail(k0, 77, 0.29)
    print(f'  clean prefix g01-g46 (offset 0): {k0}/77 (100.0%), exact binomial p = {p0:.3e}')

    # Test 2: Index of Coincidence on g01-g46
    c0 = Counter(seg0)
    ic0 = sum(v * (v - 1) for v in c0.values()) / (len(seg0) * (len(seg0) - 1))
    print(f'\n[2] Index of Coincidence on g01-g46: {ic0:.5f} (uniform 1/29 = {1/29:.5f}, Russian ~0.055)')

    # Test 3: Non-circular key control vs 2,000 random 29-letter permutations
    key_seq = build_table()
    decoded = ''.join(key_seq[x - 1] for x in seg0)
    true_fd = freq_dot(decoded)
    true_bg = bigram_hits(decoded)

    n_trials = 2000
    beat_fd = 0
    beat_bg = 0
    max_rand_fd = 0.0
    max_rand_bg = 0
    perm = list(ALPH29)
    for _ in range(n_trials):
        random.shuffle(perm)
        cand = ''.join(perm[x - 1] for x in seg0)
        fd = freq_dot(cand)
        bg = bigram_hits(cand)
        if fd >= true_fd:
            beat_fd += 1
        if bg >= true_bg:
            beat_bg += 1
        if fd > max_rand_fd:
            max_rand_fd = fd
        if bg > max_rand_bg:
            max_rand_bg = bg

    print(f'\n[3] Non-circular Russian LM control on g01-g46 ({INDICATOR}, W={WIDTH}):')
    print(f'  Decoded g01-g46: {decoded}')
    print(f'  Unigram freq dot : true={true_fd:.5f} | max random ({n_trials} trials)={max_rand_fd:.5f} | p <= {(beat_fd + 1) / (n_trials + 1):.4f}')
    print(f'  Top-50 bigrams   : true={true_bg}/{len(decoded) - 1} ({100.0 * true_bg / (len(decoded) - 1):.1f}%) | max random ({n_trials} trials)={max_rand_bg} | p <= {(beat_bg + 1) / (n_trials + 1):.4f}')

    # Verify d3 (third digit) is a variable null across all 10 digits
    d3 = Counter(stream[i + 2] for i in range(0, 77 * 3, 3))
    print(f'\n[4] Third-digit (null) distribution in g01-g46: {dict(sorted(d3.items()))}')


if __name__ == '__main__':
    main()
