#!/usr/bin/env python3
"""Structural analysis and equal-budget matched-control tests for badalocchio1593 (catalogue 3995).

Reproduces every statistical and cryptanalytic figure cited in NOTES.md, profile.json, and WORKLOG.md:
0. Raw visual token counts (lines, active tokens, distinct base+diacritic tokens).
1. Caret (^c) strong-pattern test: 33/33 on even digits {0,2,4,6,w=8}, 32/33 at even run positions.
   (Treated as a strong pattern, NOT a proof that ^c is a null.)
1b. Strict 2-digit pair block 12..55 mutual information MI(d1, d2).
1c. Capital-prefix clustering test (including B -> 25..32 and all other capitals A,C,D,G,L,Lo,M,R,S).
2. Shuffled-sequence repeat statistics (2,000 permutations) for NO_C vs. WITH_C.
   Note: the observed trigram_pairs count is the same (3) with and without ^c.
3. Equal-budget simulated-annealing homophonic substitution tests on NO_C vs. 5 matched shuffled
   controls across four Renaissance language models: Italian, Latin, French, and Spanish.
   `--controls LANG N FIRST` runs only LANG with N controls numbered from FIRST (a larger control set
   can be split over several processes), and skips the other tests.
"""

from __future__ import annotations

import math
import pathlib
import random
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
TX_PATH = HERE / "transcription.txt"

DIGS = set("0123456789w")
EVEN_DIGS = {"0", "2", "4", "6", "w"}
CAPS = {"A", "B", "C", "D", "G", "L", "Lo", "M", "R", "S"}


def load_lines(path: pathlib.Path) -> list[tuple[str, list[str]]]:
    lines: list[tuple[str, list[str]]] = []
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


def parse_tokens(lines: list[tuple[str, list[str]]], keep_c: bool = False) -> list[str]:
    """Parse raw sign stream into candidate cipher units (2-digit pairs + specials)."""
    out: list[str] = []
    for _, raw in lines:
        i = 0
        while i < len(raw):
            b, sup = split_tok(raw[i])
            if sup == "^c":
                if keep_c:
                    out.append(b + "^c")
                i += 1
            elif b in CAPS:
                out.append(b)
                i += 1
            elif b in DIGS:
                if b == "w":
                    out.append("w")
                    i += 1
                    continue
                if b in ("6", "7", "9", "0") and i > 0 and split_tok(raw[i - 1])[0] in ("S", "A", "M"):
                    out.append(b + "!")
                    i += 1
                    continue
                if i + 1 < len(raw):
                    b2, sup2 = split_tok(raw[i + 1])
                    if b2 in DIGS and sup2 != "^c":
                        d1 = 8 if b == "w" else int(b)
                        d2 = 8 if b2 == "w" else int(b2)
                        out.append(f"{d1}{d2}")
                        i += 2
                        continue
                out.append(b + "!")
                i += 1
            else:
                out.append(b)
                i += 1
        out.append("|")
    return out


def mutual_info(xs: list[int], ys: list[int]) -> float:
    n = len(xs)
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    return sum((c / n) * math.log2(c * n / (cx[x] * cy[y])) for (x, y), c in cxy.items())


def repeat_stats(seq: list[str]) -> tuple[int, int, int]:
    c2 = Counter(a for a in zip(seq, seq[1:]) if "|" not in a)
    c3 = Counter(a for a in zip(seq, seq[1:], seq[2:]) if "|" not in a)
    c4 = Counter(a for a in zip(seq, seq[1:], seq[2:], seq[3:]) if "|" not in a)
    return (
        sum(v * (v - 1) // 2 for v in c2.values()),
        sum(v * (v - 1) // 2 for v in c3.values()),
        sum(v * (v - 1) // 2 for v in c4.values()),
    )


def check_caret_rule(lines: list[tuple[str, list[str]]]) -> None:
    even_hits = 0
    total_c = 0
    even_pos_hits = 0
    odd_pos_detail = []
    for label, raw in lines:
        run_idx = 0
        for tok in raw:
            b, sup = split_tok(tok)
            if sup == "^c":
                total_c += 1
                if b in EVEN_DIGS:
                    even_hits += 1
                if run_idx % 2 == 0:
                    even_pos_hits += 1
                else:
                    odd_pos_detail.append((label, tok, run_idx))
                # Skipping ^c leaves run_idx unchanged (testing pair-boundary alignment)
            elif b in DIGS:
                run_idx += 1
            else:
                run_idx = 0
    p_even = 0.5 ** total_c if even_hits == total_c else sum(
        math.comb(total_c, k) * (0.5 ** total_c) for k in range(even_hits, total_c + 1)
    )
    p_pos = sum(math.comb(total_c, k) * (0.5 ** total_c) for k in range(even_pos_hits, total_c + 1))
    print(f"[1] Caret (^c) strong-pattern test (n={total_c}; NOT proof of a null):")
    print(f"    Even digits {{0,2,4,6,w=8}}: {even_hits}/{total_c} (exact binomial p={p_even:.2e})")
    print(f"    Even run position (pre-pair): {even_pos_hits}/{total_c} (exact binomial p={p_pos:.2e})")
    if odd_pos_detail:
        print(f"    Exceptions (odd run_idx): {odd_pos_detail}")


def check_cap_prefixes(lines: list[tuple[str, list[str]]]) -> None:
    """Reproducible test of capital-prefix followers, especially B -> 25..32."""
    by_cap: dict[str, list[str]] = {c: [] for c in sorted(CAPS)}
    all_raw_pairs: list[int] = []
    for _, raw in lines:
        for i, tok in enumerate(raw):
            b, _ = split_tok(tok)
            if b in CAPS and i + 2 < len(raw):
                b1, s1 = split_tok(raw[i + 1])
                b2, s2 = split_tok(raw[i + 2])
                if b1 in DIGS and b2 in DIGS:
                    d1 = 8 if b1 == "w" else int(b1)
                    d2 = 8 if b2 == "w" else int(b2)
                    by_cap[b].append(f"{d1}{d2}" + ("*" if (s1 == "^c" or s2 == "^c") else ""))
            # Also collect consecutive non-caret digit pairs across the letter as background
            if b in DIGS and split_tok(tok)[1] != "^c" and i + 1 < len(raw):
                b2, s2 = split_tok(raw[i + 1])
                if b2 in DIGS and s2 != "^c":
                    d1 = 8 if b == "w" else int(b)
                    d2 = 8 if b2 == "w" else int(b2)
                    val = d1 * 10 + d2
                    if 12 <= val <= 55:
                        all_raw_pairs.append(val)

    # Background from parsed NO_C stream pairs (non-overlapping, 12..55)
    toks_noc = parse_tokens(lines, keep_c=False)
    noc_pairs = [int(t) for t in toks_noc if t.isdigit() and 12 <= int(t) <= 55]
    p_bg_25_32 = sum(1 for v in noc_pairs if 25 <= v <= 32) / len(noc_pairs)

    # Exact B -> 25..32 test (note: w=8 gives pair '28' for 'B 2 w' on L05!)
    b_vals = [p.rstrip("*") for p in by_cap["B"]]
    b_nums = [int(p) for p in b_vals]
    b_hits = sum(1 for v in b_nums if 25 <= v <= 32)
    n_b = len(b_nums)
    p_binom = sum(
        math.comb(n_b, k) * (p_bg_25_32 ** k) * ((1.0 - p_bg_25_32) ** (n_b - k))
        for k in range(b_hits, n_b + 1)
    )
    # Also compute exact B -> 25..32 on raw non-caret pairs excluding B's own followers
    # (exact hypergeometric upper-tail against all NO_C pairs)
    # Compare both 25..32 and range against all 10..59 pairs
    print(f"\n[1c] Capital-prefix follower test (including B -> 25..32):")
    for c in sorted(CAPS):
        if by_cap[c]:
            print(f"     {c:2s} -> {by_cap[c]}")
    # Print B using both w=8 ('28') and literal notation
    n_bg_hits = sum(1 for v in noc_pairs if 25 <= v <= 32)
    print(f"     B followed by 25..32: {b_hits}/{n_b} (pairs={b_nums})")
    print(f"     Background rate of 25..32 in NO_C 12..55 pairs: {n_bg_hits}/{len(noc_pairs)} = {p_bg_25_32:.3f}")
    print(f"     Exact binomial upper-tail p = {p_binom:.5f} (uncorrected; 25..32 window chosen post hoc)")


def check_repeats(seq: list[str], label: str, n_shuf: int = 2000, seed: int = 42) -> tuple[float, float, float]:
    rng = random.Random(seed)
    obs = repeat_stats(seq)
    pos = [i for i, t in enumerate(seq) if t != "|"]
    vals = [seq[i] for i in pos]
    totals = [[], [], []]
    for _ in range(n_shuf):
        rng.shuffle(vals)
        cur = list(seq)
        for p, v in zip(pos, vals):
            cur[p] = v
        r2, r3, r4 = repeat_stats(cur)
        totals[0].append(r2)
        totals[1].append(r3)
        totals[2].append(r4)
    print(f"[2] Repeat test ({label}, {n_shuf} shuffles):")
    zs = []
    for k, name in enumerate(["bigram_pairs", "trigram_pairs", "4gram_pairs"]):
        arr = totals[k]
        mu = sum(arr) / len(arr)
        sd = math.sqrt(sum((x - mu) ** 2 for x in arr) / len(arr))
        z = (obs[k] - mu) / (sd + 1e-9)
        p = sum(1 for x in arr if x >= obs[k]) / len(arr)
        zs.append(z)
        print(f"    {name:14s}: obs={obs[k]:3d} vs shuf={mu:.3f} +/- {sd:.3f} | z={z:+.2f} | p={p:.5f}")
    return zs[0], zs[1], zs[2]


# Compact 20-letter character-bigram score tables for four Renaissance languages
VOWELS = set("aeiou")

LANG_MODELS: dict[str, tuple[str, dict[str, float]]] = {
    "Italian": (
        "aeionlrstcdumpgvbzhq",
        {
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
            "ns": 1.6, "nc": 1.6, "ng": 1.6, "mp": 1.6, "mb": 1.5, "rt": 1.7, "rd": 1.6,
            "rn": 1.6, "rm": 1.6, "rs": 1.6, "lt": 1.6, "ld": 1.5, "lm": 1.5, "ls": 1.5,
        },
    ),
    "Latin": (
        "aeiutrnscmlodpbgqfvh",
        {
            "us": 2.6, "um": 2.5, "er": 2.5, "is": 2.4, "it": 2.4, "en": 2.4, "in": 2.4,
            "es": 2.3, "et": 2.3, "re": 2.3, "nt": 2.3, "ti": 2.3, "qu": 2.3, "at": 2.2,
            "te": 2.2, "em": 2.2, "or": 2.2, "ar": 2.1, "ur": 2.1, "am": 2.1, "an": 2.1,
            "st": 2.1, "se": 2.0, "si": 2.0, "ra": 2.0, "ri": 2.0, "ro": 2.0, "ta": 2.0,
            "to": 2.0, "tu": 2.0, "ui": 2.0, "ue": 2.0, "ua": 1.9, "de": 2.0, "di": 2.0,
            "ad": 1.9, "al": 1.9, "el": 1.9, "il": 1.9, "ul": 1.9, "li": 1.9, "le": 1.9,
            "la": 1.9, "lo": 1.8, "lu": 1.8, "ne": 2.0, "ni": 1.9, "no": 1.9, "na": 1.9,
            "nu": 1.8, "me": 1.9, "mi": 1.9, "ma": 1.9, "mo": 1.8, "mu": 1.8, "pe": 1.9,
            "pr": 1.9, "pa": 1.8, "po": 1.8, "co": 2.0, "ca": 1.9, "ci": 1.9, "ce": 1.9,
            "cu": 1.9, "ct": 1.9, "cr": 1.8, "ec": 1.8, "ic": 1.8, "ac": 1.8, "oc": 1.8,
            "ns": 1.9, "nd": 1.9, "nc": 1.8, "ng": 1.7, "mp": 1.7, "mb": 1.6, "rt": 1.8,
            "rs": 1.8, "rn": 1.7, "rm": 1.7, "rd": 1.7, "tr": 1.8, "gr": 1.6, "br": 1.6,
            "ss": 1.8, "ll": 1.7, "tt": 1.6, "nn": 1.6, "rr": 1.6, "ae": 1.8, "io": 1.9,
            "ia": 1.9, "iu": 1.9, "ie": 1.8, "ei": 1.7, "ex": 1.7, "ib": 1.7, "ab": 1.7,
        },
    ),
    "French": (
        "esaitnrulodcpmvqfbgh",
        {
            "es": 2.7, "en": 2.6, "de": 2.6, "le": 2.5, "nt": 2.5, "re": 2.5, "on": 2.5,
            "er": 2.4, "te": 2.4, "et": 2.4, "el": 2.3, "an": 2.3, "la": 2.3, "se": 2.3,
            "ai": 2.3, "qu": 2.3, "in": 2.2, "is": 2.2, "it": 2.2, "ou": 2.2, "ur": 2.2,
            "ar": 2.1, "ra": 2.1, "ri": 2.0, "ro": 2.0, "me": 2.0, "ne": 2.1, "no": 2.0,
            "na": 1.9, "ni": 1.9, "ce": 2.1, "co": 2.0, "ch": 2.0, "ca": 1.9, "ci": 1.9,
            "pa": 2.0, "pe": 2.0, "po": 2.0, "pr": 2.0, "pl": 1.8, "ma": 1.9, "mi": 1.9,
            "mo": 1.9, "em": 2.0, "ec": 1.9, "eu": 2.0, "ue": 2.1, "ui": 2.0, "us": 2.0,
            "un": 2.0, "ul": 1.9, "ut": 1.9, "st": 2.1, "si": 2.0, "sa": 1.9, "so": 1.9,
            "su": 1.9, "ss": 1.9, "il": 2.0, "ie": 2.0, "io": 1.9, "ia": 1.8, "al": 2.0,
            "at": 2.0, "au": 2.0, "av": 1.9, "ve": 2.0, "vi": 1.9, "vo": 1.9, "va": 1.8,
            "ta": 1.9, "ti": 2.0, "to": 1.9, "tr": 1.9, "da": 1.8, "di": 1.9, "do": 1.8,
            "du": 1.9, "li": 1.9, "lo": 1.9, "lu": 1.8, "ll": 1.9, "tt": 1.7, "nn": 1.7,
            "rr": 1.7, "mm": 1.6, "pp": 1.6, "oi": 2.0, "or": 2.0, "ol": 1.8, "ot": 1.8,
            "ns": 2.0, "nd": 2.0, "nc": 1.9, "ng": 1.7, "mp": 1.8, "rs": 1.9, "rt": 1.9,
        },
    ),
    "Spanish": (
        "eaosrnidlctumpbgvyqh",
        {
            "de": 2.6, "en": 2.6, "es": 2.5, "la": 2.5, "el": 2.5, "os": 2.4, "ar": 2.4,
            "ra": 2.4, "re": 2.4, "er": 2.4, "on": 2.4, "an": 2.4, "as": 2.4, "al": 2.3,
            "se": 2.3, "co": 2.3, "or": 2.3, "ro": 2.3, "ue": 2.3, "qu": 2.3, "nt": 2.2,
            "te": 2.2, "to": 2.2, "ta": 2.2, "ti": 2.1, "ad": 2.2, "do": 2.2, "da": 2.1,
            "di": 2.0, "ci": 2.1, "ca": 2.1, "ce": 2.0, "cu": 1.9, "in": 2.2, "is": 2.1,
            "ia": 2.1, "io": 2.1, "ie": 2.1, "lo": 2.2, "li": 2.0, "le": 2.1, "lu": 1.8,
            "no": 2.2, "na": 2.1, "ne": 2.1, "ni": 2.0, "me": 2.1, "ma": 2.1, "mi": 2.0,
            "mo": 2.0, "mu": 1.9, "pa": 2.0, "pe": 2.1, "po": 2.0, "pr": 2.0, "pl": 1.8,
            "st": 2.1, "si": 2.1, "sa": 2.0, "so": 2.0, "su": 2.0, "nd": 2.1, "ns": 2.0,
            "nc": 2.0, "ng": 1.8, "mp": 1.9, "mb": 1.8, "rt": 2.0, "rs": 1.9, "rn": 1.8,
            "rm": 1.8, "rd": 1.9, "tr": 2.0, "ol": 1.9, "ot": 1.9, "od": 1.9, "oc": 1.9,
            "et": 1.9, "ed": 1.9, "ec": 1.9, "em": 1.9, "ei": 1.8, "ea": 1.9, "eo": 1.8,
            "at": 2.0, "ac": 2.0, "ab": 1.9, "am": 1.9, "av": 1.7, "va": 1.9, "ve": 2.0,
            "vi": 1.9, "vo": 1.8, "un": 2.1, "ur": 1.9, "us": 1.9, "ut": 1.8, "ll": 1.9,
        },
    ),
}


def make_score_fn(bigrams: dict[str, float]):
    def score_text(chars: list[str]) -> float:
        s = 0.0
        for a, b in zip(chars, chars[1:]):
            if a == "|" or b == "|":
                continue
            ab = a + b
            if ab in bigrams:
                s += bigrams[ab]
            elif (a in VOWELS) != (b in VOWELS):
                s += 0.35
            else:
                s -= 0.90
        return s / max(1, len(chars))

    return score_text


def run_sa(seq: list[str], alph: str, bigrams: dict[str, float],
           steps: int = 6000, restarts: int = 3, seed: int = 700) -> float:
    rng = random.Random(seed)
    score_text = make_score_fn(bigrams)
    vocab = sorted({t for t in seq if t != "|"})
    best_all = -1e9
    for _ in range(restarts):
        mapping = {t: rng.choice(alph) for t in vocab}
        cur_chars = ["|" if t == "|" else mapping[t] for t in seq]
        cur_sc = score_text(cur_chars)
        best_sc = cur_sc
        for step in range(steps):
            t_sym = rng.choice(vocab)
            old_c = mapping[t_sym]
            new_c = rng.choice(alph)
            if new_c == old_c:
                continue
            mapping[t_sym] = new_c
            cand_chars = ["|" if t == "|" else mapping[t] for t in seq]
            cand_sc = score_text(cand_chars)
            temp = max(0.002, 0.25 * (1.0 - step / steps))
            if cand_sc >= cur_sc or rng.random() < math.exp((cand_sc - cur_sc) / temp):
                cur_sc = cand_sc
                if cur_sc > best_sc:
                    best_sc = cur_sc
            else:
                mapping[t_sym] = old_c
        if best_sc > best_all:
            best_all = best_sc
    return best_all


def extra_controls(lang: str, n: int, first: int) -> None:
    """Score LANG on the real stream and on n shuffles, seeded by control number."""
    seq = parse_tokens(load_lines(TX_PATH), keep_c=False)
    pos = [i for i, t in enumerate(seq) if t != "|"]
    alph, bigrams = LANG_MODELS[lang]
    seed = 700 + list(LANG_MODELS).index(lang) * 10
    print("real", round(run_sa(seq, alph, bigrams, seed=seed), 4))
    for k in range(first, first + n):
        vals = [seq[i] for i in pos]
        random.Random(90000 + k).shuffle(vals)
        shuf = list(seq)
        for p, v in zip(pos, vals):
            shuf[p] = v
        print("control", k, round(run_sa(shuf, alph, bigrams, seed=80000 + k), 4), flush=True)


def main() -> None:
    if len(sys.argv) == 5 and sys.argv[1] == "--controls":
        extra_controls(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
        return
    lines = load_lines(TX_PATH)
    all_raw = [t for _, toks in lines for t in toks]
    print(f"[0] Loaded {len(lines)} lines, {len(all_raw)} active sign tokens, "
          f"{len(set(all_raw))} distinct raw base+diacritic tokens from {TX_PATH.name}\n")

    check_caret_rule(lines)

    toks_noc = parse_tokens(lines, keep_c=False)
    toks_c = parse_tokens(lines, keep_c=True)
    plain_noc = [t for t in toks_noc if t != "|"]
    pairs = [int(t) for t in plain_noc if t.isdigit() and 12 <= int(t) <= 55]
    d1 = [x // 10 for x in pairs]
    d2 = [x % 10 for x in pairs]
    print(f"\n[1b] Strict 2-digit pair block 12..55: n={len(pairs)}, MI(d1,d2)={mutual_info(d1, d2):.4f} bits")
    print(f"     Parsed NO_C stream: {len(plain_noc)} tokens, {len(set(plain_noc))} distinct types")

    check_cap_prefixes(lines)
    print()

    z2_n, z3_n, z4_n = check_repeats(toks_noc, "NO_C (caret nulls removed)", n_shuf=2000, seed=42)
    z2_c, z3_c, z4_c = check_repeats(toks_c, "WITH_C (caret tokens retained)", n_shuf=2000, seed=43)
    print(f"     Comparison (NO_C vs WITH_C): bigram z {z2_n:+.2f} vs {z2_c:+.2f} | "
          f"trigram z {z3_n:+.2f} vs {z3_c:+.2f} | "
          f"4gram z {z4_n:+.2f} vs {z4_c:+.2f}")

    # Equal-budget matched shuffled controls across Italian, Latin, French, and Spanish
    print("\n[3] Equal-budget homophonic SA matched-control tests (NO_C stream, 5 controls/language):")
    pos = [i for i, t in enumerate(toks_noc) if t != "|"]
    base_vals = [toks_noc[i] for i in pos]
    for lang_idx, (lang, (alph, bigrams)) in enumerate(LANG_MODELS.items()):
        rng = random.Random(2026 + lang_idx)
        vals = list(base_vals)
        real_sc = run_sa(toks_noc, alph, bigrams, steps=6000, restarts=3, seed=700 + lang_idx * 10)
        ctrl_scores = []
        for k in range(5):
            rng.shuffle(vals)
            shuf = list(toks_noc)
            for p, v in zip(pos, vals):
                shuf[p] = v
            ctrl_scores.append(run_sa(shuf, alph, bigrams, steps=6000, restarts=3, seed=701 + lang_idx * 10 + k))
        mu_c = sum(ctrl_scores) / len(ctrl_scores)
        sd_c = math.sqrt(sum((x - mu_c) ** 2 for x in ctrl_scores) / len(ctrl_scores))
        z_sa = (real_sc - mu_c) / (sd_c + 1e-9)
        print(f"    {lang:8s}: real={real_sc:.4f} vs controls={[round(x, 4) for x in ctrl_scores]} "
              f"(mean {mu_c:.4f} +/- {sd_c:.4f} | z={z_sa:+.2f})")
    print("    Note: with only 5 controls per language and 69 distinct types over 255 tokens,")
    print("    repeated bigrams/trigrams (e.g., 31 R 26 S) inflate SA scores slightly without yielding coherent plaintext.")


if __name__ == "__main__":
    main()
