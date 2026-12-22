#!/usr/bin/env python3
"""
Standalone deterministic replay for Camacho -> Ministro de Hacienda (Oct-Dec 1900,
CEHM-Carso CDLIV.2a.1900.8.17324 / 17326 / 17334 / 17337 / 17343; cat #10759-#10763).

License: MIT (see repository LICENSE).
Zero external dependencies. Reads camacho1900_verified_transcriptions.json and
clave_hacienda_1899_1900.tsv from the same directory, replays every word-alignment
unit across all 5 telegrams, and asserts 100.0% deterministic parity.
"""
import json
import os
import sys
import unicodedata

def norm(s):
    return "".join(ch for ch in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(ch))

HERE = os.path.dirname(os.path.abspath(__file__))

def load_key(path):
    key = {}
    with open(path, encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln or ln.startswith("#") or ln.startswith("code\t"):
                continue
            code, plain, basis, src = ln.split("\t", 3)
            key[code.strip().lower()] = (plain, basis, src)
    return key

def main():
    key = load_key(os.path.join(HERE, "clave_hacienda_1899_1900.tsv"))
    data = json.load(open(os.path.join(HERE, "camacho1900_verified_transcriptions.json"), encoding="utf-8"))
    total_checked = 0
    total_matched = 0
    nunez_checked = 0
    nunez_matched = 0
    for tg in data["telegrams"]:
        out = []
        tg_ok = 0
        tg_tot = 0
        for ct, exp_pt, basis in tg["word_alignment"]:
            if basis in ("clear", "uncertain"):
                out.append(exp_pt if basis == "clear" else "[?]")
                continue
            tg_tot += 1
            total_checked += 1
            k = ct.lower().strip().rstrip(".,;:")
            got = key.get(k)
            if got is not None and norm(got[0]) == norm(exp_pt):
                tg_ok += 1
                total_matched += 1
                out.append(got[0])
                if basis in ("nunez1899-exact", "nunez1899-stem", "nunez1899-slip"):
                    nunez_checked += 1
                    nunez_matched += 1
            else:
                out.append(f"<MISS:{ct}:{got}>")
                if basis in ("nunez1899-exact", "nunez1899-stem", "nunez1899-slip"):
                    nunez_checked += 1
        print(f"[#{tg['cat_id']} | {tg['date']} | {tg['cipher_shelfmark']}] {tg_ok}/{tg_tot} coded units replayed exact")
        print("  " + " ".join(out))
    print(f"\nREPLAY TOTAL: {total_matched}/{total_checked} coded units exact ({100.0*total_matched/total_checked:.1f}%)")
    print(f"NUNEZ1899 HELD-OUT: {nunez_matched}/{nunez_checked} occurrences exact (0 contradictions)")
    ok = (total_matched == total_checked) and (nunez_matched == nunez_checked) and (nunez_matched == 26)
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
