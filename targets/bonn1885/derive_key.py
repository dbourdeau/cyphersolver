"""Derive key.tsv for bonn1885 from ciphertext alone by exhaustive search over 25- and 26-letter forward shifts and reversed-alphabet slides (Atbash family), scored with the repository's general de-modern order-4 character language model (lang/lm.py; with a generic top-20 German bigram fallback if run standalone).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
AL25 = "abcdefghiklmnopqrstuvwxyz"
AL26 = "abcdefghijklmnopqrstuvwxyz"

# Generic textbook top-20 German bigrams (fallback only if lang/lm.py is unavailable)
GENERIC_DE_BI = {
    "en", "er", "ch", "de", "ei", "te", "in", "nd", "ie", "ge",
    "st", "ne", "be", "es", "un", "re", "an", "he", "au", "ng",
}


def load_ct():
    lines = [l.strip() for l in (H / "transcription_1885-08-17.txt").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    s = "\n".join(lines).replace("-\n", "").replace("\n", " ")
    return s.lower().replace("ſ", "s").replace("\u0308", "")


def make_scorer():
    if (ROOT / "lang" / "lm.py").exists():
        sys.path.insert(0, str(ROOT))
        from lang import lm
        spec = lm.registry()[0]["de-modern"]
        scheme = spec["norm"]
        m = lm.load("de-modern", order=4, spaces=False)

        def score_lm(pt):
            arr = m.encode(lm.norm(pt, scheme, spaces=False))
            k = len(arr) - 3
            return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

        return "de-modern order-4 LM", score_lm

    def score_bi(pt):
        s = re.sub(r"[^a-z]", "", pt.lower())
        return sum(1 for i in range(len(s) - 1) if s[i:i+2] in GENERIC_DE_BI) / max(1, len(s) - 1)

    return "generic top-20 German bigrams", score_bi


def recover():
    ct = load_ct()
    scorer_name, score_fn = make_scorer()
    cands = []
    for name, al in (("de25_noj", AL25), ("az26", AL26)):
        n = len(al)
        for k in range(1, n):
            mp = {al[i]: al[(i + k) % n] for i in range(n)}
            pt = "".join(mp.get(c, c) for c in ct)
            cands.append((score_fn(pt), f"{name}_shift_{k:+d}", mp, pt))
        for k in range(n):
            mp = {al[i]: al[(k - i) % n] for i in range(n)}
            pt = "".join(mp.get(c, c) for c in ct)
            tag = f"{name}_atbash" if k == n - 1 else f"{name}_revslide_{k}"
            cands.append((score_fn(pt), tag, mp, pt))
    cands.sort(reverse=True)
    return scorer_name, cands


def format_key(mp):
    rows = []
    for c in AL25:
        rows.append(f"{c}\t{mp[c]}")
        if c == "f":
            rows.append("f\u0308\tü")
        if c == "s":
            rows.append(f"ſ\t{mp[c]}")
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
