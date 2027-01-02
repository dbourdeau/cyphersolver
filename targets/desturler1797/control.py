#!/usr/bin/env python3
"""Non-circular negative control for De Sturler's 1796-1797 Berlin cipher (desturler1797).

Uses ONLY genuinely external repository language resources (lang/lm.py 'fr-1600-letters' character
language model and lang/lexicons/fr.json.gz period French lexicon) — zero target-derived word lists.

Controls run (fixed seed 1797, N = 2000 random trials):
  1. Spelling table row permutation on Dispatch N° 92 spelled words alone (3 distinct runs, 24 letters):
     Permutes the 24 alphabet letters across the 24 homophone triples (7/31/55 .. 30/54/78) while
     preserving the 3-column +24 structure, scoring decoded runs with lang/lm.py ('fr-1600-letters').
  2. Spelling table row permutation on Dispatch N° 92 + inv. 252 scan 0352 worked example Dresden
     (4 distinct runs, 31 letters): same 24-row permutation control including the worked example.
  3. Spelling table row permutation inside the four spelled-word French sentence frames of Dispatch N° 92
     (L06, L08, L13, L14): tests how well the decoded spelled runs fit their clear French prose context
     under lang/lm.py ('fr-1600-letters'). Also reports external fr.json.gz lexicon coverage across all
     35 resolved cipher words (proper nouns and German surnames naturally fall outside a French word list).

Run from anywhere inside the repository:
    python3 targets/desturler1797/control.py
"""
import gzip
import importlib.util
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("desturler1797_decode", HERE / "decode.py")
dec = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dec)

LETTERS = list("abcdefghiklmnopqrstuvxyz")  # 24-letter French alphabet (I/J and V/W merged)
WORKED_EXAMPLE = "10.71.35.24.34.59.19"     # Dresden, inv. 252 scan 0352
TRIALS = 2000
SEED = 1797


def build_spelling(letter_order):
    tbl = {}
    for idx, ch in enumerate(letter_order):
        for col in (7, 31, 55):
            tbl[str(col + idx)] = ch
    return tbl


def decode_runs(table, runs):
    return " ".join("".join(table[p] for p in r.split(".")) for r in runs)


def decode_lines_with_spelling(lines, spelling_tbl):
    out_lines = []
    cipher_words = []
    for _, body in lines:
        def repl(m):
            kind, code = m.group(1), m.group(2)
            if kind == "S":
                w = "".join(spelling_tbl[p] for p in code.split("."))
                cipher_words.append(w)
                return w
            if kind in ("O", "D"):
                return ""
            val, ok = dec.decode_token(kind, code)
            w = val if (ok and val is not None) else ""
            if w:
                cipher_words.append(w)
            return w

        out_lines.append(dec.TOKEN_RE.sub(repl, body))
    return "\n".join(out_lines), cipher_words


def summarize(obs, null):
    mu = sum(null) / len(null)
    sd = math.sqrt(sum((x - mu) ** 2 for x in null) / len(null))
    z = (obs - mu) / sd if sd > 0 else 0.0
    ge = sum(x >= obs for x in null)
    p = (ge + 1) / (len(null) + 1)
    return mu, sd, z, ge, p


def main():
    model = lm.load("fr-1600-letters")
    with gzip.open(ROOT / "lang" / "lexicons" / "fr.json.gz", "rt", encoding="utf-8") as fh:
        fr_lex = json.load(fh)

    lines = list(dec.parse_lines("transcription_no92.txt"))
    spelled_lines = [(lbl, body) for lbl, body in lines if "[S:" in body]
    no92_spelled_distinct = list(dict.fromkeys(
        m.group(2) for _, body in lines for m in dec.TOKEN_RE.finditer(body) if m.group(1) == "S"
    ))
    all_spelled_distinct = [WORKED_EXAMPLE] + no92_spelled_distinct

    true_spelling = dec.KEY["spelling"]

    obs_no92_lm = model.per_char(decode_runs(true_spelling, no92_spelled_distinct))
    obs_all_lm = model.per_char(decode_runs(true_spelling, all_spelled_distinct))
    obs_ctx_text, _ = decode_lines_with_spelling(spelled_lines, true_spelling)
    obs_ctx_lm = model.per_char(obs_ctx_text)
    _, true_cwords = decode_lines_with_spelling(lines, true_spelling)
    obs_lex_hits = sum(
        1 for w in true_cwords if all(tok in fr_lex for tok in lm.norm(w, "early").split())
    )

    rng = random.Random(SEED)
    null_no92_lm, null_all_lm, null_ctx_lm = [], [], []
    for _ in range(TRIALS):
        perm = LETTERS[:]
        rng.shuffle(perm)
        s_tbl = build_spelling(perm)
        null_no92_lm.append(model.per_char(decode_runs(s_tbl, no92_spelled_distinct)))
        null_all_lm.append(model.per_char(decode_runs(s_tbl, all_spelled_distinct)))
        ctx_txt, _ = decode_lines_with_spelling(spelled_lines, s_tbl)
        null_ctx_lm.append(model.per_char(ctx_txt))

    mu1, sd1, z1, ge1, p1 = summarize(obs_no92_lm, null_no92_lm)
    mu2, sd2, z2, ge2, p2 = summarize(obs_all_lm, null_all_lm)
    mu3, sd3, z3, ge3, p3 = summarize(obs_ctx_lm, null_ctx_lm)

    print("External resources: lang/lm.py (fr-1600-letters), lang/lexicons/fr.json.gz")
    print(f"Trials: {TRIALS} (seed={SEED})")
    print(
        f"1. Spelling runs (Dispatch N° 92 only, {len(no92_spelled_distinct)} distinct runs): "
        f"true={obs_no92_lm:.4f} vs null mean={mu1:.4f} sd={sd1:.4f} "
        f"z={z1:+.2f} ({ge1}/{TRIALS} >= true, p={p1:.4f})"
    )
    print(
        f"2. Spelling runs (Dispatch N° 92 + 0352 worked example Dresden, {len(all_spelled_distinct)} distinct runs): "
        f"true={obs_all_lm:.4f} vs null mean={mu2:.4f} sd={sd2:.4f} "
        f"z={z2:+.2f} ({ge2}/{TRIALS} >= true, p={p2:.4f})"
    )
    print(
        f"3. Spelled-word French sentence frames (L06, L08, L13, L14): "
        f"true={obs_ctx_lm:.4f} vs null mean={mu3:.4f} sd={sd3:.4f} "
        f"z={z3:+.2f} ({ge3}/{TRIALS} >= true, p={p3:.4f})"
    )
    print(
        f"External fr.json.gz lexicon coverage on all resolved cipher words: "
        f"{obs_lex_hits}/{len(true_cwords)} (remaining {len(true_cwords) - obs_lex_hits} are foreign proper names/surnames)"
    )

    if z1 < 3.0 or z2 < 3.0 or z3 < 3.0:
        sys.exit(1)


if __name__ == "__main__":
    main()
