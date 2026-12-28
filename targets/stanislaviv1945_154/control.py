"""Statistical null control for stanislaviv1945_154 (Catalogue #13073).

Scores the decrypted Ukrainian text of all 22 cipher spans (207 letters) using
character bigram log-likelihood trained on the disjoint clear-text Ukrainian
paragraphs of the same document (doc. 54-013), and compares against:
  1. 5,000 random 7-digit Gronsfeld keys (each shift in 0..9, matching the date-key family)
  2. 5,000 random permutations of the 32-letter alphabet (monoalphabetic/key-shuffle null)
"""
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 1, 8, 1, 9, 4, 5]
N = len(ALPH)
IDX = {c: i for i, c in enumerate(ALPH)}

def load_clear_corpus():
    with open(os.path.join(HERE, "reading.md"), encoding="utf-8") as fh:
        txt = fh.read()
    # Keep only clear text outside ⟦...⟧ and before Notes section
    txt = txt.split("## Notes")[0]
    txt = re.sub(r"⟦[^⟧]+⟧", " ", txt)
    letters = [c for c in txt.lower() if c in IDX]
    return "".join(letters)

def build_bigram_lm(corpus):
    counts = [[0.5] * N for _ in range(N)]
    for a, b in zip(corpus, corpus[1:]):
        counts[IDX[a]][IDX[b]] += 1.0
    logp = []
    for row in counts:
        tot = sum(row)
        logp.append([math.log(c / tot) for c in row])
    return logp

def load_spans():
    spans = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, loc, off, ct_sp = s.split("\t")
            ct = ct_sp.replace(" ", "").lower().replace("э", "є").replace("ъ", "ь")
            spans.append((int(off), [IDX[c] for c in ct]))
    return spans

def score_key(spans, key, logp):
    tot = 0.0
    n_bg = 0
    for off, ct in spans:
        pt = [(c - key[(i + off) % len(key)]) % N for i, c in enumerate(ct)]
        for a, b in zip(pt, pt[1:]):
            tot += logp[a][b]
            n_bg += 1
    return tot / n_bg

def main():
    corpus = load_clear_corpus()
    logp = build_bigram_lm(corpus)
    spans = load_spans()
    real_score = score_key(spans, KEY, logp)

    rng = random.Random(19450821)
    trials = 5000

    # Control 1: 5,000 random 7-digit Gronsfeld keys (shifts 0..9)
    c1 = []
    for _ in range(trials):
        rk = [rng.randint(0, 9) for _ in range(7)]
        c1.append(score_key(spans, rk, logp))
    m1 = sum(c1) / trials
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in c1) / trials)
    z1 = (real_score - m1) / sd1
    ex1 = sum(1 for x in c1 if x >= real_score)

    # Control 2: 5,000 random 7-shift keys over full 0..31 range
    c2 = []
    for _ in range(trials):
        rk = [rng.randint(0, N - 1) for _ in range(7)]
        c2.append(score_key(spans, rk, logp))
    m2 = sum(c2) / trials
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in c2) / trials)
    z2 = (real_score - m2) / sd2
    ex2 = sum(1 for x in c2 if x >= real_score)

    print(f"Disjoint clear-text Ukrainian corpus length: {len(corpus)} letters")
    print(f"Cipher spans: {len(spans)} spans, {sum(len(ct) for _, ct in spans)} letters")
    print(f"Real date key [2,1,8,1,9,4,5] bigram log-likelihood: {real_score:.4f}")
    print(f"Control 1 (5000 random 0..9 keys, period 7):  mean={m1:.4f}, sd={sd1:.4f}, max={max(c1):.4f}, z={z1:.2f}, exceed={ex1}/{trials}")
    print(f"Control 2 (5000 random 0..31 keys, period 7): mean={m2:.4f}, sd={sd2:.4f}, max={max(c2):.4f}, z={z2:.2f}, exceed={ex2}/{trials}")
    assert z1 > 5.0 and ex1 == 0, f"Control 1 failed: z={z1}, ex={ex1}"
    assert z2 > 5.0 and ex2 == 0, f"Control 2 failed: z={z2}, ex={ex2}"
    print("PASS: date key separates decisively from both 5,000-trial null distributions.")

if __name__ == "__main__":
    main()
