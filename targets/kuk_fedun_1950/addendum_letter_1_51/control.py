"""Statistical null controls for kuk_fedun_1950/addendum_letter_1_51 (Vasyl Kuk Letter 1/51).

Uses the exact Ukrainian unigram + common-bigram log-probability scorer from
kuk_fedun_1950/control.py over the 15 valid groups of Letter 1/51 (mod-32, 19..50).
Evaluates 5,000 random period-7 keys (deterministic seed) in both digit_0_9 and
full_0_31 regimes under two matched protocols:
  (a) Strict no-slip control: real key at phase 0 ('курєрапомстуюия') vs random keys
      at phase 0.
  (b) Fair best-of-85 single-slip control: every random key receives the maximum score
      across all 85 single-slip readings (no slip + 14 positions x 6 non-zero step shifts),
      compared fairly against the real key with +1 slip at position 12 ('курєрапомстуввв').

Exits 0 on pass.
"""
import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import math
import os
import random
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))
ALPH = "абвгдеєжзиіїйклмнопрстуфхцчшщюяь"
TRUE_STEPS = [7, 3, 8, 4, 2, 5, 0]
N_TRIALS = 5000
SEED = 20261229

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
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("==="):
                continue
            if "\t" in s:
                _, rest = s.split("\t", 1)
                groups.extend(int(x) for x in rest.split())
    return [g for g in groups if 19 <= g <= 50]


def score_text(pt):
    s = sum(LOG_P[c] for c in pt)
    bg = sum(1.0 for i in range(len(pt) - 1) if pt[i:i + 2] in COMMON_BIGRAMS)
    return (s / len(pt)) + 2.0 * (bg / max(1, len(pt) - 1))


def decrypt_noslip(groups, steps):
    return "".join(ALPH[(g - 19 - steps[i % 7]) % 32] for i, g in enumerate(groups))


def decrypt_slip(groups, steps, pos, delta):
    return "".join(
        ALPH[(g - 19 - steps[(i + (delta if i >= pos else 0)) % 7]) % 32]
        for i, g in enumerate(groups)
    )


def best_of_85(groups, steps):
    """Best score over 1 no-slip + 14 positions x 6 non-zero step shifts = 85 readings."""
    n = len(groups)
    # Precompute letter for each (position i, shift delta 0..6)
    rows = [
        [ALPH[(groups[i] - 19 - steps[(i + d) % 7]) % 32] for i in range(n)]
        for d in range(7)
    ]
    base = rows[0]
    best = score_text("".join(base))
    for p in range(1, n):
        prefix = "".join(base[:p])
        for d in range(1, 7):
            sc = score_text(prefix + "".join(rows[d][p:]))
            if sc > best:
                best = sc
    return best


def report(tag, true_score, nulls):
    mu = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (true_score - mu) / sd
    n_ge = sum(1 for x in nulls if x >= true_score)
    p_emp = (n_ge + 1) / (len(nulls) + 1)
    pct = 100.0 * (len(nulls) - n_ge) / len(nulls)
    print(
        f"[{tag}] true={true_score:.4f} null_mean={mu:.4f} sd={sd:.4f} "
        f"z={z:.2f} pct={pct:.2f}% n_ge={n_ge}/{len(nulls)} p={p_emp:.6f}"
    )
    return z, n_ge, p_emp


def main():
    groups = load_valid_groups()
    assert len(groups) == 15, f"Expected 15 valid groups, got {len(groups)}"

    pt_noslip = decrypt_noslip(groups, TRUE_STEPS)
    pt_slip = decrypt_slip(groups, TRUE_STEPS, 12, 1)
    assert pt_noslip == "курєрапомстуюия", f"Unexpected phase-0 decode: {pt_noslip}"
    assert pt_slip == "курєрапомстуввв", f"Unexpected +1 slip decode: {pt_slip}"

    score_noslip = score_text(pt_noslip)
    score_slip = score_text(pt_slip)
    score_true_best85 = best_of_85(groups, TRUE_STEPS)

    print(f"Valid groups ({len(groups)}): {groups}")
    print(f"Strict phase-0 decode: {pt_noslip} (score={score_noslip:.4f})")
    print(f"+1 slip at pos 12:     {pt_slip} (score={score_slip:.4f}, best_of_85={score_true_best85:.4f})")

    rng = random.Random(SEED)
    for label, hi in [("digit_0_9", 9), ("full_0_31", 31)]:
        nulls_noslip = []
        nulls_best85 = []
        for _ in range(N_TRIALS):
            k = [rng.randint(0, hi) for _ in range(7)]
            if k == TRUE_STEPS:
                continue
            nulls_noslip.append(score_text(decrypt_noslip(groups, k)))
            nulls_best85.append(best_of_85(groups, k))

        z0, _, p0 = report(f"{label} / strict_noslip", score_noslip, nulls_noslip)
        z1, _, p1 = report(f"{label} / fair_best_of_85", score_slip, nulls_best85)
        assert p0 < 0.05, f"Strict no-slip control failed for {label}: p={p0}"
        assert p1 < 0.05, f"Fair best-of-85 control failed for {label}: p={p1}"
    print("CONTROL PASS")


if __name__ == "__main__":
    main()
