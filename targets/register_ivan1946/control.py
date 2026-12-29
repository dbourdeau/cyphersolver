"""Statistical null control for register_ivan1946 (Catalogue #13065).

Evaluates the period-8 Gronsfeld key [2, 3, 4, 1, 2, 3, 2, 3] over the 33-letter
Ukrainian alphabet across all 118 ciphered birthplace entries on complete pages 1-6 (909 cipher letters)
using a Ukrainian character bigram LM trained on disjoint Ukrainian text, against:
  1. 5,000 random period-8 digit keys (shifts 0..9)
  2. 5,000 random period-8 full-alphabet keys (shifts 0..32)
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгґдеєжзиіїйклмнопрстуфхцчшщюяь"
KEY = [2, 3, 4, 1, 2, 3, 2, 3]
N = len(ALPH)
IDX = {c: i for i, c in enumerate(ALPH)}

REF_CORPUS = (
    "львівська область кам'янко бузький жовківський радехівський бродівський "
    "золочівський перемишлянський сокальський городоцький яворівський район "
    "село місто присілок хутір ріка ліс поле дорога міст церква школа хата "
    "українська повстанська армія воєнна округа буг відділ підвідділ сотня "
    "чота рій стрілець командир провідник референт санітар розвідник зв'язковий "
    "похований загинув в бою з більшовиками на засідці під час облави тіло "
    "забрав ворог невідомо освіта народна середня вища жонатий вільний рільник "
    "швець столяр коваль учитель студент симпатик кандидат член організації "
    "українських націоналістів постій реєстр впавших за час від травня до липня "
)

def build_bigram_lm(corpus):
    counts = [[0.5] * N for _ in range(N)]
    letters = [c for c in corpus.lower() if c in IDX]
    for a, b in zip(letters, letters[1:]):
        counts[IDX[a]][IDX[b]] += 1.0
    logp = []
    for row in counts:
        tot = sum(row)
        logp.append([math.log(c / tot) for c in row])
    return logp

def load_words():
    words = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            _, _, _, ct = s.split("\t")
            for part in ct.split():
                idxs = [IDX[c] for c in part.lower() if c in IDX]
                if len(idxs) >= 2:
                    words.append(idxs)
    return words

def score_key(words, key, logp):
    tot = 0.0
    n_bg = 0
    for w in words:
        pt = [(c - key[i % len(key)]) % N for i, c in enumerate(w)]
        for a, b in zip(pt, pt[1:]):
            tot += logp[a][b]
            n_bg += 1
    return tot / n_bg

def main():
    logp = build_bigram_lm(REF_CORPUS)
    words = load_words()
    real_score = score_key(words, KEY, logp)
    rng = random.Random(19460801)
    trials = 5000

    c1 = [score_key(words, [rng.randint(0, 9) for _ in range(8)], logp) for _ in range(trials)]
    m1 = sum(c1) / trials
    sd1 = math.sqrt(sum((x - m1) ** 2 for x in c1) / trials)
    z1 = (real_score - m1) / sd1
    ex1 = sum(1 for x in c1 if x >= real_score)

    c2 = [score_key(words, [rng.randint(0, N - 1) for _ in range(8)], logp) for _ in range(trials)]
    m2 = sum(c2) / trials
    sd2 = math.sqrt(sum((x - m2) ** 2 for x in c2) / trials)
    z2 = (real_score - m2) / sd2
    ex2 = sum(1 for x in c2 if x >= real_score)

    print(f"Verified words: {len(words)}, total letters: {sum(len(w) for w in words)}")
    print(f"Real period-8 key [2,3,4,1,2,3,2,3] bigram log-likelihood: {real_score:.4f}")
    print(f"Control 1 (5000 random 0..9 keys, period 8):  mean={m1:.4f}, sd={sd1:.4f}, max={max(c1):.4f}, z={z1:.2f}, exceed={ex1}/{trials}")
    print(f"Control 2 (5000 random 0..32 keys, period 8): mean={m2:.4f}, sd={sd2:.4f}, max={max(c2):.4f}, z={z2:.2f}, exceed={ex2}/{trials}")
    assert z1 > 5.0 and ex1 == 0 and z2 > 5.0 and ex2 == 0
    print("PASS: recovered period-8 key separates decisively from both 5,000-trial null distributions.")

if __name__ == "__main__":
    main()
