#!/usr/bin/env python3
"""100% blind de17 cryptanalysis of Fabian von Fersen's June 1677 dispatches from Malmö (R0003389).
Grind 1A: Train strictly on 4 June 1677 (#5786: 369R, 370, 371), freeze key, test on held-out 9 June 1677 (#5787: 367R, 368L)
against 1,000 random permutations (seed 20261209).
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

ROT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROT))
from chiffer import ngram, solvers  # noqa: E402

AVSKRIFT = ROT / "data/cache/sverige/malmo_1677_1679/avskrift/fersen_A.tsv"
OUT_DIR = ROT / "rapporter/malmo_1677_1679"
MAX_LETTER = 127


def load_lines(path: Path, allowed_pages: set[str]):
    rows = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            p = row["page"].strip()
            if p not in allowed_pages:
                continue
            rows.append((p, row["line"].strip(), row["tokens"].strip()))
    return rows


def extract_low_tokens(rows, max_letter=MAX_LETTER):
    low = []
    for _, _, tok_str in rows:
        cleaned = re.sub(r"\[[^\]]*\]", " ", tok_str)
        for m in re.findall(r"\b(\d+)\b", cleaned):
            v = int(m)
            if v <= max_letter:
                low.append(v)
    return low


def worker(args):
    seq, n_sym, seed, restarter, iters, kl_w = args
    m = ngram.ladda("de17", 5)
    r = solvers.los("homofon", seq, n_sym, m, seed=seed, restarter=restarter, iterationer=iters, kl_vikt=kl_w)
    return seed, float(r.bpt), r.nyckel["symbol_till_bokstav"]


def decode_row(tok_str: str, key: dict[int, str]) -> str:
    out = []
    # Tokenize keeping [PLAIN: ...] intact
    for part in re.split(r"(\[[^\]]*\])", tok_str):
        if part.startswith("["):
            out.append(" " + part + " ")
        else:
            buf = []
            for m in re.findall(r"\b(\d+)\b", part):
                v = int(m)
                if v in key:
                    buf.append(key[v].lower())
                else:
                    buf.append(f"<{v}>")
            if buf:
                out.append("".join(buf))
    return "".join(out).strip()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    train_rows = load_lines(AVSKRIFT, {"369R", "370", "371"})
    hold_rows = load_lines(AVSKRIFT, {"367R", "368L"})

    train_low = extract_low_tokens(train_rows)
    hold_low = extract_low_tokens(hold_rows)
    vocab = sorted(set(train_low))
    sym2id = {s: i for i, s in enumerate(vocab)}
    id2sym = {i: s for i, s in enumerate(vocab)}
    seq_ids = np.array([sym2id[x] for x in train_low], dtype=np.int32)

    print(f"Train (4 June 1677, #5786): {len(train_low)} low tokens, {len(vocab)} unique codes <= {MAX_LETTER}")
    print(f"Held-out (9 June 1677, #5787): {len(hold_low)} low tokens")

    tasks = [(seq_ids, len(vocab), 20261209 + i, 4, 120000, 1.5 if i % 2 == 0 else 2.2) for i in range(8)]
    with ProcessPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(worker, tasks))

    results.sort(key=lambda x: x[1])
    best_seed, best_bpt, best_map = results[0]
    print("\n=== BLIND de17 ANNEALING (TRAIN ONLY: 4 June 1677) ===")
    for s, b, _ in results:
        print(f"  seed={s}  train_bpt={b:.4f}")

    m = ngram.ladda("de17", 5)
    alf = m.alfabet
    key = {}
    items = best_map.items() if isinstance(best_map, dict) else enumerate(best_map)
    for sid, ch in items:
        code = id2sym[int(sid)]
        key[code] = alf[int(ch)] if isinstance(ch, (int, np.integer)) else str(ch)

    # Print key sorted by code to spot structure/matrix!
    print("\n=== RECONSTRUCTED BLIND KEY (code -> letter) ===")
    for c in sorted(key):
        print(f"{c:3d}={key[c]}", end=" ")
    print("\n")

    # Strict held-out evaluation on 9 June 1677 (#5787)
    hold_dec = [key[x] for x in hold_low if x in key]
    hold_str = "".join(hold_dec)
    obs_bpt = float(m.bpt(m.koda(hold_str)))
    cov = len(hold_dec) / len(hold_low)

    rng = np.random.default_rng(20261209)
    sorted_codes = sorted(key.keys())
    vals = [key[c] for c in sorted_codes]
    null_bpts = []
    for _ in range(1000):
        idx = rng.permutation(len(vals))
        pk = {sorted_codes[i]: vals[idx[i]] for i in range(len(sorted_codes))}
        s_null = "".join(pk[x] for x in hold_low if x in pk)
        null_bpts.append(float(m.bpt(m.koda(s_null))))
    null_arr = np.array(null_bpts)
    z = float((null_arr.mean() - obs_bpt) / null_arr.std())
    beaten = int((obs_bpt < null_arr).sum())

    print("=== STRICT HELD-OUT TEST: 9 JUNE 1677 (#5787, NEVER SEEN IN TRAINING) ===")
    print(f"Coverage: {len(hold_dec)}/{len(hold_low)} ({cov*100:.1f}%)")
    print(f"Observed de17 bpt: {obs_bpt:.4f}")
    print(f"1,000 random key permutations: {null_arr.mean():.4f} ± {null_arr.std():.4f} (min={null_arr.min():.4f})")
    print(f"HELD-OUT Z-SCORE: z = +{z:.2f}  ({beaten}/1,000 beaten!)")

    # Save key and full raw decodings
    with open(OUT_DIR / "fersen_blind_train_key.json", "w", encoding="utf-8") as f:
        json.dump(
            {
                "best_seed": best_seed,
                "train_bpt": best_bpt,
                "heldout_cov": cov,
                "heldout_bpt": obs_bpt,
                "heldout_null_mean": float(null_arr.mean()),
                "heldout_null_sd": float(null_arr.std()),
                "heldout_null_min": float(null_arr.min()),
                "heldout_z": z,
                "heldout_beaten": beaten,
                "key": {str(k): v for k, v in sorted(key.items())},
            },
            f,
            indent=2,
            ensure_ascii=False,
        )

    print("\n=== HELD-OUT DECODE: 9 JUNE 1677 (#5787, 367R + 368L) ===")
    for p, ln, tok_str in hold_rows:
        print(f"{p} {ln}: {decode_row(tok_str, key)}")

    print("\n=== TRAIN DECODE SAMPLE: 4 JUNE 1677 (#5786, 369R + 370 L01..L20 + 371) ===")
    for p, ln, tok_str in train_rows[:25]:
        print(f"{p} {ln}: {decode_row(tok_str, key)}")
    print("...")
    for p, ln, tok_str in train_rows[-10:]:
        print(f"{p} {ln}: {decode_row(tok_str, key)}")


if __name__ == "__main__":
    main()
