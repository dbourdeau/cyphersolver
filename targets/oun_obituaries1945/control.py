# -*- coding: utf-8 -*-
"""Statistical null control for oun_obituaries1945 (cat. #13067).

Evaluates the recovered period-7 shift key [1, 2, 7, 1, 7, 8, 9] on the
32-letter Ukrainian alphabet (абвгдеєжзийіїклмнопрстуфхцчшщюяь) against 2,000
random period-7 shift keys using an out-of-sample Ukrainian character bigram
model trained strictly on the clear biographical prose of the same two rolls.
"""
import os, re, math, random, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзийіїклмнопрстуфхцчшщюяь"
A2I = {c: i for i, c in enumerate(ALPH)}
TRUE_KEY = [1, 2, 7, 1, 7, 8, 9]

def load_data():
    clear_runs = []
    cipher_runs = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("=="):
                continue
            _, body = line.split("\t", 1)
            pos = 0
            for m in re.finditer(r"⟦([^⟧]+)⟧", body):
                clear_runs.append(body[pos:m.start()])
                seq = []
                for ch in m.group(1):
                    low = ch.lower()
                    if low == "э":
                        low = "є"
                    elif low == "ъ":
                        low = "ь"
                    if low in A2I:
                        seq.append(A2I[low])
                if seq:
                    cipher_runs.append(seq)
                pos = m.end()
            clear_runs.append(body[pos:])
    return clear_runs, cipher_runs

def build_bigram_model(clear_runs):
    counts = collections.Counter()
    uni = collections.Counter()
    for text in clear_runs:
        seq = [A2I[c.lower()] for c in text if c.lower() in A2I]
        for x in seq:
            uni[x] += 1
        for a, b in zip(seq, seq[1:]):
            counts[(a, b)] += 1
    V = len(ALPH)
    alpha = 0.5
    logp = {}
    for a in range(V):
        denom = uni[a] + alpha * V
        for b in range(V):
            logp[(a, b)] = math.log((counts[(a, b)] + alpha) / denom)
    return logp

def score_key(key, cipher_runs, logp):
    total = 0.0
    n = 0
    V = len(ALPH)
    for seq in cipher_runs:
        dec = [(c - key[i % 7]) % V for i, c in enumerate(seq)]
        for a, b in zip(dec, dec[1:]):
            total += logp[(a, b)]
            n += 1
    return total / n if n else 0.0

def main():
    clear_runs, cipher_runs = load_data()
    logp = build_bigram_model(clear_runs)
    true_score = score_key(TRUE_KEY, cipher_runs, logp)

    rng = random.Random(19450301)
    N = 2000
    null_scores = []
    for _ in range(N):
        rk = [rng.randrange(len(ALPH)) for _ in range(7)]
        if rk == TRUE_KEY:
            rk[0] = (rk[0] + 1) % len(ALPH)
        null_scores.append(score_key(rk, cipher_runs, logp))

    mean = sum(null_scores) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / N)
    z = (true_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= true_score)
    p = (exceed + 1) / (N + 1)

    print(f"Target: oun_obituaries1945 (cat. #13067)")
    print(f"Cipher blocks: {len(cipher_runs)} ({sum(len(x) for x in cipher_runs)} letters)")
    print(f"True key {TRUE_KEY}: mean bigram log-prob = {true_score:.4f}")
    print(f"Null distribution (N={N} random period-7 keys): mean = {mean:.4f}, sd = {sd:.4f}, max = {max(null_scores):.4f}")
    print(f"Z-score = {z:+.2f}, exceedances = {exceed}/{N}, p = {p:.5f}")
    assert z > 5.0 and exceed == 0, "Control failed!"
    print("PASS")

if __name__ == "__main__":
    main()
