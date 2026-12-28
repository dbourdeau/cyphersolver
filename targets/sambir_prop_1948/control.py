"""Statistical null control for sambir_prop_1948 (Catalogue #13064).

Tests the recovered homophonic fraction key against 5,000 random permutations of the
key's sign-to-letter assignment (preserving exact multiplicity of every letter in the key)
scored on both passages (1,398 valued fraction tokens) with an independent Ukrainian
unigram+bigram log-likelihood model. Exits 0 on pass.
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
COMMON_BIGRAMS = {
    "на", "ов", "но", "ст", "ен", "ро", "ра", "та", "то", "ти", "ни", "ан",
    "ор", "ін", "ва", "во", "до", "ко", "по", "пр", "за", "ви", "го", "ло",
    "ли", "ми", "мо", "не", "од", "ом", "он", "ос", "от", "ре", "ри", "ся",
    "те", "ть", "ун", "чи", "ще", "як", "ді", "ві", "мі", "рі", "сі", "па",
    "пе", "ер", "ар", "ка", "кі", "ма", "ин", "нк", "св", "се", "тр", "ць",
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
    toks = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("==="):
                continue
            if "\t" in s:
                for t in s.split("\t", 1)[1].split():
                    if t in key:
                        toks.append(t)
    return key, toks

def score_pt(pt):
    s = sum(LOG_P[c] for c in pt)
    bg = sum(1.0 for i in range(len(pt) - 1) if pt[i:i+2] in COMMON_BIGRAMS)
    return (s / len(pt)) + 2.0 * (bg / max(1, len(pt) - 1))

def main():
    key, toks = load_data()
    signs = list(key.keys())
    vals = [key[s] for s in signs]
    true_pt = "".join(key[t] for t in toks)
    true_score = score_pt(true_pt)

    rng = random.Random(20261228)
    nulls = []
    for _ in range(5000):
        perm = vals[:]
        rng.shuffle(perm)
        pmap = dict(zip(signs, perm))
        nulls.append(score_pt("".join(pmap[t] for t in toks)))
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (true_score - mu) / sd
    n_ge = sum(1 for x in nulls if x >= true_score)
    p_emp = (n_ge + 1) / (len(nulls) + 1)
    print(f"[homophonic_perm] n_toks={len(toks)} n_signs={len(signs)} true={true_score:.4f} null_mean={mu:.4f} sd={sd:.4f} z={z:.2f} p={p_emp:.6f} (0/5000 >= true: {n_ge == 0})")
    assert z > 5.0 and n_ge == 0, f"Control failed: z={z:.2f}, n_ge={n_ge}"
    print("CONTROL PASS")

if __name__ == "__main__":
    main()
