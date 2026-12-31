#!/usr/bin/env python3
"""Seeded statistical permutation controls for calkoen1752 (1.10.29 inv. 1243 -> inv. 4151)."""
import csv
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as _d
sys.path.remove(str(HERE))

SEED = 17520809
TRIALS = 500


def norm_dutch(s):
    s = s.lower()
    s = s.replace("ij", "y")
    s = re.sub(r"[^a-z]+", " ", s).strip()
    return s


def load_key_rows():
    with open(HERE / "key.tsv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def clear_words():
    txt = (HERE / "1752aug09_clear_copy.txt").read_text(encoding="utf-8")
    # Enciphered opening paragraph spans lines 0005R.03 through 0005R.13
    lines = []
    for raw in txt.splitlines():
        if re.match(r"^4151-0005R\.(0[3-9]|1[0-3]):", raw):
            lines.append(raw.split(":", 1)[1].strip())
    joined = " ".join(lines).replace("= ", "")
    return norm_dutch(joined).split()


def lcs_len(a, b):
    dp = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            cur = dp[j]
            if x == y:
                dp[j] = prev + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[-1]


def decode_words_with_map(key_map):
    src = HERE / "1752aug09_transcription.txt"
    out = []
    for raw in src.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        body = raw.split(":", 1)[1]
        for tok in _d.parse_line(body):
            if tok.startswith('"') or tok == "284" or "," in tok:
                continue
            if "+" in tok:
                base, suf = tok.split("+", 1)
                val = key_map.get(base, "") + suf
            else:
                val = key_map.get(tok, "")
            if val:
                out.extend(norm_dutch(val).split())
    return out


def dutch_sort_key(word):
    # Strip ge- prefix on past participles as 18th-century Dutch codebooks group them under their verb stem
    w = norm_dutch(word).replace(" ", "")
    if w.startswith("ge") and len(w) > 5 and w not in ("geen", "gewaegt"):
        w = w[2:]
    return w


def concordance(pairs):
    # pairs: list of (number, sort_str), sorted by number
    pairs = sorted(pairs)
    ok = 0
    tot = 0
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            if pairs[i][1] == pairs[j][1]:
                continue
            tot += 1
            if pairs[i][1] < pairs[j][1]:
                ok += 1
    return ok, tot


def stats(vals):
    mean = sum(vals) / len(vals)
    var = sum((x - mean) ** 2 for x in vals) / len(vals)
    return mean, math.sqrt(var), max(vals)


def main():
    rng = random.Random(SEED)
    rows = load_key_rows()
    by_series = {}
    for r in rows:
        if r["code"] == "c739":
            continue
        by_series.setdefault(r["series"], []).append((r["code"], int(r["number"]), r["value"]))

    real_map = {r["code"]: r["value"] for r in rows}
    cw = clear_words()

    # Control 1: Ordered word-level LCS of decoded word-code stream against 1752 clear copy,
    # shuffling values within each diacritic series (500 trials).
    real_dec = decode_words_with_map(real_map)
    real_lcs = lcs_len(real_dec, cw)
    null_lcs = []
    for _ in range(TRIALS):
        shuf_map = {}
        for ser, items in by_series.items():
            vals = [v for _, _, v in items]
            rng.shuffle(vals)
            for (code, _, _), v in zip(items, vals):
                shuf_map[code] = v
        null_lcs.append(lcs_len(decode_words_with_map(shuf_map), cw))
    m1, sd1, mx1 = stats(null_lcs)
    z1 = (real_lcs - m1) / sd1 if sd1 else float("inf")
    ge1 = sum(1 for x in null_lcs if x >= real_lcs)
    p1 = (ge1 + 1) / (TRIALS + 1)

    # Control 2: Within-series pairwise alphabetical concordance across the three word series
    # (plain A-G, grave G-R, circumflex R-Z; 500 trials).
    word_series = ["plain", "grave", "circumflex"]
    real_ok, real_tot = 0, 0
    for ser in word_series:
        pairs = [(num, dutch_sort_key(val)) for _, num, val in by_series[ser]]
        ok, tot = concordance(pairs)
        real_ok += ok
        real_tot += tot
    real_conc = real_ok / real_tot
    null_conc = []
    for _ in range(TRIALS):
        ok_s, tot_s = 0, 0
        for ser in word_series:
            nums = [num for _, num, _ in by_series[ser]]
            vals = [dutch_sort_key(val) for _, _, val in by_series[ser]]
            rng.shuffle(vals)
            ok, tot = concordance(list(zip(nums, vals)))
            ok_s += ok
            tot_s += tot
        null_conc.append(ok_s / tot_s)
    m2, sd2, mx2 = stats(null_conc)
    z2 = (real_conc - m2) / sd2 if sd2 else float("inf")
    ge2 = sum(1 for x in null_conc if x >= real_conc)
    p2 = (ge2 + 1) / (TRIALS + 1)

    print(f"Control 1 (within-series shuffle LCS vs 1752 clear copy, n={TRIALS}, seed={SEED}):")
    print(f"  real={real_lcs}/{len(real_dec)} words ({real_lcs/len(real_dec):.3f}) | null={m1:.2f} +/- {sd1:.2f} (max {mx1}) | z={z1:+.2f} | ge={ge1}/{TRIALS} (p={p1:.4f})")
    print(f"Control 2 (within-series alphabetical concordance, plain+grave+circumflex, n={TRIALS}, seed={SEED}):")
    print(f"  real={real_ok}/{real_tot} ({real_conc:.4f}) | null={m2:.4f} +/- {sd2:.4f} (max {mx2:.4f}) | z={z2:+.2f} | ge={ge2}/{TRIALS} (p={p2:.4f})")

    assert ge1 == 0 and ge2 == 0, "Control failed!"
    print("OK control.py (all controls p < 0.0020)")


if __name__ == "__main__":
    main()
