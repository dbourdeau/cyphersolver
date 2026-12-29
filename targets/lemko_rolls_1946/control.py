"""Statistical null control for lemko_rolls_1946 (Catalogue #13068).

Tests the 30 recovered core homophonic fraction signs against 5,000 random permutations
of the key's sign-to-letter assignment (preserving exact multiplicity of every letter in
the core key) scored over all 414 valued tokens across the 5 sharpest sheets (101 names)
using an independent Ukrainian surname unigram+bigram/suffix model. Exits 0 on pass.
"""
import math
import os
import random
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))

UK_UNIGRAMS = {
    "о": 0.093, "а": 0.083, "н": 0.071, "і": 0.062, "и": 0.060, "в": 0.055,
    "р": 0.055, "т": 0.048, "е": 0.046, "с": 0.046, "к": 0.040, "л": 0.039,
    "у": 0.034, "д": 0.031, "м": 0.030, "п": 0.028, "з": 0.023, "я": 0.022,
    "ь": 0.018, "б": 0.017, "г": 0.016, "ч": 0.014, "й": 0.012, "х": 0.012,
    "ж": 0.009, "ш": 0.007, "ю": 0.007, "ц": 0.007, "є": 0.005, "щ": 0.004,
    "ї": 0.004, "ф": 0.003,
}
LOG_P = {c: math.log(p) for c, p in UK_UNIGRAMS.items()}
SURNAME_BIGRAMS = {
    "ко", "ов", "ик", "ій", "сь", "ьк", "ки", "ий", "ан", "ар", "ор", "ол",
    "ро", "ло", "ов", "вк", "во", "бі", "іл", "гр", "ри", "ин", "нь", "ьо",
    "ка", "ал", "ла", "но", "вс", "ли", "оз", "зл", "ба", "ра", "ос", "со",
}

def load_data():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            sign, val = s.split("\t")[:2]
            if val != "?":
                key[sign] = val
    names = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sheet\t"):
                continue
            names.append(s.split("\t")[2].split())
    return key, names

def score_names(names, kmap):
    u_sum = 0.0
    u_n = 0
    bg_hits = 0
    bg_n = 0
    end_bonus = 0
    for toks in names:
        dec = [kmap.get(t) for t in toks]
        for c in dec:
            if c is not None:
                u_sum += LOG_P[c]
                u_n += 1
        for i in range(len(dec) - 1):
            if dec[i] is not None and dec[i+1] is not None:
                bg_n += 1
                if dec[i] + dec[i+1] in SURNAME_BIGRAMS:
                    bg_hits += 1
        if len(dec) >= 4 and dec[-4:] == ["ь", "к", "и", "й"]:
            end_bonus += 4
        if len(dec) >= 2 and dec[-2:] in (["и", "к"], ["к", "о"], ["и", "й"]):
            end_bonus += 1
    return (u_sum / max(1, u_n)) + 2.5 * (bg_hits / max(1, bg_n)) + 0.02 * end_bonus

def main():
    key, names = load_data()
    signs = list(key.keys())
    vals = [key[s] for s in signs]
    true_score = score_names(names, key)

    rng = random.Random(20261228)
    nulls = []
    for _ in range(5000):
        perm = vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(signs, perm))
        nulls.append(score_names(names, pmap))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (true_score - mu) / sd
    n_ge = sum(1 for x in nulls if x >= true_score)
    p_emp = (n_ge + 1) / (len(nulls) + 1)
    print(f"[lemko_core_perm] n_signs={len(signs)} true={true_score:.4f} null_mean={mu:.4f} sd={sd:.4f} z={z:.2f} p={p_emp:.6f} (0/5000 >= true: {n_ge == 0})")
    assert z > 4.0 and n_ge == 0, f"Control failed: z={z:.2f}, n_ge={n_ge}"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
