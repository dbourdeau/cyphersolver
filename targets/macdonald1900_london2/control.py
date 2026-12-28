"""Fitted-table permutation control for targets/macdonald1900_london2.

Note: This is a fitted-table (non-blind) permutation control evaluating the
120-entry codegroup table recovered from PAAA RZ 201/18497 images 15, 17, 93
against Blue Book China No. 3 (1900) Nos. 52, 53, and 66. It measures how
strongly the observed codegroup-to-word assignment aligns in word order with
the contemporary printed paraphrases compared to 5,000 random permutations of
the same 120 codegroup values.
"""
from pathlib import Path
import math
import random
import re

HERE = Path(__file__).resolve().parent
TRIALS = 5000
SEED = 19000529

BLUE_BOOK = {
    'img015': (
        'SOME stations on the line, among others Yeng-tai, 6 miles from Peking, '
        'together with machine sheds and European houses, were burnt yesterday by '
        'the Boxers. The line has also been torn up in places. Trains between this '
        'and Tien-tsin have stopped running, and traffic has not been resumed yet. '
        'The situation here is serious, and so far the Imperial troops have done nothing.'
    ),
    'img017': (
        'IT was unanimously decided, at a meeting of foreign Representatives yesterday, '
        'to send for guards for the Legations, in view of the apathy of the Chinese '
        'Government and the gravity of the situation. Before the meeting assembled, '
        'the French Minister had already sent for his.'
    ),
    'img093': (
        'I AM informed by a Chinese courier who arrived to-day from Yung-Ching, '
        '40 miles south of Peking, that on the 1st June the Church of England Mission '
        'at that place was attacked by the Boxers. He states that one missionary, '
        'Mr. Robinson, was murdered, and that he saw his body, and that another, '
        'Mr. Norman, was carried off by the Boxers. I am insisting on the Chinese '
        'authorities taking immediate measures to effect his rescue.'
    ),
}


def norm_words(text):
    return re.findall(r'[a-z0-9]+', text.lower())


def load_key():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        if not line.strip():
            continue
        code, val = line.split('\t')[:2]
        key[code] = val
    return key


def load_units(doc_id):
    groups = []
    for line in (HERE / 'notices' / f'{doc_id}_transcription.txt').read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        groups.extend(re.findall(r'\d{5}', line))
    digits = ''.join(groups)
    return [digits[i:i + 4] for i in range(0, len(digits), 4) if len(digits[i:i + 4]) == 4]


def lcs_len(a, b):
    n, m = len(a), len(b)
    dp = [0] * (m + 1)
    for x in a:
        prev = 0
        for j in range(1, m + 1):
            cur = dp[j]
            if x == b[j - 1]:
                dp[j] = prev + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[m]


def score_mapping(mapping, doc_units, bb_words):
    total = 0
    for doc_id, units in doc_units.items():
        decoded = []
        for u in units:
            if u in mapping and mapping[u] != '.':
                decoded.extend(norm_words(mapping[u]))
        total += lcs_len(decoded, bb_words[doc_id])
    return total


def main():
    key = load_key()
    codes = sorted(key.keys())
    vals = [key[c] for c in codes]
    doc_units = {d: load_units(d) for d in BLUE_BOOK}
    bb_words = {d: norm_words(t) for d, t in BLUE_BOOK.items()}

    observed = score_mapping(key, doc_units, bb_words)

    rng = random.Random(SEED)
    null_scores = []
    exceed = 0
    for _ in range(TRIALS):
        perm = vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(codes, perm))
        s = score_mapping(pmap, doc_units, bb_words)
        null_scores.append(s)
        if s >= observed:
            exceed += 1

    mean = sum(null_scores) / TRIALS
    var = sum((x - mean) ** 2 for x in null_scores) / TRIALS
    sd = math.sqrt(var)
    z = (observed - mean) / sd if sd > 0 else float('inf')

    print('Target: macdonald1900_london2 (PAAA RZ 201/18497 images 15, 17, 93)')
    print('Control type: fitted-table (non-blind) permutation control over 120 mapped codegroups')
    print(f'Metric: summed word-order LCS against Blue Book China No. 3 (1900) Nos. 52, 53, 66')
    print(f'Observed LCS score: {observed}')
    print(f'Null ({TRIALS} permutations): mean={mean:.2f}, sd={sd:.2f}, max={max(null_scores)}')
    print(f'z-score: {z:.2f}')
    print(f'Exceedances: {exceed}/{TRIALS}')


if __name__ == '__main__':
    main()
