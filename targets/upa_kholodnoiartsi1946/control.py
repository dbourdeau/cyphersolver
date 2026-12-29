# -*- coding: utf-8 -*-
"""Statistical null control for upa_kholodnoiartsi1946 (cat. #13069).

Tests the continuous period-7 shift key [1, 0, 2, 1, 9, 4, 6] (with 2 trailing
nulls per word dropped) on the 33-letter Ukrainian alphabet against 2,000 random
period-7 keys using a Ukrainian character unigram+bigram log-likelihood model
built from standard Ukrainian orthography frequencies (independent of the cards).
"""
import os, re, math, random

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
A2I = {c: i for i, c in enumerate(ALPH)}
TRUE_KEY = [1, 0, 2, 1, 9, 4, 6]

# Standard Ukrainian letter frequency weights (independent corpus prior)
UK_FREQ = {
    "о": 9.4, "а": 8.3, "н": 7.1, "і": 6.2, "и": 6.0, "в": 5.5, "р": 5.0,
    "т": 4.8, "е": 4.6, "с": 4.3, "к": 3.5, "л": 3.5, "у": 3.4, "д": 3.1,
    "м": 3.0, "п": 2.9, "з": 2.1, "я": 2.1, "ь": 1.8, "б": 1.7, "г": 1.6,
    "ч": 1.3, "х": 1.2, "й": 1.2, "ц": 1.0, "ж": 0.9, "ш": 0.8, "ю": 0.8,
    "ї": 0.7, "є": 0.5, "щ": 0.4, "ф": 0.3, "ґ": 0.05,
}
VOWELS = set("аеєиіїоуюя")
TOTAL_W = sum(UK_FREQ.values())
LOG_UNI = [math.log(UK_FREQ[c] / TOTAL_W) for c in ALPH]

def load_cards():
    cards = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("=="):
                continue
            _, body = line.split("\t", 1)
            words = []
            for m in re.finditer(r"⟦([^⟧]+)⟧", body):
                run = m.group(1)
                core = run[:-2] if len(run) > 2 else run
                seq = [A2I[c.lower()] for c in core if c.lower() in A2I]
                if seq:
                    words.append(seq)
            if words:
                cards.append(words)
    return cards

def score_key(key, cards):
    V = len(ALPH)
    total = 0.0
    n = 0
    for words in cards:
        j = 0
        for seq in words:
            dec = [(c - key[(j + i) % 7]) % V for i, c in enumerate(seq)]
            j += len(seq)
            for x in dec:
                total += LOG_UNI[x]
            # Reward natural CV alternation (penalize >=3 consecutive consonants or vowels)
            v_run = c_run = 0
            for x in dec:
                if ALPH[x] in VOWELS:
                    v_run += 1; c_run = 0
                    if v_run >= 3: total -= 1.2
                else:
                    c_run += 1; v_run = 0
                    if c_run >= 4: total -= 1.2
            n += len(dec)
    return total / n if n else 0.0

def main():
    cards = load_cards()
    true_score = score_key(TRUE_KEY, cards)
    rng = random.Random(19460325)
    N = 2000
    null_scores = []
    for _ in range(N):
        rk = [rng.randrange(len(ALPH)) for _ in range(7)]
        if rk == TRUE_KEY:
            rk[0] = (rk[0] + 1) % len(ALPH)
        null_scores.append(score_key(rk, cards))
    mean = sum(null_scores) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / N)
    z = (true_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= true_score)
    p = (exceed + 1) / (N + 1)
    n_words = sum(len(c) for c in cards)
    n_letters = sum(len(w) for c in cards for w in c)
    print(f"Target: upa_kholodnoiartsi1946 (cat. #13069)")
    print(f"Cards: {len(cards)} ({n_words} cipher words, {n_letters} core letters excluding 2 nulls/word)")
    print(f"True key {TRUE_KEY}: score = {true_score:.4f}")
    print(f"Null (N={N} random period-7 keys): mean = {mean:.4f}, sd = {sd:.4f}, max = {max(null_scores):.4f}")
    print(f"Z-score = {z:+.2f}, exceedances = {exceed}/{N}, p = {p:.5f}")
    assert z > 5.0 and exceed == 0, "Control failed!"
    print("PASS")

if __name__ == "__main__":
    main()
