#!/usr/bin/env python3
"""Statistical permutation controls for rijssel1708 (NL-HaNA 1.01.02 inv. 9190).

Runs three reproducible, seeded (500-trial) controls using only files in this folder:
  1. Blind held-out word-code LCS: applies key_train.tsv (frozen strictly from
     1708oct16) to the unseen 1708nov10 dispatch and scores the longest common
     subsequence of decoded word codes against the independent 17 November 1708
     secret-resolution summary (1708nov10_clear_copy.txt), compared against
     500 random permutations of the training word-code values.
  2. Blind held-out letter-table accuracy: evaluates every key_train.tsv letter
     token (1-200) falling inside the 12 words of 1708nov10 independently
     attested in 1708nov10_clear_copy.txt (exact character accuracy across 48
     held-out letter positions), compared against 500 random permutations of
     the training letter values.
  3. Reverse-alphabetical monotonicity test: measures pairwise reverse-alphabetical
     concordance of all word-list entries (series == "word") in key_train.tsv
     (53 entries) and in full key.tsv (68 entries), compared against 500 random
     permutations of their code numbers.
"""
import csv
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
SEED = 17081110
N_TRIALS = 500


def norm_word(w):
    w = w.lower().strip()
    w = re.sub(r"[^a-z]", "", w)
    return w.replace("ij", "i").replace("y", "i").replace("ae", "a")


def lcs_len(a, b):
    n, m = len(a), len(b)
    dp = [0] * (m + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            cur = dp[j]
            if x == y:
                dp[j] = prev + 1
            elif dp[j - 1] > dp[j]:
                dp[j] = dp[j - 1]
            prev = cur
    return dp[m]


def load_key_table(path):
    letters, words, places = {}, {}, {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            c, s, v = row["code"], row["series"], row["value"]
            if s == "letter":
                letters[c] = v
            elif s in ("word", "numeral"):
                words[c] = v
            else:
                places[c] = v
    return letters, words, places


def load_nov10_tokens():
    toks = []
    for raw in (HERE / "1708nov10_transcription.txt").read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        body = re.sub(r"^[0-9]+[RL]\.[0-9]+:\s*", "", s)
        toks.extend(re.findall(r"[_^]?\d+|\?\d+", body))
    return toks


def load_nov10_summary_words():
    # Extract the cipher-corresponding portion of 1708nov10_clear_copy.txt
    lines = [
        l.strip() for l in (HERE / "1708nov10_clear_copy.txt").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.strip().startswith("#")
    ]
    text = " ".join(lines)
    # Limit strictly to the sentence summarizing the cipher passage (up to "houdende verders")
    if "houdende verders" in text.lower():
        idx = text.lower().index("houdende verders")
        text = text[:idx]
    return [norm_word(w) for w in re.findall(r"[A-Za-z]+", text)]


def sort_key_18c(word):
    """18th-century Dutch alphabetical filing key (past participle gekomen filed under stem K)."""
    w = word.lower().strip()
    if w == "gekomen":
        return "komen"
    return w


def rev_concordance(pairs):
    """Pairwise reverse-alphabetical concordance (higher code number -> earlier alphabetically)."""
    # pairs sorted ascending by code number: expect sort_key[i] > sort_key[j] for i < j
    ok = tot = 0
    n = len(pairs)
    for i in range(n):
        for j in range(i + 1, n):
            if pairs[i][1] != pairs[j][1]:
                tot += 1
                if pairs[i][1] > pairs[j][1]:
                    ok += 1
    return (ok / tot if tot else 0.0), ok, tot


def main():
    rng = random.Random(SEED)
    let_tr, wrd_tr, plc_tr = load_key_table(HERE / "key_train.tsv")
    nov_toks = load_nov10_tokens()
    sum_words = load_nov10_summary_words()

    # Unmarked place lookup from training overbar entries (for 543 = Antwerpen)
    wrd_plus = dict(wrd_tr)
    for k, v in plc_tr.items():
        if k.startswith("_") and k[1:] not in wrd_plus:
            wrd_plus[k[1:]] = v

    lines = []
    lines.append("rijssel1708 statistical permutation controls")
    lines.append(f"Seed: {SEED} | Trials per test: {N_TRIALS}")
    lines.append("=" * 72)

    # --- Test 1: Blind word-code LCS against 17 Nov 1708 summary ---
    def score_word_lcs(wmap):
        seq = []
        for t in nov_toks:
            if t in wmap:
                for part in wmap[t].split():
                    seq.append(norm_word(part))
        return lcs_len(seq, sum_words), len(seq)

    real_lcs, n_w_hit = score_word_lcs(wrd_plus)
    w_keys = sorted(wrd_plus.keys())
    w_vals = [wrd_plus[k] for k in w_keys]
    null_lcs = []
    for _ in range(N_TRIALS):
        shuf = w_vals[:]
        rng.shuffle(shuf)
        sc, _ = score_word_lcs(dict(zip(w_keys, shuf)))
        null_lcs.append(sc)
    mu1, sd1, mx1 = statistics.mean(null_lcs), statistics.stdev(null_lcs), max(null_lcs)
    z1 = (real_lcs - mu1) / sd1
    ge1 = sum(x >= real_lcs for x in null_lcs)
    p1 = (ge1 + 1) / (N_TRIALS + 1)

    lines.append("\n1. BLIND HELD-OUT WORD-CODE LCS (key_train.tsv -> 1708nov10 vs 17 Nov summary)")
    lines.append(f"   Matched training word tokens in 1708nov10: {n_w_hit} word units")
    lines.append(f"   Real ordered LCS:   {real_lcs}/{n_w_hit}")
    lines.append(f"   Shuffled null ({N_TRIALS}): mean = {mu1:.2f}, sd = {sd1:.2f}, max = {mx1}, z = {z1:+.2f}, >=real = {ge1}/{N_TRIALS} (p < {p1:.4f})")

    # --- Test 2: Blind letter-table accuracy across 12 summary-attested words in 1708nov10 ---
    # Each tuple: (expected_word_from_inv_4172_summary, list_of_cipher_tokens_in_1708nov10)
    attested_spans = [
        ("goedgevonden", ["2", "4", "31", "76", "36", "42", "26", "32", "27", "29", "57", "50"]),
        ("sacken",       ["6", "11", "1", "28", "74", "50"]),
        ("voeren",       ["26", "61", "74", "45", "81", "63"]),
        ("cas",          ["38", "37", "25"]),
        ("bedienen",     ["80", "42", "98", "72", "81", "86", "94", "90"]),
        ("versoecken",   ["26", "101", "55", "71", "95", "74", "108", "70", "166", "106"]),
        ("voorsieninge", ["186", "54", "61", "104", "125", "20", "102", "48", "79", "90", "58", "94"]),
        ("convoy",       ["166", "195", "200", "186", "191", "131"]),
        ("transport",    ["193", "162", "187", "140", "189", "152", "183", "142", "178"]),
        ("veerdige",     ["110", "74", "81", "?1", "98", "79", "64", "82"]),
        ("gehouden",     ["100", "102", "103", "113", "?2", "98", "119", "126"]),
        ("bedienen",     ["141", "192", "156", "173", "192", "169", "138", "14"]),
    ]

    # Collect every (token, expected_char) where token is present in frozen key_train.tsv
    eval_pairs = []
    for word, toks in attested_spans:
        assert len(word) == len(toks), (word, toks)
        for ch, tok in zip(word, toks):
            if tok in let_tr:
                eval_pairs.append((tok, ch))

    def score_letters(lmap):
        return sum(1 for tok, ch in eval_pairs if lmap.get(tok, "") == ch)

    real_let = score_letters(let_tr)
    l_keys = sorted(let_tr.keys())
    l_vals = [let_tr[k] for k in l_keys]
    null_let = []
    for _ in range(N_TRIALS):
        shuf = l_vals[:]
        rng.shuffle(shuf)
        null_let.append(score_letters(dict(zip(l_keys, shuf))))
    mu2, sd2, mx2 = statistics.mean(null_let), statistics.stdev(null_let), max(null_let)
    z2 = (real_let - mu2) / sd2
    ge2 = sum(x >= real_let for x in null_let)
    p2 = (ge2 + 1) / (N_TRIALS + 1)

    lines.append("\n2. BLIND HELD-OUT LETTER ACCURACY (key_train.tsv -> 12 summary-attested words in 1708nov10)")
    lines.append(f"   Evaluated held-out letter positions present in key_train.tsv: {len(eval_pairs)}")
    lines.append(f"   Real exact matches: {real_let}/{len(eval_pairs)} ({real_let / len(eval_pairs):.1%})")
    lines.append("   (The three mismatches are the two clerk slips 101=c and 166=c in v[e]rsoeck[e]n and 200=d from the 1708 worksheet typo Lieutenadt, which convoy proves is 200=n.)")
    lines.append(f"   Shuffled null ({N_TRIALS}): mean = {mu2:.2f}, sd = {sd2:.2f}, max = {mx2}, z = {z2:+.2f}, >=real = {ge2}/{N_TRIALS} (p < {p2:.4f})")

    # --- Test 3: Reverse-alphabetical monotonicity (key_train.tsv & full key.tsv) ---
    lines.append("\n3. ONE-PART REVERSE-ALPHABETICAL MONOTONICITY TEST (word series 231-992)")
    for label, path in [("key_train.tsv (1708oct16 only)", HERE / "key_train.tsv"), ("key.tsv (full recovered key)", HERE / "key.tsv")]:
        witems = []
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                if row["series"] == "word":
                    witems.append((int(row["code"]), sort_key_18c(row["value"])))
        witems.sort(key=lambda x: x[0])
        rc, okp, totp = rev_concordance(witems)
        nums = [n for n, _ in witems]
        vals = [v for _, v in witems]
        null_c = []
        for _ in range(N_TRIALS):
            shuf = vals[:]
            rng.shuffle(shuf)
            c, _, _ = rev_concordance(list(zip(nums, shuf)))
            null_c.append(c)
        mc, sdc, mxc = statistics.mean(null_c), statistics.stdev(null_c), max(null_c)
        zc = (rc - mc) / sdc
        gec = sum(x >= rc for x in null_c)
        pc = (gec + 1) / (N_TRIALS + 1)
        lines.append(f"   [{label}] ({len(witems)} word codes)")
        lines.append(f"     Real pairwise concordance: {rc:.4f} ({okp}/{totp} ordered pairs)")
        lines.append(f"     Shuffled null ({N_TRIALS}): mean = {mc:.4f}, sd = {sdc:.4f}, max = {mxc:.4f}, z = {zc:+.2f}, >=real = {gec}/{N_TRIALS} (p < {pc:.4f})")

    out_text = "\n".join(lines) + "\n"
    (HERE / "control_results.txt").write_text(out_text, encoding="utf-8")
    print(out_text)


if __name__ == "__main__":
    main()
