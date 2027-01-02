"""Independent fit of the four-row table on sheet 1 alone (Museo Soumaya Dec 2004, PDF p. 2).

Tests all 456,976 (26^4) four-row cyclic tables on the undoubted pairs of sheet 1 in transcription.txt
(first seven cipher runs, with zero input from sheet 2) and runs 1,000 within-run shuffles across all 26
fourth-row shifts using Cyphersolver's es-modern order-4 character language model.
"""
from __future__ import annotations

import math
import random
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
sys.path.insert(0, str(REPO))
from lang import lm as lang_lm  # noqa: E402

ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load_sheet1_runs() -> list[list[str]]:
    lines = []
    for raw in (ROOT / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if raw.startswith("# Sheet 2"):
            break
        if not raw.startswith("#") and raw.strip():
            lines.append(raw.strip())
    joined = re.sub(r"⟧\s*⟦", " ", " ".join(lines))
    return [
        [t.lstrip("?") for t in sp.replace("/", " ").split()]
        for sp in re.findall(r"⟦([^⟧]+)⟧", joined)
    ]


def decode_code(heads: str, code: str) -> str:
    if not code.isdigit() or len(code) != 2 or code == "00":
        return "?"
    n = int(code)
    r, o = divmod(n - 1, 26)
    return ABC[(ABC.index(heads[r]) + o) % 26].lower()


def main() -> None:
    runs = load_sheet1_runs()
    assert len(runs) == 7
    total_pairs = sum(len(r) for r in runs)
    undoubted = [c for r in runs for c in r if c.isdigit()]
    r4_und = sorted({(c, decode_code("EMCK", c).upper()) for c in undoubted if 79 <= int(c) <= 99})
    print(f"Sheet 1: {len(runs)} runs, {total_pairs} pairs, {len(undoubted)} undoubted pairs")
    print("Undoubted row-4 signs under K:", r4_und)

    corpus = (REPO / "lang/corpora/es-gutenberg.txt").read_text(encoding="utf-8", errors="ignore").lower()
    folded = "".join(c if "a" <= c <= "z" else " " for c in unicodedata.normalize("NFD", corpus))
    bg = Counter()
    for w in folded.split():
        for a, b in zip(w, w[1:]):
            bg[(ord(a) - 97, ord(b) - 97)] += 1
    tot = sum(bg.values()) + 0.5 * 676
    logp = [[math.log((bg[(i, j)] + 0.5) / tot) for j in range(26)] for i in range(26)]

    pair_counts = Counter()
    for run in runs:
        for c1, c2 in zip(run, run[1:]):
            if c1.isdigit() and c2.isdigit():
                r1, o1 = divmod(int(c1) - 1, 26)
                r2, o2 = divmod(int(c2) - 1, 26)
                pair_counts[(r1, o1, r2, o2)] += 1

    rr = {}
    for r1 in range(4):
        for r2 in range(4):
            items = [(o1, o2, cnt) for (a, o1, b, o2), cnt in pair_counts.items() if a == r1 and b == r2]
            mat = [[0.0] * 26 for _ in range(26)]
            for s1 in range(26):
                for s2 in range(26):
                    mat[s1][s2] = sum(cnt * logp[(s1 + o1) % 26][(s2 + o2) % 26] for o1, o2, cnt in items)
            rr[(r1, r2)] = mat

    top = []
    for s0 in range(26):
        b0 = rr[(0, 0)][s0][s0]
        for s1 in range(26):
            b01 = b0 + rr[(1, 1)][s1][s1] + rr[(0, 1)][s0][s1] + rr[(1, 0)][s1][s0]
            for s2 in range(26):
                b012 = (
                    b01 + rr[(2, 2)][s2][s2]
                    + rr[(0, 2)][s0][s2] + rr[(2, 0)][s2][s0]
                    + rr[(1, 2)][s1][s2] + rr[(2, 1)][s2][s1]
                )
                for s3 in range(26):
                    sc = (
                        b012 + rr[(3, 3)][s3][s3]
                        + rr[(0, 3)][s0][s3] + rr[(3, 0)][s3][s0]
                        + rr[(1, 3)][s1][s3] + rr[(3, 1)][s3][s1]
                        + rr[(2, 3)][s2][s3] + rr[(3, 2)][s3][s2]
                    )
                    if len(top) < 5 or sc > top[-1][0]:
                        top.append((sc, "".join(ABC[s] for s in (s0, s1, s2, s3))))
                        top.sort(reverse=True)
                        if len(top) > 5:
                            top.pop()

    print(f"Exhaustive 456,976-key search on sheet 1 undoubted pairs: #1={top[0][1]} ({top[0][0]:.2f}), #2={top[1][1]} ({top[1][0]:.2f})")
    assert top[0][1] == "EMCK"

    model = lang_lm.load("es-modern", order=4, spaces=False)

    def score_lm(rlist: list[list[str]], heads: str) -> float:
        acc, n = 0.0, 0
        for r in rlist:
            s = "".join(decode_code(heads, c) for c in r)
            for ch in re.findall(r"[a-z]{2,}", s):
                acc += model.score(ch)
                n += len(ch)
        return acc / n if n else -99.0

    shifts = sorted([(score_lm(runs, "EMC" + ABC[k]), ABC[k]) for k in range(26)], reverse=True)
    print(f"Row-4 es-modern scan: #1=EMC{shifts[0][1]} ({shifts[0][0]:.4f}), #2=EMC{shifts[1][1]} ({shifts[1][0]:.4f})")
    assert shifts[0][1] == "K"

    rng = random.Random(4202)
    beats = 0
    for _ in range(1000):
        shuf = [rng.sample(r, len(r)) for r in runs]
        if max(score_lm(shuf, "EMC" + ABC[k]) for k in range(26)) >= shifts[0][0]:
            beats += 1
    print(f"Within-run shuffle control (best of 26 row-4 shifts): {beats}/1000 reached EMCK")
    assert beats == 0


if __name__ == "__main__":
    main()
