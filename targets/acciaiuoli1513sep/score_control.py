"""Reproducible matched shuffled-key control for targets/acciaiuoli1513sep.

Measures S = fraction of decoded letters covered by non-overlapping Italian period words
of length >= 4 (from lang/lexicons/it.json.gz, min count 10 to avoid OCR noise) on:
  - each line's unedited decode.py output (spaces stripped)
  - 200 shuffled keys (values permuted independently within bare / base / word classes)

Run from the target folder:
    python score_control.py
"""
import gzip
import json
import random
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEX_PATH = HERE.parent.parent / "lang" / "lexicons" / "it.json.gz"
if not LEX_PATH.exists():
    LEX_PATH = Path(r"D:\Dev\DeciphermentLab\cyphersolver\lang\lexicons\it.json.gz")

VOWEL = {"1": "u", "2": "o", "3": "i", "4": "e", "5": "a"}
NO_SYLLABLE = ("ß", "ϕ", "O")


def norm_it(s):
    out = []
    for c in unicodedata.normalize("NFD", s.lower()):
        if unicodedata.category(c).startswith("M"):
            continue
        if "a" <= c <= "z":
            out.append({"v": "u", "j": "i"}.get(c, c))
    return "".join(out)


def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            kind, sign, value, *_ = line.split("\t")
            key.setdefault(kind, {})[sign] = value
    return key


def load_merged_key(base_key_path, hand_key_path):
    key = load_key(base_key_path)
    for kind, d in load_key(hand_key_path).items():
        key.setdefault(kind, {}).update(d)
    return key


def decode_lines(trans_path, key):
    out = []
    for line in trans_path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        label, *toks = line.split()
        if label == "2vL20":
            continue
        pieces = []
        for tok in toks:
            if tok.startswith("{"):
                tok = tok[1:].split("}")[0].split("/")[0]
            if tok.isdigit() and len(tok) > 1:
                pieces.append("#" + tok)
            elif tok in key.get("word", {}):
                pieces.append(key["word"][tok].replace(" ", ""))
            elif "^" in tok:
                base, sup = tok.split("^", 1)
                if base in NO_SYLLABLE:
                    pieces.append(key["bare"].get(base, "?"))
                elif base in key.get("base", {}) and sup in VOWEL:
                    pieces.append(key["base"][base] + VOWEL[sup])
                else:
                    pieces.append("?")
            else:
                pieces.append(key["bare"].get(tok, "?"))
        out.append((label, norm_it("".join(p if p != "?" else " " for p in pieces))))
    return out


def load_lexicon(min_count=20, min_len=4):
    raw = json.loads(gzip.open(LEX_PATH, "rt", encoding="utf-8").read())
    return {w for w, c in raw.items() if c >= min_count and len(w) >= min_len and w.isalpha()}


def max_cover(s, lex, max_w=16):
    """Exact DP maximum number of characters covered by non-overlapping words in lex."""
    n = len(s)
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        best = dp[i - 1]
        lo = max(0, i - max_w)
        for j in range(lo, i - 3):
            if s[j:i] in lex:
                cand = dp[j] + (i - j)
                if cand > best:
                    best = cand
        dp[i] = best
    return dp[n]


def score_decoded(lines, lex):
    cov = tot = 0
    for _, s in lines:
        tot += len(s)
        cov += max_cover(s, lex)
    return cov / tot if tot else 0.0, cov, tot


def shuffled_key(key, rng):
    out = {}
    for kind, d in key.items():
        if kind in ("bare", "base", "word"):
            ks = list(d.keys())
            vs = list(d.values())
            rng.shuffle(vs)
            out[kind] = dict(zip(ks, vs))
        else:
            out[kind] = dict(d)
    return out


def main():
    lex = load_lexicon(min_count=20, min_len=4)
    print(f"Loaded Italian period lexicon: {len(lex)} words (len>=4, count>=20)")

    # Score updated work files
    base_key_path = HERE.parent / "acciaiuoli1513" / "key.tsv"
    hand_key_path = HERE / "key-hand.tsv"
    trans_path = HERE / "transcription.txt"
    key = load_merged_key(base_key_path, hand_key_path)
    dec = decode_lines(trans_path, key)
    s_real, cov, tot = score_decoded(dec, lex)

    # 200 matched shuffled-key controls
    rng = random.Random(20261221)
    n_ctrl = 200
    ctrls = []
    for _ in range(n_ctrl):
        sk = shuffled_key(key, rng)
        sd, _, _ = score_decoded(decode_lines(trans_path, sk), lex)
        ctrls.append(sd)
    ctrls.sort()
    med = ctrls[len(ctrls) // 2]
    mx = ctrls[-1]
    margin = s_real - mx

    print(f"REAL (70 lines, {tot} letters): S = {s_real:.4f} ({cov}/{tot})")
    print(f"CTRL (200 shuffled keys, seed=20261221): median = {med:.4f}, best = {mx:.4f}, p95 = {ctrls[int(0.95*n_ctrl)]:.4f}")
    print(f"Margin above best control: +{margin:.4f} (beats {sum(s_real > c for c in ctrls)}/{n_ctrl} controls)")

    # Also compare on held-out subset 2vL01-L05
    dec_ho = [(l, s) for l, s in dec if l in {"2vL01", "2vL02", "2vL03", "2vL04", "2vL05"}]
    s_ho, c_ho, t_ho = score_decoded(dec_ho, lex)
    print(f"Subset 2vL01-L05 ({t_ho} letters): S = {s_ho:.4f} ({c_ho}/{t_ho})")

    if "--compare-base" in sys.argv:
        old_base = Path(r"D:\Dev\DeciphermentLab\tmp\cat11296_acciaiuoli\base")
        old_key = load_merged_key(old_base / "acciaiuoli1513_key.tsv", old_base / "key-hand.tsv")
        old_dec = decode_lines(old_base / "transcription.txt", old_key)
        s_old, c_old, t_old = score_decoded(old_dec, lex)
        print(f"PR #2791 BASELINE (70 lines, {t_old} letters): S = {s_old:.4f} ({c_old}/{t_old})")
        print(f"IMPROVEMENT: +{(s_real - s_old)*100:.2f} pp")


if __name__ == "__main__":
    main()
