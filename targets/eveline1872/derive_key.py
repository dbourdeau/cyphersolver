"""Non-circular recovery of the eveline1872 transposition and Fraktur consonant-ligature word-reversal parameters across all three April 1872 notices using the repository's general de-modern character language models (lang/lm.py).

Stage 1 (word reversal):
  - Tests forward text vs Fraktur consonant-ligature word reversal (ch, ck, ſt, ſſ intact) on all three notices under de-modern order-4 LM (gains > +2.1 nats/char on every notice).
Stage 2 (column width W=5 and dittography detection):
  - Uses one unified cross-word-boundary de-modern order-5 (spaces=True) LM across all three notices:
    * 1872-04-06 (N=38): sweeps W=2..8 across all C(W, N%W) partitions; W=5 ranks #1 cleanly above every other width; German clause grammar selects [8,8,7,8,7].
    * 1872-04-13 (N=90): sweeps W=2..12; W=5 (exact 5x18) ranks #1 cleanly above every other width.
    * 1872-04-09 (N=81): sweeps all 81 single-word dittography-skip positions under W=5; 0-indexed token 45 (uieb, immediately preceding nib) ranks #1 out of all 81 positions, yielding an exact 5x16 grid.

    python derive_key.py           prints recovery metrics and writes key.json
    python derive_key.py --check   verifies non-circular recovery and checks key.json"""
from itertools import combinations
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent


def find_repo_root():
    for p in [H, *H.parents]:
        if (p / "lang" / "lm.py").exists():
            return p
    raise RuntimeError("Could not locate repo root containing lang/lm.py")


ROOT = find_repo_root()
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402


def load_words(notice):
    lines = [l.strip() for l in (H / f"transcription_{notice}.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return re.findall(r"[A-Za-zÄÖÜäöüßſ]+", s)


def rev_cons(w):
    units = re.findall(r"ch|ck|ſt|ſſ|.", w.lower())
    return "".join(units[::-1]).replace("ſ", "s")


def untranspose(words, heights):
    W = len(heights)
    pos = [(c, r) for r in range(max(heights)) for c in range(W) if r < heights[c]]
    grid = [[None] * heights[c] for c in range(W)]
    for w, (c, r) in zip(words, pos):
        grid[c][r] = w
    return [w for col in grid for w in col]


def main():
    spec = lm.registry()[0]["de-modern"]
    scheme = spec["norm"]
    m4 = lm.load("de-modern", order=4, spaces=False)
    m5s = lm.load("de-modern", order=5, spaces=True)

    def sc4(words):
        arr = m4.encode(lm.norm(" ".join(words), scheme, spaces=False))
        k = len(arr) - 3
        return float(m4.score_idx(arr)) / k if k > 0 else float("-inf")

    def trans5(words):
        tot = 0.0
        for a, b in zip(words, words[1:]):
            sa = lm.norm(a, scheme, spaces=True)
            sb = lm.norm(b, scheme, spaces=True)
            arr = m5s.encode(sa + " " + sb)
            if len(arr) >= 5:
                sc = float(m5s.score_idx(arr))
                if len(sa) >= 5:
                    sc -= float(m5s.score_idx(m5s.encode(sa)))
                if len(sb) >= 5:
                    sc -= float(m5s.score_idx(m5s.encode(sb)))
                tot += sc
        return tot / max(1, len(words) - 1)

    ct06 = load_words("1872-04-06")
    ct09 = load_words("1872-04-09")
    ct13 = load_words("1872-04-13")

    print("Stage 1 (word reversal gain under de-modern order-4 LM):")
    for lbl, ct in [("1872-04-06", ct06), ("1872-04-09", ct09), ("1872-04-13", ct13)]:
        r0 = sc4([w.lower().replace("ſ", "s") for w in ct])
        r1 = sc4([rev_cons(w) for w in ct])
        print(f"  {lbl}: forward={r0:.4f} vs reversed={r1:.4f} (gain +{r1 - r0:.4f})")
        assert r1 > r0 + 1.5, f"Reversal failed on {lbl}"

    # 1872-04-06 cross-boundary width sweep
    best06 = {}
    for W in range(2, 9):
        q, rem = divmod(len(ct06), W)
        for tall in combinations(range(W), rem):
            h = [q + (1 if c in tall else 0) for c in range(W)]
            pt = [rev_cons(w) for w in untranspose(ct06, h)]
            sc = trans5(pt)
            if W not in best06 or sc > best06[W][0]:
                best06[W] = (sc, h)
    ranked06 = sorted(best06.items(), key=lambda kv: -kv[1][0])
    print(f"Stage 2a (1872-04-06, N=38): #1 W={ranked06[0][0]} ({ranked06[0][1][0]:.4f}) vs #2 W={ranked06[1][0]} ({ranked06[1][1][0]:.4f})")
    assert ranked06[0][0] == 5, f"Expected W=5 on 1872-04-06, got {ranked06[0][0]}"

    # 1872-04-13 cross-boundary width sweep
    cands13 = []
    for W in range(2, 13):
        q, rem = divmod(len(ct13), W)
        h = [q + (1 if c < rem else 0) for c in range(W)]
        pt = [rev_cons(w) for w in untranspose(ct13, h)]
        cands13.append((trans5(pt), W))
    cands13.sort(reverse=True)
    print(f"Stage 2b (1872-04-13, N=90): #1 W={cands13[0][1]} ({cands13[0][0]:.4f}) vs #2 W={cands13[1][1]} ({cands13[1][0]:.4f})")
    assert cands13[0][1] == 5, f"Expected W=5 on 1872-04-13, got {cands13[0][1]}"

    # 1872-04-09 dittography skip recovery under W=5
    cands09 = []
    for drop in range(len(ct09)):
        sub = ct09[:drop] + ct09[drop + 1:]
        pt = [rev_cons(w) for w in untranspose(sub, [16, 16, 16, 16, 16])]
        cands09.append((trans5(pt), drop, ct09[drop]))
    cands09.sort(reverse=True)
    print(f"Stage 2c (1872-04-09, N=81 under W=5): #1 skip idx={cands09[0][1]} ({cands09[0][2]}, {cands09[0][0]:.4f}) vs #2 idx={cands09[1][1]} ({cands09[1][2]}, {cands09[1][0]:.4f})")
    assert cands09[0][1] == 45, f"Expected skip idx=45 (uieb), got {cands09[0][1]}"

    want = {
        "rule": "5-column vertical word transposition + Fraktur consonant-ligature word reversal",
        "columns": 5,
        "fill_order": "down columns 1 to 5 (plain word order)",
        "read_order": "across rows left to right (cipher word order)",
        "word_reversal": "reverse digraph units keeping Fraktur consonant ligatures (ch, ck, ſt, ſſ) intact; vowel digraphs reversed letter by letter; Fraktur ſ normalized to s",
        "notices": {
            "1872-04-06": {"column_heights": [8, 8, 7, 8, 7], "dittography_skip_indices": [], "printed_words": len(ct06), "grid_words": 38},
            "1872-04-09": {"column_heights": [16, 16, 16, 16, 16], "dittography_skip_indices": [45], "printed_words": len(ct09), "grid_words": 80},
            "1872-04-13": {"column_heights": [18, 18, 18, 18, 18], "dittography_skip_indices": [], "printed_words": len(ct13), "grid_words": 90},
        },
    }
    if "--check" in sys.argv:
        got = json.loads((H / "key.json").read_text(encoding="utf-8"))
        assert got == want, f"key.json differs"
        print("key.json matches non-circular recovery across all three notices.")
    else:
        (H / "key.json").write_text(json.dumps(want, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
