#!/usr/bin/env python3
"""Test Pangoleen's rebuilt Badalocchio (1592-93) and Nevers (1 May 1593) keys
against BnF MS Francais 4687, f. 89r (catalogue 3995, targets/badalocchio1593).

Sources:
- Pangoleen, "Vincenzo Badalocchio to the Duke of Nevers, Rome, December 1592 to
  February 1593: three cipher letters read" (BnF MS fr. 4700, ff. 85r, 65r, 80r):
  https://pangoleen.github.io/cipher-readings/badalocchio-1593.html
- Pangoleen, "The Duke of Nevers to Tommaso Bozio, 1 May 1593" (BnF MS fr. 4700,
  f. 72r): https://pangoleen.github.io/cipher-readings/nevers-1593.html

What this script tests:
1. Structural comparison: digit distribution (0..9) and prefix frequencies (4x, 8x,
   9x, 1xy, 2xy) on f. 89r vs. the key tables.
2. Exact greedy decoding (with the rule documented by Pangoleen: 0=null, 3/5/6/7=
   vowels, 4x/8x/9x=letter pairs, 1xy=Table 1 words, 2xy=Table 2 words) across
   four readings of the f. 89r stream:
     - RAW_ALL: all digits (0..7, w=8, 9), ^c digits kept, non-digits break runs
     - NO_C:    ^c tokens dropped as nulls
     - NO_C_S5: ^c dropped and tall long-s S treated as digit 5
     - NO_C_CONT: ^c dropped, all non-digit capitals/specials stripped (continuous)
3. Equal-budget comparison of decoded character bigram scores (Italian) against
   200 shuffled digit permutations under the exact same greedy decoder.
4. Same check for Nevers's 1 May 1593 minute key (no word tables; 3/6/7 vowels).
"""

from __future__ import annotations

import math
import pathlib
import random
import re
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
TX_PATH = HERE / "transcription.txt"

DIGS = set("0123456789w")

# Rebuilt key from Pangoleen's badalocchio-1593.html (BnF fr. 4700 ff. 85r, 65r, 80r)
BAD_LETTERS = {
    "43": "c", "44": "u", "45": "a", "46": "e", "47": "i", "48": "e", "49": "o",
    "83": "b", "84": "c", "85": "d", "86": "f", "87": "g", "88": "h", "89": "l",
    "93": "m", "94": "n", "95": "p", "96": "r", "97": "s", "98": "t", "99": "q",
}
BAD_SINGLES = {"3": "a", "5": "i", "6": "o", "7": "u", "0": ""}  # 0 = null
BAD_TABLE1 = {
    "125": "al", "129": "anno", "135": "ben", "141": "che", "142": "chi",
    "143": "ci", "146": "come", "148": "da", "149": "detta", "152": "di",
    "154": "dove", "156": "egli", "157": "et", "158": "fa", "162": "far",
    "163": "fatto", "164": "fece", "166": "fin", "167": "fosse", "169": "francia",
    "175": "giorno", "177": "ha", "184": "il", "185": "in", "188": "io",
    "192": "la", "193": "le", "197": "lui",
}
BAD_TABLE2 = {
    "212": "ma", "214": "mi", "219": "modo", "221": "molto", "223": "ne",
    "229": "non", "232": "occasione", "238": "parte", "239": "per", "244": "qual",
    "245": "quando", "246": "quel", "247": "quello", "255": "se", "258": "si",
    "259": "so", "264": "spagna", "266": "stato", "269": "tanto", "272": "tempo",
    "274": "tratta", "276": "va", "278": "vien", "286": "vogli", "289": "endo",
    "291": "ente", "294": "re", "296": "to",
}
BAD_WORDS = {**BAD_TABLE1, **BAD_TABLE2}

# Rebuilt key from Pangoleen's nevers-1593.html (BnF fr. 4700 f. 72r)
NEV_SINGLES = {"3": "a", "6": "o", "7": "u", "0": ""}  # 0 = null

# Compact Italian bigram table for scoring decoded strings
IT_BIGRAMS = {
    "re": 2.6, "er": 2.5, "on": 2.4, "en": 2.4, "an": 2.3, "in": 2.3, "la": 2.3,
    "de": 2.3, "di": 2.3, "el": 2.2, "le": 2.2, "te": 2.2, "to": 2.2, "ta": 2.1,
    "ch": 2.1, "he": 2.1, "co": 2.1, "no": 2.1, "ne": 2.1, "ar": 2.0, "ra": 2.0,
    "ri": 2.0, "ro": 2.0, "al": 2.0, "il": 2.0, "si": 2.0, "se": 2.0, "es": 2.0,
    "st": 2.0, "nt": 2.0, "nd": 1.9, "un": 1.9, "na": 1.9, "ma": 1.9, "me": 1.9,
    "mi": 1.9, "mo": 1.9, "pa": 1.9, "pe": 1.9, "po": 1.9, "pr": 1.9, "tr": 1.9,
    "ti": 1.9, "li": 1.9, "lo": 1.9, "or": 1.9, "ol": 1.8, "at": 1.8, "et": 1.8,
    "it": 1.8, "ot": 1.8, "ut": 1.8, "ca": 1.8, "ci": 1.8, "cu": 1.7, "da": 1.8,
    "do": 1.8, "du": 1.7, "so": 1.8, "sa": 1.8, "su": 1.7, "va": 1.7, "ve": 1.8,
    "vi": 1.8, "vo": 1.7, "qu": 1.7, "ue": 1.7, "ui": 1.7, "io": 1.8, "ia": 1.8,
    "ie": 1.8, "ei": 1.7, "oi": 1.7, "ai": 1.7, "au": 1.6, "pi": 1.7, "bi": 1.6,
    "be": 1.6, "ba": 1.6, "bo": 1.6, "ga": 1.6, "ge": 1.6, "gi": 1.7, "go": 1.6,
    "gr": 1.6, "gl": 1.6, "gn": 1.6, "sp": 1.6, "sc": 1.6, "ss": 1.7, "ll": 1.7,
    "tt": 1.7, "nn": 1.6, "rr": 1.6, "cc": 1.6, "mm": 1.5, "pp": 1.5, "zz": 1.4,
}
VOWELS = set("aeiou")


def load_lines(path: pathlib.Path) -> list[tuple[str, list[str]]]:
    lines = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        label, body = s.split(":", 1)
        toks = [t for t in body.strip().split() if t != "[DEL]"]
        lines.append((label.strip(), toks))
    return lines


def split_tok(tok: str) -> tuple[str, str]:
    if "^" in tok:
        b, sup = tok.split("^", 1)
        return b, "^" + sup
    return tok, ""


def extract_runs(lines, drop_caret: bool, s_as_5: bool, continuous: bool) -> list[str]:
    """Return digit strings (with w mapped to '8') separated at breaks."""
    runs: list[str] = []
    for _, toks in lines:
        cur = []
        for t in toks:
            b, sup = split_tok(t)
            if drop_caret and sup == "^c":
                continue
            if b in DIGS:
                cur.append("8" if b == "w" else b)
            elif s_as_5 and b == "S":
                cur.append("5")
            elif continuous:
                continue
            else:
                if cur:
                    runs.append("".join(cur))
                    cur = []
        if cur:
            runs.append("".join(cur))
    return runs


def decode_badalocchio(run: str, use_tables: bool = True, singles=BAD_SINGLES):
    """Apply Pangoleen's greedy key rule to a digit string."""
    out = []
    words_hit = 0
    letters_hit = 0
    nulls_hit = 0
    unknown_groups = []
    i = 0
    while i < len(run):
        d = run[i]
        if d == "0":
            nulls_hit += 1
            out.append(".")
            i += 1
        elif d in singles:
            letters_hit += 1
            out.append(singles[d])
            i += 1
        elif d in ("4", "8", "9"):
            if i + 1 < len(run):
                pair = run[i:i + 2]
                if pair in BAD_LETTERS:
                    letters_hit += 1
                    out.append(BAD_LETTERS[pair])
                else:
                    unknown_groups.append(pair)
                    out.append(f"[{pair}]")
                i += 2
            else:
                unknown_groups.append(d)
                out.append(f"[{d}]")
                i += 1
        elif use_tables and d in ("1", "2"):
            if i + 2 < len(run):
                tri = run[i:i + 3]
                if tri in BAD_WORDS:
                    words_hit += 1
                    out.append(f"<{BAD_WORDS[tri]}>")
                else:
                    unknown_groups.append(tri)
                    out.append(f"[{tri}]")
                i += 3
            else:
                unknown_groups.append(run[i:])
                out.append(f"[{run[i:]}]")
                i = len(run)
        else:
            unknown_groups.append(d)
            out.append(f"[{d}]")
            i += 1
    return out, words_hit, letters_hit, nulls_hit, unknown_groups


def plain_score(decoded_tokens: list[str]) -> tuple[float, int]:
    """Score decoded plaintext letters with IT_BIGRAMS."""
    chars = []
    for t in decoded_tokens:
        if t.startswith("["):
            chars.append(" ")
        elif t == ".":
            continue
        elif t.startswith("<") and t.endswith(">"):
            chars.extend(t[1:-1])
        else:
            chars.extend(t)
    s = 0.0
    n_pairs = 0
    for a, b in zip(chars, chars[1:]):
        if a == " " or b == " ":
            continue
        n_pairs += 1
        if (a + b) in IT_BIGRAMS:
            s += IT_BIGRAMS[a + b]
        elif (a in VOWELS) != (b in VOWELS):
            s += 0.35
        else:
            s -= 0.90
    return (s / n_pairs if n_pairs else 0.0), len([c for c in chars if c != " "])


def test_variant(name: str, runs: list[str], use_tables: bool, singles: dict, n_shuf: int = 200, seed: int = 1593):
    dec_all = []
    tw = tl = tn = 0
    unk = []
    for r in runs:
        out, w, l, n, u = decode_badalocchio(r, use_tables=use_tables, singles=singles)
        dec_all.extend(out + [" "])
        tw += w
        tl += l
        tn += n
        unk.extend(u)
    total_groups = tw + tl + tn + len(unk)
    known_groups = tw + tl + tn
    sc, n_ch = plain_score(dec_all)

    # Shuffled digit controls (identical digit histogram & run lengths)
    rng = random.Random(seed)
    all_digs = list("".join(runs))
    ctrl_scores = []
    ctrl_known = []
    for _ in range(n_shuf):
        rng.shuffle(all_digs)
        pos = 0
        s_dec = []
        s_k = s_tot = 0
        for r in runs:
            sr = "".join(all_digs[pos:pos + len(r)])
            pos += len(r)
            out, w, l, n, u = decode_badalocchio(sr, use_tables=use_tables, singles=singles)
            s_dec.extend(out + [" "])
            s_k += w + l + n
            s_tot += w + l + n + len(u)
        csc, _ = plain_score(s_dec)
        ctrl_scores.append(csc)
        ctrl_known.append(s_k / max(1, s_tot))

    mu_s = sum(ctrl_scores) / len(ctrl_scores)
    sd_s = math.sqrt(sum((x - mu_s) ** 2 for x in ctrl_scores) / len(ctrl_scores))
    z_s = (sc - mu_s) / (sd_s + 1e-9)
    mu_k = sum(ctrl_known) / len(ctrl_known)
    sd_k = math.sqrt(sum((x - mu_k) ** 2 for x in ctrl_known) / len(ctrl_known))
    obs_k = known_groups / max(1, total_groups)
    z_k = (obs_k - mu_k) / (sd_k + 1e-9)

    print(f"\n[{name}]")
    print(f"  Groups: total={total_groups}, known={known_groups} ({obs_k:.1%}) "
          f"[words={tw}, letters={tl}, nulls={tn}, unknown={len(unk)}]")
    print(f"  Known rate vs {n_shuf} digit shuffles: obs={obs_k:.3f} vs shuf={mu_k:.3f} +/- {sd_k:.3f} (z={z_k:+.2f})")
    print(f"  IT bigram score ({n_ch} chars): obs={sc:+.3f} vs shuf={mu_s:+.3f} +/- {sd_s:.3f} (z={z_s:+.2f})")
    # Show first 2 lines decoded preview
    preview_parts = []
    for r in runs[:2]:
        out, *_ = decode_badalocchio(r, use_tables=use_tables, singles=singles)
        preview_parts.append("".join(out)[:75])
    print(f"  Sample decoded runs: {'  ||  '.join(preview_parts)}")


def main() -> None:
    lines = load_lines(TX_PATH)
    raw_digs = Counter()
    for _, toks in lines:
        for t in toks:
            b, _ = split_tok(t)
            if b in DIGS:
                raw_digs["8" if b == "w" else b] += 1
    total_d = sum(raw_digs.values())
    print("=== Structural comparison: f. 89r digits vs. Pangoleen's fr. 4700 key ===")
    print(f"Active digit tokens on f. 89r (including ^c): {total_d}")
    print("Digit counts:", {str(d): raw_digs[str(d)] for d in range(10)})
    print(f"Share of digits 8 and 9: {(raw_digs['8'] + raw_digs['9']) / total_d:.1%} "
          f"(8={raw_digs['8']}, 9={raw_digs['9']})")
    print("Note: Pangoleen's key maps 14 of 21 letter pairs to 8x/9x and has NO 1x/2x letters and NO 5x pairs.")

    print("\n=== Test A: Pangoleen's Badalocchio 1592-93 rebuilt key (fr. 4700 ff. 85r, 65r, 80r) ===")
    for name, drop_c, s5, cont in [
        ("RAW_ALL (^c kept, broken at non-digits)", False, False, False),
        ("NO_C (^c dropped, broken at non-digits)", True, False, False),
        ("NO_C_S5 (^c dropped, S=5, broken at other non-digits)", True, True, False),
        ("NO_C_CONT (^c dropped, continuous digits)", True, False, True),
    ]:
        runs = extract_runs(lines, drop_caret=drop_c, s_as_5=s5, continuous=cont)
        test_variant(name, runs, use_tables=True, singles=BAD_SINGLES)

    print("\n=== Test B: Pangoleen's Nevers 1 May 1593 minute key (fr. 4700 f. 72r, no word tables) ===")
    runs_noc = extract_runs(lines, drop_caret=True, s_as_5=False, continuous=False)
    test_variant("NEVERS_1593_NO_C", runs_noc, use_tables=False, singles=NEV_SINGLES)


if __name__ == "__main__":
    main()
