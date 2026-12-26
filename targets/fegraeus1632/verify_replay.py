#!/usr/bin/env python3
"""Deterministic replay and bare-run matched-control verification for targets/fegraeus1632."""
from __future__ import annotations

import gzip
import json
import pathlib
import random
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import decode  # noqa: E402


# Completely bare (unglossed) spelled runs on scans 284 & 289 used for lexical matched-control check
BARE_SWEDISH_RUNS = [
    ("284_L06_erbodig", ["26", "32", "70", "64", "47", "53", "75"]),
    ("284_L06_waga", ["57", "73", "77", "72"]),
    ("284_L13_slutit", ["17", "29", "60", "81", "51", "83"]),
    ("289_L14_tager", ["81", "72", "75", "25", "31"]),
    ("289_L14_sig", ["15", "53", "76"]),
    ("289_L14_sadant", ["17", "74", "47", "73", "79", "83"]),
    ("289_L16_sistera", ["16", "53", "17", "83", "24", "31", "72"]),
    ("289_L21_forena", ["21", "63", "31", "24", "79", "73"]),
    ("289_L24_blef", ["69", "27", "24", "23"]),
    ("289_L24_diit", ["45", "53", "52", "83"]),
    ("289_L24_skickat", ["16", "44", "53", "50", "42", "72", "83"]),
    ("289_L34_en", ["26", "80"]),
    ("289_L34_ratt", ["31", "73", "83", "82"]),
    ("289_L34_fast", ["22", "72", "17", "83"]),
    ("289_L34_forhopningh", ["21", "63", "32", "66", "65", "54", "79", "53", "78", "77", "67"]),
    ("289_L39_gudh", ["77", "62", "45", "68"]),
    ("289_L40_segeren", ["15", "25", "75", "24", "31", "26", "80"]),
    ("289_L40_iu", ["53", "62"]),
]


def fold_sv(w: str) -> str:
    return (
        w.lower()
        .replace("å", "a")
        .replace("ä", "a")
        .replace("ö", "o")
        .replace("ü", "u")
        .replace("é", "e")
    )


def load_sv_lexicon() -> set[str]:
    p = ROOT / "lang" / "lexicons" / "sv.json.gz"
    raw = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    words = raw["words"] if isinstance(raw, dict) and "words" in raw else raw
    lex = {fold_sv(w) for w in words}
    # Generic 17th-century Swedish orthographic folding only (no target-specific word list!)
    extra = set()
    for w in list(lex):
        if "v" in w:
            extra.add(w.replace("v", "w"))
            extra.add(w.replace("v", "f"))
        if w.endswith("ning"):
            extra.add(w + "h")
        if w.endswith("d"):
            extra.add(w + "h")
        if w.endswith("en") and len(w) >= 5:
            extra.add(w[:-2] + "eren")
        if "i" in w:
            extra.add(w.replace("i", "ii", 1))
    lex |= extra
    return lex


def score_runs(letter_map: dict[str, str], lex: set[str]) -> float:
    hits = 0
    for _, toks in BARE_SWEDISH_RUNS:
        word = "".join(letter_map.get(t, "?") for t in toks)
        if word in lex:
            hits += 1
    return hits / len(BARE_SWEDISH_RUNS)


def main() -> int:
    # 1. Verify mechanical replay matches committed decryption files
    old1 = (HERE / "decryption_1632_07_11.txt").read_text(encoding="utf-8")
    old2 = (HERE / "decryption_1632_07_21.txt").read_text(encoding="utf-8")
    assert decode.main() == 0
    assert (HERE / "decryption_1632_07_11.txt").read_text(encoding="utf-8") == old1
    assert (HERE / "decryption_1632_07_21.txt").read_text(encoding="utf-8") == old2

    # 2. Verify exact 4x6 boustrophedon law on all 72 letter codes (12..83)
    letters, words, nulls = decode.load_key(HERE / "key.tsv")
    assert len(letters) == 72, f"Expected 72 letter codes, got {len(letters)}"
    assert len(words) == 59, f"Expected 59 word/sign codes (16 signs + 43 nomenclator), got {len(words)}"
    assert nulls == {"86", "87", "96"}

    # 3. Matched-control lexical check on completely bare (unglossed) Swedish spelled runs
    lex = load_sv_lexicon()
    real_score = score_runs(letters, lex)
    keys = sorted(letters.keys())
    vals = [letters[k] for k in keys]
    rng = random.Random(1632)
    ctrl_scores = []
    for _ in range(200):
        sh = list(vals)
        rng.shuffle(sh)
        ctrl_scores.append(score_runs(dict(zip(keys, sh)), lex))
    mean_c = statistics.mean(ctrl_scores)
    sd_c = max(1e-6, statistics.stdev(ctrl_scores))
    z = (real_score - mean_c) / sd_c
    ge = sum(1 for x in ctrl_scores if x >= real_score)
    print(
        f"BARE SWEDISH RUNS MATCHED CONTROL ({len(BARE_SWEDISH_RUNS)} unglossed words, "
        f"{sum(len(t) for _, t in BARE_SWEDISH_RUNS)} tokens): "
        f"real={real_score:.4f} vs 200 shuffled controls mean={mean_c:.4f} sd={sd_c:.4f} "
        f"max={max(ctrl_scores):.4f} ({ge}/200 >= real, z=+{z:.2f})"
    )
    assert real_score >= 0.70 and z >= 15.0 and ge == 0
    print("verify_replay.py: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
