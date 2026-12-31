"""Derive key.tsv for standard1889fourteen from ciphertext alone by exhaustive search over all 26-letter
forward shifts and reversed-alphabet slides (Atbash family), scored with the repository's
general en-modern order-4 character language model (lang/lm.py).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ('1889-06-04', '1889-06-20', '1889-06-24', '1889-06-28', '1889-07-09', '1889-07-13', '1889-12-04')
AL26 = "abcdefghijklmnopqrstuvwxyz"
CLEAR_RE = re.compile(r"\{[^}]*\}")


def load_ct():
    parts = []
    for dt in DATES:
        lines = [
            l.strip()
            for l in (H / f"transcription_{dt}.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        parts.append(CLEAR_RE.sub(" ", " ".join(lines)))
    return " ".join(parts).lower()


def recover():
    sys.path.insert(0, str(ROOT))
    from lang import lm

    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    m = lm.load("en-modern", order=4, spaces=False)

    def score_lm(pt):
        arr = m.encode(lm.norm(pt, scheme, spaces=False))
        k = len(arr) - 3
        return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

    ct = load_ct()
    cands = []
    for k in range(1, 26):
        mp = {AL26[i]: AL26[(i + k) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct)
        cands.append((score_lm(pt), f"shift_{k:+d}", mp, pt))
    for k in range(26):
        mp = {AL26[i]: AL26[(k - i) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct)
        tag = "atbash" if k == 25 else f"revslide_{k}"
        cands.append((score_lm(pt), tag, mp, pt))
    cands.sort(reverse=True)
    return cands


def format_key(mp):
    rows = [f"{c}\t{mp[c]}" for c in AL26]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    cands = recover()
    best_sc, best_name, best_mp, best_pt = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(best_mp)
    print("Scorer: en-modern order-4 LM")
    print(f"Best rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded sample:", best_pt[:140])
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
