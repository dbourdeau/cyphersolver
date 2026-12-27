#!/usr/bin/env python3
"""Deterministic replay and Danish lexicon matched-control verification for targets/galt1624."""
from __future__ import annotations

import gzip
import json
import pathlib
import random
import re
import statistics

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(path: pathlib.Path) -> tuple[dict[str, str], dict[str, str]]:
    kv: dict[str, str] = {}
    kinds: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("sign_code\t"):
            continue
        parts = line.split("\t")
        if len(parts) >= 3:
            kv[parts[0].strip()] = parts[1].strip()
            kinds[parts[0].strip()] = parts[2].strip()
    return kv, kinds


def load_da_lexicon() -> set[str]:
    p = ROOT / "lang" / "lexicons" / "da.json.gz"
    raw = json.loads(gzip.open(p, "rt", encoding="utf-8").read())
    words = raw.keys() if isinstance(raw, dict) else raw
    return {w.lower() for w in words if isinstance(w, str) and len(w) >= 3}


def main() -> int:
    kv, kinds = load_key(HERE / "key.tsv")
    lines = [
        ln
        for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    dec_lines = ["# Deterministic mechanical decryption of transcription.txt using key.tsv", ""]
    tot = mapped = 0
    letter_words: list[list[str]] = []

    # Rejoin hyphenated line-wrap words (=) for clean word-level matched control
    carry: list[str] = []
    for ln in lines:
        lid, body = ln.split("\t", 1)
        out = []
        for w in body.split():
            if w.startswith("{") and w.endswith("}"):
                out.append(w[1:-1])
                carry = []
                continue
            m = re.match(r"^(.+?)([.,;:!=]*)$", w)
            core, punct = (m.group(1), m.group(2)) if m else (w, "")
            parts = core.split("-")
            dw = []
            cur_letters: list[str] = list(carry)
            carry = []
            pure_letter_word = True
            for s in parts:
                tot += 1
                v = kv.get(s)
                if v is not None:
                    mapped += 1
                    if v == "NULL":
                        continue
                    elif len(v) > 1:
                        dw.append(f"<{v}>")
                        pure_letter_word = False
                    else:
                        dw.append(v)
                        cur_letters.append(s)
                else:
                    dw.append(f"[{s}]")
                    pure_letter_word = False
            out.append("".join(dw) + punct)
            if "=" in punct and pure_letter_word:
                carry = cur_letters
            elif pure_letter_word and len(cur_letters) >= 3:
                letter_words.append(cur_letters)
        dec_lines.append(f"{lid}\t{' '.join(out)}")

    (HERE / "decryption.txt").write_text("\n".join(dec_lines) + "\n", encoding="utf-8")
    print(f"Key signs: {len(kv)} | Bare signs mapped: {mapped}/{tot} ({mapped/tot:.2%})")
    assert len(kv) == 33
    assert mapped == 599 and tot == 599

    # Matched-control lexical check on ALL completely bare letter-spelled Danish words against lang/lexicons/da.json.gz
    lex = load_da_lexicon()
    letter_signs = sorted({s for w in letter_words for s in w})
    vals = [kv[s] for s in letter_signs]

    def norm_da17(w: str) -> set[str]:
        cands = {w, w.replace("u", "v"), w.replace("aa", "å"), w.replace("o", "ø"), w.replace("aa", "å").replace("u", "v")}
        return cands

    def score(mp: dict[str, str]) -> float:
        hits = 0
        for w in letter_words:
            s = "".join(mp[c] for c in w)
            if any(c in lex for c in norm_da17(s)):
                hits += 1
        return hits / len(letter_words)

    real_s = score({s: kv[s] for s in letter_signs})
    rng = random.Random(1624)
    ctrls = []
    for _ in range(200):
        sh = list(vals)
        rng.shuffle(sh)
        ctrls.append(score(dict(zip(letter_signs, sh))))
    mean_c = statistics.mean(ctrls)
    sd_c = max(1e-6, statistics.stdev(ctrls))
    z = (real_s - mean_c) / sd_c
    ge = sum(1 for x in ctrls if x >= real_s)
    print(
        f"BARE DA WORD MATCHED CONTROL ({len(letter_words)} completely bare Danish words, "
        f"{sum(len(w) for w in letter_words)} signs): real={real_s:.4f} vs 200 shuffled controls "
        f"mean={mean_c:.4f} sd={sd_c:.4f} max={max(ctrls):.4f} ({ge}/200 >= real, z=+{z:.2f})"
    )
    assert real_s >= 0.45 and ge == 0 and z >= 15.0
    print("verify_replay.py: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
