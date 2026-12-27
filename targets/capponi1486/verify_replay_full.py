#!/usr/bin/env python3
"""Deterministic replay and matched-control verifier for the full 4-page transcription of capponi1486 (pos_030-033).

Verifies:
  1. key_full.tsv has 0 context-inferred entries (every entry is 'gloss' or 'gabbrielli_key21').
  2. transcription_full.txt (79 cipher lines, 4,981 tokens) replays through key_full.tsv to match
     decryption_full_pos_030.txt .. decryption_full_pos_033.txt with 0 mismatches.
  3. 200-permutation Italian anchor matched control across the full 4-page cipher stream.
"""

import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

UNVALUED = {
    "UNK": "[?]",
    "S_K": "[S_K]",
    "S_EF": "[S_EF]",
    "S_OBAR_DEG": "[S_OBAR_DEG]",
    "S_ODOT": "[S_ODOT]",
    "S_BPLUS": "[S_BPLUS]",
    "S_OCURL": "[S_OCURL]",
    "S_NOM5": "[S_NOM5]",
}

IT_ANCHORS = [
    "questo", "questa", "perche", "danari", "lorenzo", "milano", "napoli",
    "pitigliano", "quindeci", "ascanio", "monsignore", "compromeso", "alesandria",
    "gianiacopo", "mirandola", "faenza", "piombino", "bagnuolo", "pontano",
    "esercito", "prouigionati", "squadre", "carestia", "dificulta", "obseruare",
    "promectono", "altrimenti", "bisogna", "uolenteri", "dibatito", "contracto",
    "conditione", "inteligentia", "uescouo", "cardinale", "fanteria", "flusso",
    "indispositione", "riferito", "aconsentire", "aspecti", "martedi", "baroni",
    "disegni", "bonbarda", "cerbaia", "parere", "citadino", "antonio", "giorgio",
]


def load_key(path):
    key = {}
    non_ext = 0
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            parts = s.split("\t")
            if len(parts) < 3:
                raise ValueError(f"key_full.tsv line {lineno}: expected >=3 columns")
            tok, val, src = parts[0], parts[1], parts[2]
            if src not in ("gloss", "gabbrielli_key21"):
                non_ext += 1
            key[tok] = "" if val == "NULL" else val
    return key, non_ext


def decode_tokens(key, toks):
    out = []
    for t in toks:
        if t in key:
            out.append(key[t])
        elif t in UNVALUED:
            out.append(UNVALUED[t])
        else:
            out.append(f"<{t}>")
    return "".join(out)


def anchor_hits(text):
    return sum(1 for a in IT_ANCHORS if a in text)


def main():
    mismatches = 0
    key, non_ext = load_key(os.path.join(HERE, "key_full.tsv"))
    print(f"key_full.tsv: {len(key)} entries (incl. 3 nulls), context-inferred={non_ext}")
    if non_ext != 0:
        mismatches += non_ext

    by_page = {}
    all_toks = []
    with open(os.path.join(HERE, "transcription_full.txt"), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            lid, tstr = s.split("\t", 1)
            toks = tstr.split()
            page = lid[:7]
            by_page.setdefault(page, []).append((lid, toks))
            all_toks.extend(toks)

    total_lines = 0
    full_decoded = []
    for page in ("pos_030", "pos_031", "pos_032", "pos_033"):
        rows = by_page.get(page, [])
        dec_path = os.path.join(HERE, f"decryption_full_{page}.txt")
        expected = {}
        with open(dec_path, encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s or s.startswith("#"):
                    continue
                lid, val = s.split("\t", 1)
                expected[lid] = val
        if len(rows) != len(expected):
            print(f"LINE COUNT MISMATCH on {page}: trans={len(rows)} vs dec={len(expected)}")
            mismatches += 1
        for lid, toks in rows:
            got = decode_tokens(key, toks)
            exp = expected.get(lid)
            if got != exp:
                print(f"REPLAY MISMATCH {lid}: got={got!r} exp={exp!r}")
                mismatches += 1
            full_decoded.append(got)
            total_lines += 1

    mapped = sum(1 for t in all_toks if t in key)
    joined = "".join(full_decoded)
    real_hits = anchor_hits(joined)

    # 200-permutation matched control permuting single-letter homophone values across cipher signs
    rng = random.Random(1486)
    alpha_toks = [t for t, v in key.items() if len(v) == 1]
    alpha_vals = [key[t] for t in alpha_toks]
    ctrl_scores = []
    for _ in range(200):
        perm = list(alpha_vals)
        rng.shuffle(perm)
        ckey = dict(key)
        for t, v in zip(alpha_toks, perm):
            ckey[t] = v
        cjoined = decode_tokens(ckey, all_toks)
        ctrl_scores.append(anchor_hits(cjoined))

    mean = sum(ctrl_scores) / len(ctrl_scores)
    var = sum((x - mean) ** 2 for x in ctrl_scores) / len(ctrl_scores)
    std = math.sqrt(var) if var > 0 else 1e-6
    z = (real_hits - mean) / std
    ge = sum(1 for x in ctrl_scores if x >= real_hits)

    print(
        f"transcription_full.txt: {total_lines} lines, {len(all_toks)} tokens "
        f"({mapped}/{len(all_toks)} = {100.0 * mapped / len(all_toks):.2f}% mapped)"
    )
    print(
        f"Italian anchor control (n=200): real={real_hits}/{len(IT_ANCHORS)} "
        f"vs ctrl mean={mean:.2f} max={max(ctrl_scores)} z={z:+.2f} ge={ge}/200"
    )
    print(f"MISMATCHES: {mismatches}")
    sys.exit(0 if mismatches == 0 and ge == 0 else 1)


if __name__ == "__main__":
    main()
