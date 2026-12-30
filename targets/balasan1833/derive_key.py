#!/usr/bin/env python3
"""Deterministic verification of Physician Balasan's key sheet (Matenadaran MS 3609, f. 49b, 1833).

Verifies that:
  1. key.tsv encodes all 39 Armenian letters (Ա..Ֆ) in exact alphabetical order across 13 triads
     (b01-b39), with zero duplicate plaintext values (correcting the duplicate 'Ճ' typo at pos 25
     in Manukyan & Harutyunyan 2018 p. 220 to 'չ').
  2. All 38 cipher signs occurring in cipher.txt map cleanly via key.tsv.
  3. The key's Classical Armenian 4-gram LM score on the bundled Agathangelos reference corpus
     (corpus_grabar.txt.gz) beats 1,000 random 38-sign shuffles (0/1,000 >= key).

Usage:
  python3 derive_key.py                 # run key-sheet verification + 1,000-trial LM check
  python3 derive_key.py --check         # exit non-zero on any discrepancy
"""
import argparse
import pathlib
import random
import sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
from control import CharLM, load_cipher, load_key, decode_text, read_corpus, CORPUS_DEFAULT

EXPECTED_ORDER = list("աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփքևօֆ")


def main():
    ap = argparse.ArgumentParser(description="Verify Balasan 1833 39-sign key sheet and LM separation")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--corpus", type=pathlib.Path, default=CORPUS_DEFAULT)
    args = ap.parse_args()

    key = load_key()
    ids = [f"b{i:02d}" for i in range(1, 40)]
    vals = [key.get(cid) for cid in ids]
    order_ok = (vals == EXPECTED_ORDER)
    uniq_ok = (len(set(vals)) == 39)

    lines = load_cipher()
    used = sorted({t.rstrip("^") for toks in lines for t in toks if t != "/" and not t.startswith("{")})
    cov_ok = all(s in key for s in used)

    corpus_text = read_corpus(args.corpus)
    lm = CharLM(corpus_text)
    base_sc = lm.score(decode_text(lines, key))
    used_vals = [key[s] for s in used]
    rng = random.Random(1833)
    ge = 0
    best_r = -1e9
    for _ in range(1000):
        perm = list(used_vals)
        rng.shuffle(perm)
        sc = lm.score(decode_text(lines, dict(zip(used, perm))))
        if sc > best_r:
            best_r = sc
        if sc >= base_sc:
            ge += 1

    print(f"Key sheet size: {len(key)} signs (13 triads); exact Armenian order Ա..Ֆ: {order_ok}; unique: {uniq_ok}")
    print(f"Position 19 (b19): {key.get('b19')} | Position 25 (b25): {key.get('b25')} (corrects p. 220 duplicate 'Ճ')")
    print(f"Observed signs in cipher.txt: {len(used)}/39 (all mapped: {cov_ok})")
    print(f"4-gram LM check (1,000 shuffles): key {base_sc:.4f} vs best random {best_r:.4f} ({ge}/1000 >= key)")
    if args.check:
        if not (order_ok and uniq_ok and cov_ok and ge == 0):
            print("ERROR: key sheet verification failed", file=sys.stderr)
            sys.exit(1)
        print("CHECK OK: MS 3609 f. 49b 39-sign key sheet and LM separation verified.")


if __name__ == "__main__":
    main()
