"""Derive key.tsv for dailytelegraph1877zz from ciphertext alone using non-circular simulated
annealing scored with the repository's general en-modern order-4 character language model (lang/lm.py).

No cribs, wordlists, or target words are used: the solver optimizes a bijective mapping from the
22 observed alphanumeric cipher symbols onto the 26-letter English alphabet using only en-modern
character 4-grams.

    python derive_key.py           writes key.tsv and prints the recovered mapping
    python derive_key.py --check   verifies key.tsv matches the recovered mapping"""
import math
import pathlib
import random
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
AL26 = list("abcdefghijklmnopqrstuvwxyz")
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z0-9]+")


def load_words():
    lines = [
        l.strip()
        for l in (H / "transcription_1877-05-07.txt").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.startswith("#")
    ]
    s = CLEAR_RE.sub(" ", " ".join(lines))
    return [w.lower() for w in WORD_RE.findall(s)]


def recover():
    sys.path.insert(0, str(ROOT))
    from lang import lm

    m = lm.load("en-modern", order=4)
    ws = load_words()
    ct_text = " ".join(ws)
    syms = sorted(set(ch for ch in ct_text if ch != " "))
    sidx = [-1 if ch == " " else syms.index(ch) for ch in ct_text]

    def decode(arr):
        return "".join(" " if k == -1 else arr[k] for k in sidx)

    rng = random.Random(42)
    best_sc = -1e18
    best_mp = None
    for _ in range(30):
        arr = AL26[:]
        rng.shuffle(arr)
        cur_sc = float(m.score(decode(arr)))
        for step in range(5000):
            t = 12.0 * (0.15 / 12.0) ** (step / 5000.0)
            i = rng.randrange(len(syms))
            j = rng.randrange(26)
            if i == j:
                continue
            arr[i], arr[j] = arr[j], arr[i]
            cand_sc = float(m.score(decode(arr)))
            diff = cand_sc - cur_sc
            if diff >= 0 or rng.random() < math.exp(diff / t):
                cur_sc = cand_sc
            else:
                arr[i], arr[j] = arr[j], arr[i]
        if cur_sc > best_sc:
            best_sc = cur_sc
            best_mp = {s: arr[k] for k, s in enumerate(syms)}

    return best_sc, syms, best_mp, "".join(" " if c == " " else best_mp[c] for c in ct_text)


def format_key(syms, mp):
    rows = [f"{s}\t{mp[s]}" for s in syms]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    best_sc, syms, best_mp, best_pt = recover()
    want = format_key(syms, best_mp)
    print("Scorer: en-modern order-4 LM (spaced)")
    print(f"Recovered {len(syms)} symbols (total log-prob {best_sc:.4f})")
    print("Decoded:", best_pt)
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
