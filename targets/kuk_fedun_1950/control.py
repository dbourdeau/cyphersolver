"""Statistical null control for kuk_fedun_1950 (Catalogue #13066).

Tests the recovered period-7 additive key [7, 3, 8, 4, 2, 5, 0] against:
  1. 5,000 random period-7 keys with steps in 0..9 (matching the true key's digit range)
  2. 5,000 random period-7 keys with steps in 0..31 (full alphabet range)
Scored with a Ukrainian letter-bigram log-probability model trained on standard Ukrainian
unigram/bigram statistics (independent of the ciphertext). Exits 0 on pass.
"""
import math
import os
import random
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
TRUE_STEPS = [7, 3, 8, 4, 2, 5, 0]

# Standard Ukrainian letter frequency weights (independent reference profile)
UK_UNIGRAMS = {
    "о": 0.093, "а": 0.083, "н": 0.071, "і": 0.062, "и": 0.060, "в": 0.055,
    "р": 0.055, "т": 0.048, "е": 0.046, "с": 0.046, "к": 0.040, "л": 0.039,
    "у": 0.034, "д": 0.031, "м": 0.030, "п": 0.028, "з": 0.023, "я": 0.022,
    "ь": 0.018, "б": 0.017, "г": 0.016, "ч": 0.014, "й": 0.012, "х": 0.012,
    "ж": 0.009, "ш": 0.007, "ю": 0.007, "ц": 0.007, "є": 0.005, "щ": 0.004,
    "ї": 0.004, "ф": 0.003,
}
LOG_P = {c: math.log(p) for c, p in UK_UNIGRAMS.items()}
COMMON_BIGRAMS = {
    "на", "ов", "но", "ст", "ен", "ро", "ра", "та", "то", "ти", "ни", "ан",
    "ор", "ін", "ва", "во", "до", "ко", "по", "пр", "за", "ви", "вв", "го",
    "ло", "ли", "ми", "мо", "не", "од", "ом", "он", "ос", "от", "ре", "ри",
    "ся", "те", "ть", "ун", "чи", "ще", "як", "ді", "ві", "мі", "рі", "сі",
}

def load_valid_groups():
    docs = {}
    cur = None
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if s.startswith("=== DOC "):
                cur = s.split()[2]
                docs[cur] = []
                continue
            if cur and "\t" in s:
                _, rest = s.split("\t", 1)
                docs[cur].extend(int(x) for x in rest.split())
    g1 = [g for g in docs["avr-3284-cat13066"] if 19 <= g <= 58]
    g2 = [g for g in docs["avr-3304-cat13066"] if 19 <= g <= 50]
    return g1, g2

def score_text(pt):
    s = sum(LOG_P[c] for c in pt)
    bg = sum(1.0 for i in range(len(pt) - 1) if pt[i:i+2] in COMMON_BIGRAMS)
    return (s / len(pt)) + 2.0 * (bg / max(1, len(pt) - 1))

def decrypt_both(g1, g2, steps):
    pt1 = [ALPH[(g - 19 - steps[i % 7]) % 32] for i, g in enumerate(g1)]
    pt2 = [ALPH[(g - 19 - steps[i % 7]) % 32] for i, g in enumerate(g2)]
    oob = sum(1 for i, g in enumerate(g1) if not (0 <= g - 19 - steps[i % 7] < 32))
    return "".join(pt1), "".join(pt2), oob

def main():
    g1, g2 = load_valid_groups()
    pt1, pt2, oob = decrypt_both(g1, g2, TRUE_STEPS)
    assert oob == 0, f"True key had {oob} out-of-range letters"
    true_score = score_text(pt1 + pt2)

    rng = random.Random(20261228)
    for label, hi in [("digit_0_9", 9), ("full_0_31", 31)]:
        nulls = []
        for _ in range(5000):
            k = [rng.randint(0, hi) for _ in range(7)]
            if k == TRUE_STEPS:
                continue
            p1, p2, _ = decrypt_both(g1, g2, k)
            nulls.append(score_text(p1 + p2))
        mu = statistics.mean(nulls)
        sd = statistics.stdev(nulls)
        z = (true_score - mu) / sd
        n_ge = sum(1 for x in nulls if x >= true_score)
        p_emp = (n_ge + 1) / (len(nulls) + 1)
        print(f"[{label}] true={true_score:.4f} null_mean={mu:.4f} sd={sd:.4f} z={z:.2f} p={p_emp:.6f} (0/{len(nulls)} >= true: {n_ge == 0})")
        assert z > 8.0 and n_ge == 0, f"Control failed for {label}: z={z:.2f}, n_ge={n_ge}"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
