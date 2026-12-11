#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/hopken1739_2241 (#2241, Systems 1 & 2)."""

import csv
import gzip
import json
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
SYS2 = REPO_ROOT / "targets" / "hopken1739_3digit"   # System 2 files moved there at the round-33 review (one key, one folder)


def decode_sys2_tok(t: str, bk: dict) -> str:
    if t.endswith("¯"):
        b = t[:-1]
        return bk[b] * 2 if b in bk else f"[{t}]"
    if t.endswith("°"):
        b = t[:-1]
        v = bk.get(b)
        return "å" if v == "a" else (v or f"[{t}]")
    if t.endswith('"') or t.endswith("'"):
        b = t[:-1]
        v = bk.get(b)
        if v == "a":
            return "ä"
        if v == "o":
            return "ö"
        if v == "u":
            return "y"
        return v or f"[{t}]"
    return bk[t] if t in bk else f"[{t}]"


def load_runs(path: pathlib.Path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        k, v = s.split(":", 1)
        out[k.strip()] = v.strip().split()
    return out


def strip_diac(t: str) -> str:
    return t.rstrip("¯°\"'")


def main():
    errors = 0

    # --- SYSTEM 2 (img_265, 3-digit Swedish cipher 100-181) ---
    key2 = {}
    with (SYS2 / "key_sys2.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key2[row["code"].strip()] = row["plain"].strip()

    runs_a = load_runs(SYS2 / "blind_pass1_img265_reader_a.txt")
    runs_b = load_runs(SYS2 / "blind_pass1_img265_reader_b.txt")
    runs_f = load_runs(SYS2 / "transcription_img265.txt")
    dec2_exp = {}
    for line in (SYS2 / "decryption_img265.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        k, v = s.split(":", 1)
        dec2_exp[k.strip()] = v.strip()

    tot2 = 0
    for rk in ("R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"):
        ba = [strip_diac(t) for t in runs_a[rk]]
        bb = [strip_diac(t) for t in runs_b[rk]]
        bf = [strip_diac(t) for t in runs_f[rk]]
        tot2 += len(bf)
        if ba != bb or ba != bf:
            print(f"MISMATCH blind base codes in Sys2 {rk}")
            errors += 1
        rep = "".join(decode_sys2_tok(t, key2) for t in runs_f[rk])
        if rep != dec2_exp[rk]:
            print(f"MISMATCH Sys2 replay {rk}: got {rep!r} expected {dec2_exp[rk]!r}")
            errors += 1

    n_words2 = n_dec2 = n_holes2 = 0
    concat2 = {f"R{i}": [] for i in range(1, 9)}
    with (SYS2 / "reading_img265.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            n_words2 += 1
            wtoks = row["cipher_tokens"].split()
            concat2[row["run"]].extend(wtoks)
            rep_w = "".join(decode_sys2_tok(t, key2) for t in wtoks)
            if rep_w != row["decoded_from_key"]:
                print(f"MISMATCH Sys2 word {row['word_idx']}: got {rep_w!r} expected {row['decoded_from_key']!r}")
                errors += 1
            if row["status"] == "HOLE":
                n_holes2 += 1
                for t in wtoks:
                    if strip_diac(t) in key2:
                        print(f"ERROR: HOLE token {t} must NOT be in key_sys2.tsv")
                        errors += 1
            else:
                n_dec2 += 1
    for rk in concat2:
        if concat2[rk] != runs_f[rk]:
            print(f"MISMATCH Sys2 reading_img265.tsv tokens vs transcription in {rk}")
            errors += 1

    # --- SYSTEM 1 (img_037, 4-digit Höpken-Carleson nomenclator) ---
    key1 = {}
    with (HERE / "key_sys1.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            if row["status"].strip() != "W":
                print(f"ERROR: non-W entry in key_sys1.tsv: {row}")
                errors += 1
            key1[row["code"].strip()] = row["plain"].strip()

    spans037 = [s.strip().split() for s in (HERE / "transcription_img037.txt").read_text(encoding="utf-8").split("|")]
    dec1_exp = {}
    for line in (HERE / "decryption_img037.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        k, v = s.split(":", 1)
        dec1_exp[k.strip()] = v.strip()

    tot1 = ok1 = 0
    with (HERE / "reading_img037.tsv").open("r", encoding="utf-8") as f:
        for idx, row in enumerate(csv.DictReader(f, delimiter="\t"), 1):
            sp = spans037[idx - 1]
            tot1 += len(sp)
            w_ok = sum(1 for t in sp if t in key1)
            ok1 += w_ok
            rep = " ".join(key1[t] if t in key1 else f"[{t}]" for t in sp)
            if rep != row["replay_from_key_sys1"] or rep != dec1_exp[row["span_id"]]:
                print(f"MISMATCH Sys1 replay {row['span_id']}")
                errors += 1
            if int(row["w_resolved"]) != w_ok or int(row["n_tokens"]) != len(sp):
                print(f"MISMATCH Sys1 counts {row['span_id']}")
                errors += 1

    print(f"Target: #2241 (Höpken & Carleson, Constantinople 1738-1741, R0003592)")
    print(f"System 2 (img_265, 3-digit): {len(key2)} base letter codes; {tot2}/{tot2} (100.0%) blind two-reader match; {n_dec2}/{n_words2} ({100.0*n_dec2/n_words2:.1f}%) pure key_sys2 words + {n_holes2} holes")
    print(f"System 1 (img_037, 4-digit): {len(key1)} strictly W codes; {ok1}/{tot1} ({100.0*ok1/tot1:.1f}%) pure W tokens across {len(spans037)} bare spans")

    # Word-level verification of img_037 (reading_img037_words.tsv)
    words037_path = HERE / "reading_img037_words.tsv"
    if words037_path.exists():
        n_w1 = n_wt1 = n_h1 = 0
        concat1 = {f"S{i:02d}": [] for i in range(1, len(spans037) + 1)}
        with words037_path.open("r", encoding="utf-8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                wtoks = row["cipher_tokens"].split()
                concat1[row["span_id"]].extend(wtoks)
                raw = "".join(key1[t] if t in key1 else f"[{t}]" for t in wtoks)
                if raw != row["raw_replay"]:
                    print(f"MISMATCH Sys1 word {row['word_idx']}: got {raw!r} expected {row['raw_replay']!r}")
                    errors += 1
                cl = row["class"].strip()
                if cl == "W":
                    n_w1 += 1
                elif cl == "W_typo":
                    n_wt1 += 1
                elif cl == "HOLE":
                    n_h1 += 1
                else:
                    print(f"ERROR unknown class {cl!r} on Sys1 word {row['word_idx']}")
                    errors += 1
        for idx, sp in enumerate(spans037, 1):
            sid = f"S{idx:02d}"
            if concat1[sid] != sp:
                print(f"MISMATCH Sys1 reading_img037_words.tsv tokens vs transcription in {sid}")
                errors += 1
        n_tot1 = n_w1 + n_wt1 + n_h1
        print(f"System 1 (img_037, word-level): {n_w1}/{n_tot1} ({100.0*n_w1/n_tot1:.1f}%) strict W words [W={n_w1}, W_typo={n_wt1}, HOLE={n_h1}]")

    # Deterministic Swedish lexicon control on System 2 (sv.json.gz)
    lex_path = REPO_ROOT / "lang" / "lexicons" / "sv.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            lex = set(json.load(f))

        def score_bk(bk):
            tc = tl = 0
            for rk in ("R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"):
                s = "".join(decode_sys2_tok(t, bk) for t in runs_f[rk] if strip_diac(t) in bk)
                s = s.replace("å", "a").replace("ä", "a").replace("ö", "o")
                n = len(s)
                cov = [False] * n
                for i in range(n):
                    for j in range(i + 4, min(n + 1, i + 25)):
                        if s[i:j] in lex:
                            for m in range(i, j):
                                cov[m] = True
                tc += sum(cov)
                tl += n
            return tc / tl

        real = score_bk(key2)
        codes = sorted(key2.keys())
        vals = [key2[c] for c in codes]
        rng = random.Random(20261210)
        ctrls = []
        for _ in range(1000):
            sh = vals[:]
            rng.shuffle(sh)
            ctrls.append(score_bk(dict(zip(codes, sh))))
        mc = sum(ctrls) / len(ctrls)
        sd = (sum((x - mc) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
        bc = max(ctrls)
        ge = sum(1 for x in ctrls if x >= real)
        z = (real - mc) / sd if sd else 0.0
        print(f"System 2 Swedish lexicon control (sv.json.gz, len>=4): real={real:.4f}, 1000 shuffles mean={mc:.4f} ± {sd:.4f}, best={bc:.4f}, >=real={ge}/1000, z={z:.2f}")

    if errors:
        print(f"FAILED with {errors} error(s).")
        sys.exit(1)
    print("OK: 0 mismatches.")


if __name__ == "__main__":
    main()
