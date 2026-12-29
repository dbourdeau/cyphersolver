# -*- coding: utf-8 -*-
"""Statistical null control for oun_sb_reports1947 (cat. #13071).

Tests the recovered period-5 shift key [0, 1, 9, 4, 8] on the 32-letter
Ukrainian alphabet against 2,000 random period-5 shift keys using an out-of-sample
Ukrainian character bigram log-likelihood model trained strictly on the clear
Ukrainian prose of the same five archival documents (never on the ciphertexts).
Also verifies the 10-letter figure cipher ДНІПРОСЛУЧ -> 1234567890.
"""
import os, re, math, random, collections, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
A2I = {c: i for i, c in enumerate(ALPH)}
TRUE_KEY = [0, 1, 9, 4, 8]
DIGITS = dict(zip("дніпрослуч", "1234567890"))

def load_data():
    clear_runs = []
    cipher_runs = []
    num_runs = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("=="):
                continue
            _, body = line.split("\t", 1)
            pos = 0
            for m in re.finditer(r"⟦([^⟧]+)⟧", body):
                clear_runs.append(body[pos:m.start()])
                run = m.group(1)
                if run.startswith("#"):
                    num_runs.append(run[1:])
                else:
                    phase = 0
                    if run.startswith("@"):
                        pstr, run = run[1:].split(":", 1)
                        phase = int(pstr)
                    letters = []
                    for ch in run:
                        low = ch.lower()
                        if low == "э":
                            low = "є"
                        if low in A2I:
                            letters.append(A2I[low])
                    if letters:
                        cipher_runs.append((phase, letters))
                pos = m.end()
            clear_runs.append(body[pos:])
    return clear_runs, cipher_runs, num_runs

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
    for phase, letters in cipher_runs:
        dec = [(c - key[(phase + i) % 5]) % V for i, c in enumerate(letters)]
        for a, b in zip(dec, dec[1:]):
            total += logp[(a, b)]
            n += 1
    return total / n if n else 0.0

def main():
    clear_runs, cipher_runs, num_runs = load_data()
    logp = build_bigram_model(clear_runs)
    true_score = score_key(TRUE_KEY, cipher_runs, logp)

    rng = random.Random(19470210)
    N = 2000
    null_scores = []
    for _ in range(N):
        rk = [rng.randrange(len(ALPH)) for _ in range(5)]
        if rk == TRUE_KEY:
            rk[0] = (rk[0] + 1) % len(ALPH)
        null_scores.append(score_key(rk, cipher_runs, logp))

    mean = sum(null_scores) / N
    sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / N)
    z = (true_score - mean) / sd if sd > 0 else 0.0
    exceed = sum(1 for x in null_scores if x >= true_score)
    p = (exceed + 1) / (N + 1)

    # Verify figure cipher coverage
    all_num_chars = "".join(num_runs).lower()
    valid_digits = sum(1 for c in all_num_chars if c in DIGITS)

    print(f"Target: oun_sb_reports1947 (cat. #13071)")
    print(f"Cipher runs: {len(cipher_runs)} alphabetic ({sum(len(x[1]) for x in cipher_runs)} letters), "
          f"{len(num_runs)} figure tokens ({len(all_num_chars)} digits, {valid_digits}/{len(all_num_chars)} in ДНІПРОСЛУЧ)")
    print(f"True key {TRUE_KEY}: mean bigram log-prob = {true_score:.4f}")
    print(f"Null distribution (N={N} random period-5 keys): mean = {mean:.4f}, sd = {sd:.4f}, max = {max(null_scores):.4f}")
    print(f"Z-score = {z:+.2f}, exceedances = {exceed}/{N}, p = {p:.5f}")
    assert z > 5.0 and exceed == 0 and valid_digits == len(all_num_chars), "Control failed!"
    print("PASS")

if __name__ == "__main__":
    main()
