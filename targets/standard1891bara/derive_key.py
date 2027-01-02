"""Derive key.tsv for standard1891bara from ciphertext alone by exhaustive search over all
linear word-length shift rules dec_shift(L) = (a * L + b) mod 26 (676 forward + 676 reversed = 1,352 rules),
scored with the repository's general en-modern order-4 character language model (lang/lm.py).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ("1891-05-16", "1891-09-22", "1891-09-26", "1892-09-10")
AL26 = "abcdefghijklmnopqrstuvwxyz"
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z]+")
MAX_LEN = 8


def load_words():
    out = []
    for dt in DATES:
        lines = [
            l.strip()
            for l in (H / f"transcription_{dt}.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        s = CLEAR_RE.sub(" ", " ".join(lines))
        out.extend(w.lower() for w in WORD_RE.findall(s))
    return out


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

    ws = load_words()
    cands = []
    for a in range(26):
        for b in range(26):
            if not (a == 0 and b == 0):
                pt_f = "".join(AL26[(AL26.index(c) + a * len(w) + b) % 26] for w in ws for c in w)
                cands.append((score_lm(pt_f), f"linear_a{a}_b{b}", ("fwd", a, b), pt_f))
            pt_r = "".join(AL26[(a * len(w) + b - AL26.index(c)) % 26] for w in ws for c in w)
            cands.append((score_lm(pt_r), f"revlinear_a{a}_b{b}", ("rev", a, b), pt_r))
    cands.sort(reverse=True)
    return cands


def format_key(rule):
    mode, a, b = rule
    rows = []
    for L in range(1, MAX_LEN + 1):
        for i, c in enumerate(AL26):
            p = AL26[(i + a * L + b) % 26] if mode == "fwd" else AL26[(a * L + b - i) % 26]
            rows.append(f"{L}/{c}\t{p}")
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    cands = recover()
    best_sc, best_name, best_rule, best_pt = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(best_rule)
    print("Scorer: en-modern order-4 LM (1,351 non-trivial linear/reversed word-length rules)")
    print(f"Best rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded sample:", best_pt[:120])
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
