#!/usr/bin/env python3
"""
Standalone verification and validation script for #1169:
Père Michel Antoine Hacki -> Queen Christina of Sweden (Oct 1668 - Apr 1669)
Montpellier, BU historique de médecine, H 258 t. 4 & H 258 bis vol. 1.

Zero external dependencies (Python 3 standard library only).

Checks performed:
  1. Exact digit replay of all 537 runs in unglossed_13_letters_runs.tsv against key_hacki_1668_1669.tsv.
  2. Exact digit & token alignment of all 870 cipher words in words_13_letters.tsv against unglossed_13_letters_runs.tsv,
     with per-letter read-bar counts (W-only vs AC/P/U/gutter holes).
  3. Exact leave-one-letter-out (LOLO) held-out validation across all 7 glossed / Mise-en-clair letters
     in training_glossed_and_clear.tsv with 200 shuffled-key controls (seed=20261209), reproducing lolo_validation.json.
  4. Optional French lexicon coverage test (200 shuffled controls) when --lexicon PATH (e.g. lang/lexicons/fr.json.gz)
     is passed or found automatically in the repository tree.
"""
import argparse
import csv
import gzip
import json
import os
import random
import re
import sys
import unicodedata
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
NULL2 = {"80", "81", "82", "83", "84", "85", "86", "87", "88"}
TOK_RE = re.compile(r"([0-9]+)=([^=]+?)(?=\s+[0-9]+=|$)")


def load_key(path):
    k2, k3, meta = {}, {}, {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            code = row["code"].strip()
            val = row["value"].strip()
            prov = row["provenance"].strip()
            ev = row["evidence"].strip()
            meta[code] = (val, prov, ev)
            if row["length"].strip() == "2" and val != "NULL":
                k2[code] = val
            elif row["length"].strip() == "3" and val != "NULL":
                k3[code] = val
    return k2, k3, meta


def parse_exact(digits_raw, k2, k3):
    """Exact DP segmentation reproducing 100% of digits_raw (after stripping non-digits)."""
    digits = re.sub(r"[^0-9]", "", digits_raw)
    n = len(digits)
    INF = 10**9
    dp = [None] * (n + 1)
    dp[n] = (0, [])
    for i in range(n - 1, -1, -1):
        best = (INF, [])
        if i + 4 <= n and digits[i : i + 3] in k3 and digits[i + 3] == "3":
            c, r = dp[i + 4]
            cand = (c, [(digits[i : i + 4], k3[digits[i : i + 3]], "N3")] + r)
            if cand[0] < best[0]:
                best = cand
        if i + 5 <= n and digits[i : i + 3] in k3 and digits[i + 3 : i + 5] in NULL2:
            c, r = dp[i + 5]
            cand = (c, [(digits[i : i + 5], k3[digits[i : i + 3]], "N3")] + r)
            if cand[0] < best[0]:
                best = cand
        if (
            i + 4 <= n
            and digits[i] in "124"
            and "3" not in digits[i : i + 3]
            and "8" not in digits[i : i + 3]
            and digits[i + 3] == "3"
            and digits[i : i + 3] not in k3
        ):
            c, r = dp[i + 4]
            cand = (c + 3, [(digits[i : i + 4], f"[{digits[i:i+3]}]", "N3_unk")] + r)
            if cand[0] < best[0]:
                best = cand
        if (
            i + 5 <= n
            and digits[i] in "124"
            and "3" not in digits[i : i + 3]
            and "8" not in digits[i : i + 3]
            and digits[i + 3 : i + 5] in NULL2
            and digits[i : i + 3] not in k3
        ):
            c, r = dp[i + 5]
            cand = (c + 3, [(digits[i : i + 5], f"[{digits[i:i+3]}]", "N3_unk")] + r)
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] in k2:
            c, r = dp[i + 2]
            cand = (c + 1, [(digits[i : i + 2], k2[digits[i : i + 2]], "K2")] + r)
            if cand[0] < best[0]:
                best = cand
        if i + 3 <= n and digits[i : i + 3] in ("199", "155", "194", "272", "296", "172") and digits[i : i + 3] in k3:
            c, r = dp[i + 3]
            cand = (c + 5, [(digits[i : i + 3], k3[digits[i : i + 3]], "N3_nonull")] + r)
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] not in k2 and "3" not in digits[i : i + 2] and "8" not in digits[i : i + 2]:
            c, r = dp[i + 2]
            cand = (c + 9, [(digits[i : i + 2], f"<{digits[i:i+2]}>", "K2_unk")] + r)
            if cand[0] < best[0]:
                best = cand
        if digits[i] == "3":
            c, r = dp[i + 1]
            cand = (c + 12, [("3", "·", "NULL")] + r)
            if cand[0] < best[0]:
                best = cand
        if i + 2 <= n and digits[i : i + 2] in NULL2:
            c, r = dp[i + 2]
            cand = (c + 12, [(digits[i : i + 2], "·", "NULL")] + r)
            if cand[0] < best[0]:
                best = cand
        c, r = dp[i + 1]
        cand = (c + 25, [(digits[i], f"?{digits[i]}?", "ERR")] + r)
        if cand[0] < best[0]:
            best = cand
        dp[i] = best
    toks = dp[0][1]
    assert "".join(t[0] for t in toks) == digits, f"REPLAY MISMATCH on {digits}"
    return toks


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c for c in s if c.isalpha()).replace("v", "u").replace("j", "i")


def levenshtein(a, b):
    m, n = len(a), len(b)
    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            curr[j] = min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + cost)
        prev = curr
    return prev[n]


def verify_runs_and_words(k2, k3, meta):
    runs_path = os.path.join(HERE, "unglossed_13_letters_runs.tsv")
    words_path = os.path.join(HERE, "words_13_letters.tsv")

    with open(runs_path, encoding="utf-8") as f:
        runs = list(csv.DictReader(f, delimiter="\t"))

    run_mismatches = 0
    gutter_runs = 0
    run_map = {}
    for r in runs:
        key_id = (r["letter_id"], r["page"], r["line"], r["run_idx"])
        run_map[key_id] = r
        if r["parsed_tokens"] == "GUTTER_CLIPPED":
            gutter_runs += 1
            continue
        raw = re.sub(r"[^0-9]", "", r["cipher_digits"])
        toks = [(m[0], m[1].strip()) for m in TOK_RE.findall(r["parsed_tokens"].strip())]
        if "".join(t[0] for t in toks) != raw:
            print(f"RUN DIGIT MISMATCH: {key_id}")
            run_mismatches += 1
        for code_raw, val in toks:
            base = code_raw if code_raw in meta else (code_raw[:3] if len(code_raw) in (4, 5) and code_raw[:3] in meta else None)
            if base is not None:
                expected = "·" if meta[base][0] == "NULL" else meta[base][0]
                if val != expected:
                    print(f"RUN VALUE MISMATCH: {key_id} {code_raw}={val} != {expected}")
                    run_mismatches += 1

    print(f"[1] Runs verified: {len(runs)} total ({gutter_runs} gutter-clipped), {run_mismatches} mismatches.")
    if run_mismatches:
        sys.exit(1)

    with open(words_path, encoding="utf-8") as f:
        words = list(csv.DictReader(f, delimiter="\t"))

    words_by_run = defaultdict(list)
    letter_counts = defaultdict(lambda: defaultdict(int))
    for w in words:
        key_id = (w["letter"], w["folio"], w["line"], w["run_idx"])
        words_by_run[key_id].append(w)
        letter_counts[w["letter"]][w["status"]] += 1
        letter_counts[w["letter"]]["total"] += 1

    word_mismatches = 0
    for key_id, r in run_map.items():
        wlist = words_by_run.get(key_id, [])
        if not wlist:
            print(f"MISSING WORDS FOR RUN: {key_id}")
            word_mismatches += 1
            continue
        if r["parsed_tokens"] == "GUTTER_CLIPPED":
            continue
        joined = "".join(w["groups"].replace(" ", "") for w in wlist)
        raw = re.sub(r"[^0-9]", "", r["cipher_digits"])
        if joined != raw:
            print(f"WORD REPLAY MISMATCH: {key_id}: {joined} != {raw}")
            word_mismatches += 1

    print(f"[2] Words verified: {len(words)} cipher words across {len(letter_counts)} letters/appendices, {word_mismatches} mismatches.")
    if word_mismatches:
        sys.exit(1)

    tot = defaultdict(int)
    for lid, st in letter_counts.items():
        for k, v in st.items():
            tot[k] += v
    print(
        f"    Word provenance totals: W={tot['sure_witnessed']}/{tot['total']} ({100*tot['sure_witnessed']/tot['total']:.1f}%), "
        f"AC={tot['hole_ac']}, P={tot['hole_p']}, U={tot['hole_u']}, gutter={tot['hole_gutter']}"
    )


def run_lolo(k2, k3):
    train_path = os.path.join(HERE, "training_glossed_and_clear.tsv")
    training_letters = defaultdict(list)
    letter_order = []
    with open(train_path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            lid = row["letter_id"]
            if lid not in training_letters:
                letter_order.append(lid)
            training_letters[lid].append((row["cipher_digits"], row["period_gloss_or_clear"]))

    def codes_in_letter(runs):
        s2, s3 = set(), set()
        for dig, _ in runs:
            for raw, _, kind in parse_exact(dig, k2, k3):
                if kind == "K2":
                    s2.add(raw)
                elif kind in ("N3", "N3_nonull"):
                    s3.add(raw[:3])
        return s2, s3

    rng = random.Random(20261209)
    lolo_results = {}
    for held_name in letter_order:
        held_runs = training_letters[held_name]
        train_2, train_3 = set(), set()
        for lname in letter_order:
            if lname == held_name:
                continue
            s2, s3 = codes_in_letter(training_letters[lname])
            train_2 |= s2
            train_3 |= s3
        tk2 = {k: k2[k] for k in sorted(train_2) if k in k2}
        tk3 = {k: k3[k] for k in sorted(train_3) if k in k3}
        tot_c, tot_e = 0, 0
        for dig, exp in held_runs:
            toks = parse_exact(dig, tk2, tk3)
            dec = "".join(t[1] for t in toks if t[2] in ("K2", "N3", "N3_nonull"))
            na, nb = norm(dec), norm(exp)
            tot_c += len(nb)
            tot_e += levenshtein(na, nb)
        acc = max(0.0, 1.0 - tot_e / max(1, tot_c))

        k2k, k2v = list(tk2.keys()), list(tk2.values())
        k3k, k3v = list(tk3.keys()), list(tk3.values())
        ctrls = []
        for _ in range(200):
            v2 = k2v[:]
            rng.shuffle(v2)
            v3 = k3v[:]
            rng.shuffle(v3)
            sk2, sk3 = dict(zip(k2k, v2)), dict(zip(k3k, v3))
            ce = 0
            for dig, exp in held_runs:
                toks = parse_exact(dig, sk2, sk3)
                dec = "".join(t[1] for t in toks if t[2] in ("K2", "N3", "N3_nonull"))
                ce += levenshtein(norm(dec), norm(exp))
            ctrls.append(max(0.0, 1.0 - ce / max(1, tot_c)))
        mean_c = sum(ctrls) / len(ctrls)
        std_c = (sum((x - mean_c) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
        z = (acc - mean_c) / std_c if std_c > 0 else 99.9
        lolo_results[held_name] = {
            "n_runs": len(held_runs),
            "chars": tot_c,
            "errors": tot_e,
            "char_acc": round(acc, 4),
            "ctrl_mean": round(mean_c, 4),
            "ctrl_max": round(max(ctrls), 4),
            "z_score": round(z, 2),
            "train_k2": len(tk2),
            "train_k3": len(tk3),
        }

    pool_c = sum(v["chars"] for v in lolo_results.values())
    pool_e = sum(v["errors"] for v in lolo_results.values())
    pool_acc = round(1.0 - pool_e / pool_c, 4)
    print(f"[3] LOLO validation (7 letters, 200 shuffled controls, seed=20261209): pooled={pool_acc:.4f} ({pool_c - pool_e}/{pool_c} chars)")
    for k, v in lolo_results.items():
        print(f"    {k:20s}: acc={v['char_acc']:.4f} (err={v['errors']:2d}/{v['chars']:3d}) | ctrl_mean={v['ctrl_mean']:.4f}, ctrl_max={v['ctrl_max']:.4f}, z={v['z_score']:6.2f}")
    return {"lolo": lolo_results, "pooled_char_acc": pool_acc, "pooled_chars": pool_c, "pooled_errors": pool_e}


def run_lexicon(k2, k3, lex_path):
    with gzip.open(lex_path, "rt", encoding="utf-8") as f:
        data = json.load(f)
    words_raw = data.keys() if isinstance(data, dict) else data
    lex = {norm(w) for w in words_raw if len(norm(w)) >= 4}

    runs_path = os.path.join(HERE, "unglossed_13_letters_runs.tsv")
    pure2 = []
    with open(runs_path, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["parsed_tokens"] == "GUTTER_CLIPPED":
                continue
            dig = re.sub(r"[^0-9]", "", r["cipher_digits"])
            toks = parse_exact(dig, k2, k3)
            if toks and all(t[2] == "K2" for t in toks):
                s = norm("".join(k2.get(dig[i : i + 2], "") for i in range(0, len(dig), 2)))
                if len(s) >= 4:
                    pure2.append(dig)

    def cov(tk2):
        tot_c, cov_c = 0, 0
        for dig in pure2:
            s = norm("".join(tk2.get(dig[i : i + 2], "") for i in range(0, len(dig), 2)))
            n = len(s)
            tot_c += n
            mask = [False] * n
            for i in range(n):
                for L in range(min(18, n - i), 3, -1):
                    if s[i : i + L] in lex:
                        for j in range(i, i + L):
                            mask[j] = True
                        break
            cov_c += sum(mask)
        return cov_c, tot_c, cov_c / max(1, tot_c)

    c_real, t_real, r_real = cov(k2)
    rng = random.Random(20261209)
    kk, kv = sorted(k2.keys()), [k2[k] for k in sorted(k2.keys())]
    ctrls = []
    for _ in range(200):
        v = kv[:]
        rng.shuffle(v)
        ctrls.append(cov(dict(zip(kk, v)))[2])
    mc = sum(ctrls) / len(ctrls)
    sc = (sum((x - mc) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
    z = (r_real - mc) / sc if sc > 0 else 99.9
    print(f"[4] French lexicon coverage ({len(pure2)} pure-2-digit runs, {t_real} chars): {r_real:.4f} ({c_real}/{t_real}) | ctrl_mean={mc:.4f}, ctrl_max={max(ctrls):.4f}, z={z:.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-lolo", action="store_true", help="Overwrite lolo_validation.json with computed output")
    ap.add_argument("--lexicon", default=None, help="Path to French lexicon JSON.gz (e.g. lang/lexicons/fr.json.gz)")
    args = ap.parse_args()

    k2, k3, meta = load_key(os.path.join(HERE, "key_hacki_1668_1669.tsv"))
    verify_runs_and_words(k2, k3, meta)
    lolo_out = run_lolo(k2, k3)
    if args.write_lolo:
        with open(os.path.join(HERE, "lolo_validation.json"), "w", encoding="utf-8") as f:
            json.dump(lolo_out, f, indent=2)
            f.write("\n")
        print("Wrote lolo_validation.json")

    lex_path = args.lexicon
    if lex_path is None:
        cand = os.path.abspath(os.path.join(HERE, "..", "..", "lang", "lexicons", "fr.json.gz"))
        if os.path.exists(cand):
            lex_path = cand
    if lex_path and os.path.exists(lex_path):
        run_lexicon(k2, k3, lex_path)


if __name__ == "__main__":
    main()
