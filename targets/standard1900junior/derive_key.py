"""Derive key.tsv for standard1900junior from ciphertext alone by exhaustive search over all 26-letter
forward shifts and reversed-alphabet slides (Atbash family), scored with the repository's
general en-modern order-4 character language model (lang/lm.py; generic English bigram fallback
if run standalone).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
AL26 = "abcdefghijklmnopqrstuvwxyz"

GENERIC_EN_BI = {
    "th", "he", "in", "er", "an", "re", "on", "at", "en", "nd",
    "ti", "es", "or", "te", "of", "ed", "is", "it", "al", "ar",
}


def load_ct():
    lines = [
        l.strip()
        for l in (H / "transcription_1900-01-25.txt").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.startswith("#")
    ]
    return " ".join(lines).lower()


def make_scorer():
    if (ROOT / "lang" / "lm.py").exists():
        sys.path.insert(0, str(ROOT))
        from lang import lm
        spec = lm.registry()[0]["en-modern"]
        scheme = spec["norm"]
        m = lm.load("en-modern", order=4, spaces=False)

        def score_lm(pt):
            arr = m.encode(lm.norm(pt, scheme, spaces=False))
            k = len(arr) - 3
            return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

        return "en-modern order-4 LM", score_lm

    def score_bi(pt):
        s = re.sub(r"[^a-z]", "", pt.lower())
        return sum(1 for i in range(len(s) - 1) if s[i:i+2] in GENERIC_EN_BI) / max(1, len(s) - 1)

    return "generic top-20 English bigrams", score_bi


def recover():
    ct = load_ct()
    scorer_name, score_fn = make_scorer()
    cands = []
    for k in range(1, 26):
        mp = {AL26[i]: AL26[(i + k) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct)
        cands.append((score_fn(pt), f"shift_{k:+d}", mp, pt))
    for k in range(26):
        mp = {AL26[i]: AL26[(k - i) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct)
        tag = "atbash" if k == 25 else f"revslide_{k}"
        cands.append((score_fn(pt), tag, mp, pt))
    cands.sort(reverse=True)
    return scorer_name, cands


def format_key(mp):
    rows = [f"{c}\t{mp[c]}" for c in AL26]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    scorer_name, cands = recover()
    best_sc, best_name, best_mp, best_pt = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(best_mp)
    print(f"Scorer: {scorer_name}")
    print(f"Best rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded:", best_pt)
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
