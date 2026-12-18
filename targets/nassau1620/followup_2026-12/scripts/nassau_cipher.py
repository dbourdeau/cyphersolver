#!/usr/bin/env python3
"""
Deterministic decryption & shape-verification tool for Cyphersolver No. 566
(HHStAW Abt. 171 Nr. S 995, Willem Lodewijk of Nassau-Dillenburg, 1605-1620)
using key book HHStAW Abt. 171 Nr. C 667 (scans 42-55).
"""

import itertools
import re

# C 667 scan 55 upper grid ("1620")
GRID_1620 = {
    "J": ("a", "k", "t"),  # ⌋
    "U": ("b", "l", "v"),  # ⊔  (u/v merged as v)
    "L": ("c", "m", "w"),  # ⌊
    "D": ("d", "n", "x"),  # ⊐
    "O": ("e", "o", "y"),  # □
    "C": ("f", "p", "z"),  # ⊏
    "7": ("g", "q", None), # ⌉
    "N": ("h", "r", None), # ⊓
    "F": ("i", "s", None), # ⌈
}

# C 667 scan 55 lower grid ("1606/1609" = Z 1807 img 3)
GRID_1606 = {
    "J": ("i", "s", None), # ┘
    "U": ("f", "p", "z"),  # ∪
    "L": ("c", "m", "w"),  # └
    "D": ("h", "r", None), # ]
    "O": ("e", "o", "y"),  # □
    "C": ("b", "l", "v"),  # [
    "7": ("g", "q", None), # ┐
    "N": ("d", "n", "x"),  # ∩
    "F": ("a", "k", "t"),  # ┌
}

# Reverse lookup (letter -> shape + dot count) for 1620 grid
REV_1620 = {}
for sh, vals in GRID_1620.items():
    for d, ch in enumerate(vals):
        if ch:
            REV_1620[ch] = f"{sh}{d}"
REV_1620["u"] = REV_1620["v"]
REV_1620["j"] = REV_1620["i"]

def encode_1620(word: str) -> str:
    """Encode a German/Dutch word into 1620 grid shape+dot tokens (and pure shapes)."""
    w = word.lower()
    w = w.replace("ä", "a").replace("ö", "o").replace("ü", "v").replace("ß", "ss")
    toks = [REV_1620[c] for c in w if c in REV_1620]
    shapes = "".join(t[0] for t in toks)
    return f"{' '.join(toks)}  [shapes: {shapes}]"

def decode_token_stream(line: str, grid=GRID_1620) -> str:
    """
    Decode space-separated words where each word is composed of tokens like:
    J0, U2, N1, O0, ... or [NOMENCLATOR] or {NULL} or (clear text).
    Use '?' after a shape (e.g. J?) when dot count is uncertain.
    """
    out_words = []
    for tok in line.split():
        if tok.startswith("[") or tok.startswith("{") or tok.startswith("(") or tok in (".", ",", ":", ";", "/"):
            out_words.append(tok)
            continue
        # Parse sequence of Shape+Dot pairs
        pairs = re.findall(r"([JULDOC7NF])([012?])", tok)
        if not pairs or "".join(a+b for a, b in pairs) != tok:
            out_words.append(f"<{tok}>")
            continue
        chars = []
        for sh, d in pairs:
            if d == "?":
                opts = [c for c in grid[sh] if c]
                chars.append("(" + "/".join(opts) + ")")
            else:
                val = grid[sh][int(d)]
                chars.append(val if val else f"!{sh}{d}!")
        out_words.append("".join(chars))
    return " ".join(out_words)

def shapes_of(word: str) -> str:
    w = word.lower().replace("ä", "a").replace("ö", "o").replace("ü", "v").replace("ß", "ss")
    return "".join(REV_1620[c][0] for c in w if c in REV_1620)

def expand_shapes(shape_str: str, grid=GRID_1620):
    """Yield all possible strings matching a pure shape sequence."""
    pools = [[c for c in grid[sh] if c] for sh in shape_str]
    for prod in itertools.product(*pools):
        yield "".join(prod)

if __name__ == "__main__":
    # Sanity test with the exact worked example from C 667 scan 55 & Letter 2 L1
    print("Encode 'welches':", encode_1620("welches"))
    print("Encode 'ich':", encode_1620("ich"))
    print("Encode 'vnd':", encode_1620("vnd"))
    print("Encode 'den':", encode_1620("den"))
    print("Decode test:", decode_token_stream("L2O0U1L0N0O0F1 F0L0N0 O0 . U1 . U2D1D0"))
