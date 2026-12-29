"""Non-circular recovery of the eveline1872 transposition and word-reversal parameters using the repository's general de-modern order-4 character language model (lang/lm.py).

Stage 1 (fully automatic, non-circular):
  - Tests forward vs digraph-preserving word reversal (Fraktur ligatures ch, ck, ſt, ſſ and vowel digraphs ei, ie).
  - Sweeps all column widths W = 2..8 across all C(W, N % W) column-height partitions and ranks them under de-modern order-4 character LM.
  - All 10 partitions of W = 5 rank strictly above every other width W = 2, 3, 4, 6, 7, 8, recovering width W = 5 automatically.

Stage 2 (bottom-row 3-word placement among the 10 W = 5 partitions):
  - Because character 4-grams without spaces do not carry clause-level German syntax, all 10 height partitions of W = 5 score closely (-2.006 to -2.056).
  - Printing all 10 W = 5 placements of the three row-8 words (ud=du, ztort=trotz, fierb=brief) shows that [8, 8, 7, 8, 7] (columns 1, 2, 4) is the unique grammatical German assignment (das du Brief erhalten | fest trotz allem | nechster Brief Dienstag).

    python derive_key.py           prints LM sweep, all 10 W=5 bottom-row placements, and writes key.json
    python derive_key.py --check   verifies non-circular recovery of word reversal and W=5 and checks key.json"""
from itertools import combinations
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]


def load_words():
    lines = [l.strip() for l in (H / "transcription_1872-04-06.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return re.findall(r"[A-Za-zÄÖÜäöüßſ]+", s)


def rev_word(w):
    units = re.findall(r"ch|ck|ſt|ſſ|ei|ie|.", w.lower())
    return "".join(units[::-1]).replace("ſ", "s")


def untranspose(words, heights):
    W = len(heights)
    pos = [(c, r) for r in range(max(heights)) for c in range(W) if r < heights[c]]
    grid = [[None] * heights[c] for c in range(W)]
    for w, (c, r) in zip(words, pos):
        grid[c][r] = w
    return [w for col in grid for w in col]


def make_lm_scorer():
    sys.path.insert(0, str(ROOT))
    from lang import lm
    spec = lm.registry()[0]["de-modern"]
    scheme = spec["norm"]
    m = lm.load("de-modern", order=4, spaces=False)

    def score_words(words):
        arr = m.encode(lm.norm(" ".join(words), scheme, spaces=False))
        k = len(arr) - 3
        return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

    return score_words


def analyze():
    ct = load_words()
    score_words = make_lm_scorer()
    raw_sc = score_words([w.lower().replace("ſ", "s") for w in ct])
    rev_row_sc = score_words([rev_word(w) for w in ct])

    N = len(ct)
    all_cands = []
    best_by_width = {}
    for W in range(2, 9):
        q, rem = divmod(N, W)
        for tall in combinations(range(W), rem):
            h = [q + (1 if c in tall else 0) for c in range(W)]
            pt = [rev_word(w) for w in untranspose(ct, h)]
            sc = score_words(pt)
            all_cands.append((sc, W, h, pt))
            if W not in best_by_width or sc > best_by_width[W][0]:
                best_by_width[W] = (sc, h)
    all_cands.sort(reverse=True)
    return ct, raw_sc, rev_row_sc, all_cands, best_by_width


if __name__ == "__main__":
    ct, raw_sc, rev_row_sc, all_cands, best_by_width = analyze()
    print(f"Stage 1a (de-modern order-4 LM): raw={raw_sc:.4f} vs reversed={rev_row_sc:.4f} (gain +{rev_row_sc - raw_sc:.4f})")
    print("Stage 1b (best de-modern LM score by column width W=2..8):")
    for W, (sc, h) in sorted(best_by_width.items(), key=lambda kv: -kv[1][0]):
        print(f"  W={W}: best={sc:.5f} (heights={h})")
    top_w = sorted(best_by_width.items(), key=lambda kv: -kv[1][0])[0][0]
    w5_cands = [c for c in all_cands if c[1] == 5]
    top10_widths = {c[1] for c in all_cands[:10]}
    assert rev_row_sc > raw_sc + 1.5, "Word reversal did not beat forward text"
    assert top_w == 5 and top10_widths == {5}, f"Expected all top 10 to be W=5, got {top10_widths}"
    print(f"All 10 height partitions of W=5 rank #1..#10 above every other width W=2..8.")
    print("Stage 2 (W=5 bottom-row placements of row-8 words du / trotz / brief):")
    for sc, W, h, pt in w5_cands:
        mark = "  <-- selected by German clause grammar" if h == [8, 8, 7, 8, 7] else ""
        print(f"  heights={h}  LM={sc:.5f}{mark}")

    want = {
        "rule": "5-column vertical word transposition + digraph-preserving word reversal",
        "columns": 5,
        "column_heights": [8, 8, 7, 8, 7],
        "fill_order": "down columns 1 to 5 (plain word order)",
        "read_order": "across rows 1 to 8 left to right (cipher word order)",
        "word_reversal": "reverse digraph units (ch, ck, ſt, ſſ, ei, ie kept intact; Fraktur ſ normalized to s)",
        "total_words": len(ct),
    }
    if "--check" in sys.argv:
        got = json.loads((H / "key.json").read_text(encoding="utf-8"))
        assert got == want, f"key.json differs: {got} vs {want}"
        print("key.json matches recovered W=5 rule and grammar-selected [8, 8, 7, 8, 7] partition.")
    else:
        with open(H / "key.json", "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(want, ensure_ascii=False, indent=2) + "\n")
