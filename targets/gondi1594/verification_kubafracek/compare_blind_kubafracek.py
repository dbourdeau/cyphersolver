#!/usr/bin/env python3
"""Independent blind verification comparison for gondi1594 (ff. 9r and 10r).

Note: targets/gondi1594/ contains no raw cipher transcription file; it holds
George Lasry's extracted PDF report (lasry/report/readable.md) and key table
image (lasry/report/images/key_1.png). This script:
  1. Verifies the exact LF SHA-256 of the frozen blind_transcription.txt.
  2. Transparently applies a strict 1-to-1 crosswalk from our blind visual
     tokens to George Lasry's reconstructed key (key_1.png).
  3. Decodes all 9 blind-transcribed cipher lines (f. 9r L1-L5, f. 10r L1-L4)
     and compares every line against its actual physical slice of
     lasry/report/readable.md (stripping spaces/accents/punctuation because
     cipher lines carry no word spaces).
  4. Reports exact aligned character-level agreement (both overall ff. 9r+10r
     and per folio) and lists every single mismatch for visual adjudication.

Stdlib-only.
"""

from __future__ import annotations

import hashlib
import re
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
BLIND_PATH = HERE / "blind_transcription.txt"
READABLE_PATH = TARGET / "lasry" / "report" / "readable.md"

EXPECTED_LF_SHA256 = "c373735c3e60d846319b0f072046979fc6042c7e5564f9b9e5838e1afdbb9d37"

# Strict 1-to-1 crosswalk: blind visual token -> PRIMARY single key_1.png value.
# (Zero context-sensitive hacks! Whenever a blind token merged two distinct
# ink forms — e.g. `phi` merging `i`/`e`/`l`, `7x` merging `n` and slashed `a`,
# `b`/`delta` merging `i`/`ss`/`ff`, or `3x`/`3y`/`mu` doubtful glyphs — we assign
# one fixed primary value and report every resulting mismatch honestly.)
CROSSWALK: dict[str, str] = {
    # Single-letter signs (key_1.png top grid)
    "7": "a",        # a row 1
    "Lambda": "a",   # a row 3 (sharp inverted-V)
    "6": "b",        # b row 1 (curved-top 6)
    "9": "f",        # blind `9` used for b row 2 (`9`) or f/s-hook (fixed primary: f)
    "2": "c",        # c row 1
    "1": "c",        # c row 2 (vertical stroke)
    "a": "d",        # d row 1
    "o": "e",        # e row 1 (plain oval)
    "8": "e",        # e row 3/5 (figure-8)
    "p+": "g",       # g row 1 (slashed p)
    "v": "h",        # h row 1 (V)
    "wbar": "h",     # h row 2 (flat-top 3-leg w/pi)
    "delta": "i",    # i row 1 (narrow bowl + stem)
    "b": "i",        # blind `b` (bowl + tall stem; collapsed i/ss/ff -> primary: i)
    "phi": "i",      # slashed oval (collapsed i row 1/3, e row 2, l -> primary: i)
    "theta": "l",    # l row 1 (slashed oval)
    "rev_c": "m",    # m row 1 (reversed c)
    "lambda": "n",   # n row 1 (Greek lambda)
    "7x": "n",       # tall crossed lambda/7 (collapsed f10r `n` variant & slashed `a` -> primary: n)
    "3": "o",        # o row 1
    "M": "o",        # o row 2 (zig-zag M/mu)
    "u": "o",        # double-arch u (compare o row 2)
    "epsilon": "p",  # p row 2 (reversed-3 / epsilon)
    "T": "r",        # r row 1 (capital T)
    "y": "r",        # r row 2/3 (italic y)
    "T+": "r",       # r row 4 (crossed T)
    "n": "r",        # r row 5 (italic n)
    "5": "s",        # s row 1 (hooked 5)
    "=": "s",        # s row 2 (double horizontal bar joined vertically)
    "d": "t",        # t row 1 (italic d)
    "q+": "u",       # u/v row 1 (barred q)
    "z": "u",        # u/v row 2 (cursive z)
    "e": "z",        # z row 1 (cursive e/loop)
    # Doubled-letter and nomenclator signs (key_1.png bottom box)
    "Odot": "che",       # circle with dot (che)
    "+": "papa",         # plus sign (papa)
    "4": "et",           # 4-like sign (et)
    "Abar": "suamaesta", # barred capital A (sua maestà)
    "p+~": "ll",         # p+ with curved macron/tilde (ll)
    "5+": "ss",          # barred 5 (ss)
    "longs": "ti",       # blind tall stroke used for ti/i/ss -> primary: ti
    # Doubtful single-occurrence tokens left unmapped or mapped to fixed primary
    "3x": "o",
    "3y": "p",
    "mu": "o",
}

# Actual physical line-by-line plaintext slices corresponding to the 9 cipher
# lines on ff. 9r and 10r in lasry/report/readable.md.
# Note: on f. 9r, readable.md puts `expeditione`, `medesimi`, and `ascoltando`
# in plain Roman text even though they appear in cipher on the manuscript scan.
READABLE_SLICES: dict[str, str] = {
    "f9r_L1": "che adesso che il tempo di serr",
    "f9r_L2": "arli spagnoli et far pentire papa dilla expeditione che dett",
    "f9r_L3": "egli cognosce l'herror che a fatt non lascia",
    "f9r_L4": "di star ni medesimi termini di durezza ascoltando ogni pr",
    "f9r_L5": "opositione che si li faccia per ritardar la absolutioni del",
    "f10r_L1": "Che ogni altra negotiatione sia fatta dal duca di Sessa per",
    "f10r_L2": "prolongare che il papa non asolua sua maesta il che non si debbe acc",
    "f10r_L3": "ettare ma star saldo sul uoler esser asoluto auanti che",
    "f10r_L4": "intrar in alcun altra negotiatione",
}


def norm(s: str) -> str:
    return re.sub(r"[^a-z]", "", s.lower().replace("à", "a").replace("è", "e"))


def parse_blind_lines(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for line in text.splitlines():
        m = re.match(r"^(f\d+[rv]_L\d+):\s*(.+)$", line.strip())
        if not m:
            continue
        lid, body = m.group(1), m.group(2)
        body = re.sub(r"\[.*?\]", "", body)
        toks = [t for t in body.split() if t not in {".", ",", "/"}]
        out[lid] = toks
    return out


def decode_tokens(tokens: list[str]) -> tuple[str, list[str]]:
    pieces: list[str] = []
    unmapped: list[str] = []
    for raw in tokens:
        t = raw.rstrip("?")
        if t in CROSSWALK:
            pieces.append(CROSSWALK[t])
        else:
            unmapped.append(raw)
            pieces.append("?")
    return "".join(pieces), unmapped


def align_strings(a: str, b: str) -> tuple[int, int, list[tuple[int, str, str]]]:
    sm = SequenceMatcher(None, a, b, autojunk=False)
    matches = 0
    aligned_len = 0
    mismatches: list[tuple[int, str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        seg_a = a[i1:i2]
        seg_b = b[j1:j2]
        if tag == "equal":
            matches += i2 - i1
            aligned_len += i2 - i1
        else:
            aligned_len += max(len(seg_a), len(seg_b))
            mismatches.append((j1, seg_a, seg_b))
    return matches, aligned_len, mismatches


def main() -> int:
    raw = BLIND_PATH.read_bytes()
    assert b"\r" not in raw, "CR bytes found in blind_transcription.txt!"
    sha = hashlib.sha256(raw).hexdigest()
    print(f"blind_transcription.txt bytes : {len(raw)}")
    print(f"blind_transcription.txt SHA256: {sha}")
    print(f"SHA256 matches frozen digest  : {sha == EXPECTED_LF_SHA256}")
    if sha != EXPECTED_LF_SHA256:
        raise SystemExit("ERROR: frozen blind_transcription.txt digest mismatch!")

    # Confirm readable.md exists and contains the f9r and f10r phrases referenced above
    readable_md = READABLE_PATH.read_text(encoding="utf-8")
    for check in [
        "che adesso che il tempo di serrar li",
        "papa dilla",
        "termini di durezza",
        "absolutioni del",
        "prolungare" if "prolungare" in readable_md else "prolongare",
        "duca di Sessa",
    ]:
        assert check in readable_md, f"Expected phrase missing in readable.md: {check}"

    lines = parse_blind_lines(raw.decode("utf-8"))

    print("\n--- Transparent 1-to-1 Crosswalk (blind token -> primary key_1.png value) ---")
    for k in sorted(CROSSWALK):
        print(f"  {k:<8} -> {CROSSWALK[k]}")

    stats = {
        "f9r": [0, 0, 0, 0],   # tokens, doubts, matches, aligned
        "f10r": [0, 0, 0, 0],
    }

    print("\n--- Line-by-Line Decode Comparison ---")
    for lid in sorted(lines):
        folio = lid.split("_")[0]
        toks = lines[lid]
        doubts = sum(1 for t in toks if t.endswith("?"))
        decoded, unmapped = decode_tokens(toks)
        expected = norm(READABLE_SLICES[lid])
        m, alen, diffs = align_strings(decoded, expected)
        stats[folio][0] += len(toks)
        stats[folio][1] += doubts
        stats[folio][2] += m
        stats[folio][3] += alen
        pct = 100.0 * m / alen if alen else 0.0
        print(f"\n[{lid}] tokens={len(toks)} doubts={doubts} unmapped={unmapped}")
        print(f"  DECODE  : {decoded}")
        print(f"  READABLE: {expected}")
        print(f"  ALIGNED : {m} / {alen} = {pct:.2f}%")
        for pos, sa, sb in diffs:
            print(f"    diff @{pos}: blind='{sa}' vs readable='{sb}'")

    tot_tok = stats["f9r"][0] + stats["f10r"][0]
    tot_dbt = stats["f9r"][1] + stats["f10r"][1]
    tot_m = stats["f9r"][2] + stats["f10r"][2]
    tot_a = stats["f9r"][3] + stats["f10r"][3]

    print("\n============================================================")
    for folio in ("f9r", "f10r"):
        tk, db, m, a = stats[folio]
        print(f"{folio:<5}: tokens={tk:3d} (`?`={db:2d}) | aligned chars: {m:3d} / {a:3d} = {100.0*m/a:.2f}%")
    print(f"TOTAL: tokens={tot_tok:3d} (`?`={tot_dbt:2d}) | aligned chars: {tot_m:3d} / {tot_a:3d} = {100.0*tot_m/tot_a:.2f}%")
    print("============================================================")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
