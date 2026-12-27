#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #7225 (figaro1899jul01, Caesar -5).

Evaluates the printed Le Figaro personal notice 'P.' of 1 July 1899 (38 enciphered letters
'Ywnsviiyjxiivwjxyiif Gwzcxjw nyzyatnwyjr.' + clear 'P.') strictly against the frozen external
French 4-gram character language model lang/cache/fr-modern.o4.ns.npy:
  - Full 38-letter verbatim ciphertext (preserving all three 'ii' -> 'dd' separators):
      - All 26 Caesar shifts exhaustive sweep (rank #1/26, gap over #2)
      - Ctrl 1a: 5,000 shuffled ciphertexts under fixed Caesar -5
      - Ctrl 1b: 5,000 random 26-letter monoalphabetic keys on original ciphertext
      - Ctrl 1c: 5,000 shuffled ciphertexts taking max over all 26 Caesar shifts (look-elsewhere)
  - Secondary sensitivity check excluding the three 'ii' separators (32 letters):
      - All 26 Caesar shifts + Ctrl 1a / 1b / 1c (5,000 trials each)

Usage:
  python control.py [path/to/cyphersolver_repo]
"""
from __future__ import annotations

import json
import random
import statistics
import sys
import time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def find_repo_dir() -> Path:
    cands = [
        HERE.parent.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
    for c in cands:
        if (c / "lang" / "cache" / "fr-modern.o4.ns.npy").is_file():
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need lang/cache/fr-modern.o4.ns.npy); pass its path as argv[1]."
    )


def load_cipher_letters() -> str:
    letters = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        ln = ln.strip()
        if ln.startswith("L") and ":" in ln:
            rest = ln.split(":", 1)[1]
            for tok in rest.split():
                if len(tok) == 1 and "a" <= tok.lower() <= "z":
                    letters.append(tok.lower())
    return "".join(letters)


def score_fr4(arr: np.ndarray, lp: np.ndarray) -> float:
    idx = ((arr[:-3] * 26 + arr[1:-2]) * 26 + arr[2:-1]) * 26 + arr[3:]
    return float(lp[idx].mean())


def run_block(ct_str: str, lp: np.ndarray, seed: int) -> dict:
    ct = np.array([ord(c) - 97 for c in ct_str], dtype=np.int32)
    shift_scores = [(s, score_fr4((ct - s) % 26, lp)) for s in range(26)]
    shift_scores.sort(key=lambda x: x[1], reverse=True)
    obs = score_fr4((ct - 5) % 26, lp)
    rank = [s for s, _ in shift_scores].index(5) + 1
    second_s, second_sc = (shift_scores[1] if shift_scores[0][0] == 5 else shift_scores[0])

    rng = np.random.default_rng(seed)
    n_trials = 5000

    # Ctrl 1a: shuffled CT under fixed Caesar -5
    c1a = np.empty(n_trials, dtype=np.float64)
    for t in range(n_trials):
        sh = rng.permutation(ct)
        c1a[t] = score_fr4((sh - 5) % 26, lp)

    # Ctrl 1b: random 26-letter monoalphabetic keys
    c1b = np.empty(n_trials, dtype=np.float64)
    for t in range(n_trials):
        perm = rng.permutation(26).astype(np.int32)
        c1b[t] = score_fr4(perm[ct], lp)

    # Ctrl 1c: look-elsewhere max over all 26 shifts on shuffled CTs
    c1c = np.empty(n_trials, dtype=np.float64)
    for t in range(n_trials):
        sh = rng.permutation(ct)
        c1c[t] = max(score_fr4((sh - s) % 26, lp) for s in range(26))

    def summarize(arr: np.ndarray) -> dict:
        m = float(arr.mean())
        sd = float(arr.std())
        mx = float(arr.max())
        ex = int((arr >= obs).sum())
        return {
            "n": n_trials,
            "mean": round(m, 6),
            "sd": round(sd, 6),
            "max": round(mx, 6),
            "exceedances": ex,
            "z": round((obs - m) / sd, 3),
            "p_upper_bound": round((ex + 1) / (n_trials + 1), 6),
        }

    pt = "".join(chr((int(c) - 5) % 26 + 97) for c in ct)
    return {
        "length": len(ct_str),
        "plaintext_continuous": pt,
        "observed_fr4_per_4g": round(obs, 6),
        "rank_among_26_shifts": rank,
        "second_best_shift": {
            "shift": int(second_s),
            "score": round(float(second_sc), 6),
            "gap": round(obs - float(second_sc), 6),
        },
        "ctrl_1a_shuffled_ct_fixed_shift5": summarize(c1a),
        "ctrl_1b_random_mono_keys": summarize(c1b),
        "ctrl_1c_shuffled_ct_max_26_shifts": summarize(c1c),
    }


def main() -> int:
    t0 = time.time()
    repo = find_repo_dir()
    lp = np.load(repo / "lang" / "cache" / "fr-modern.o4.ns.npy").astype(np.float64)

    ct_full = load_cipher_letters()
    assert ct_full == "ywnsviiyjxiivwjxyiifgwzcxjwnyzyatnwyjr", f"Unexpected CT: {ct_full}"
    ct_no_ii = ct_full.replace("ii", "")
    assert len(ct_full) == 38 and len(ct_no_ii) == 32

    b_full = run_block(ct_full, lp, seed=7225)
    b_no_ii = run_block(ct_no_ii, lp, seed=7226)

    res = {
        "catalogue_id": 7225,
        "target": "figaro1899jul01",
        "key": "Caesar shift -5 (cipher c -> plain (c - 5) mod 26)",
        "external_model": "lang/cache/fr-modern.o4.ns.npy (order-4 French char LM, no spaces)",
        "full_38_letters": b_full,
        "excluding_ii_32_letters": b_no_ii,
        "verdict": "pass"
        if (
            b_full["rank_among_26_shifts"] == 1
            and b_full["ctrl_1b_random_mono_keys"]["exceedances"] == 0
            and b_full["ctrl_1b_random_mono_keys"]["z"] >= 3.5
        )
        else "fail",
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (HERE / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0 if res["verdict"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
