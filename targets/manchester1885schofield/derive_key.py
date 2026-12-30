"""Derive key.tsv for manchester1885schofield from ciphertext alone by exhaustive search over all
51 Caesar shifts and reversed-alphabet slides plus optional single-symbol overrides, scored with
the repository's general en-modern order-4 character language model (lang/lm.py).

No cribs, wordlists, or target words are used: the solver evaluates all 51 base monoalphabetic
shifts/slides and all single-symbol overrides of each observed cipher letter, outputting the
19-symbol mapping on the attested cipher alphabet.

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered key"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ("1885-06-15",)
AL26 = "abcdefghijklmnopqrstuvwxyz"
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z]+")


def load_ct():
    parts = []
    for dt in DATES:
        lines = [
            l.strip()
            for l in (H / f"transcription_{dt}.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        s = CLEAR_RE.sub(" ", " ".join(lines))
        parts.extend(w.lower() for w in WORD_RE.findall(s))
    return " ".join(parts)


def recover():
    sys.path.insert(0, str(ROOT))
    from lang import lm

    spec = lm.registry()[0]["en-modern"]
    scheme = spec["norm"]
    m = lm.load("en-modern", order=4, spaces=True)

    def score_lm(pt):
        arr = m.encode(lm.norm(pt, scheme, spaces=True))
        k = len(arr) - 3
        return float(m.score_idx(arr)) / k if k > 0 else float("-inf")

    ct = load_ct()
    obs_syms = sorted(set(ch for ch in ct if ch in AL26))

    bases = []
    for k in range(1, 26):
        bases.append((f"shift_{k:+d}", {AL26[i]: AL26[(i + k) % 26] for i in range(26)}))
    for k in range(26):
        tag = "atbash" if k == 25 else f"revslide_{k}"
        bases.append((tag, {AL26[i]: AL26[(k - i) % 26] for i in range(26)}))

    cands = []
    for bname, bmp in bases:
        pt0 = "".join(bmp.get(c, c) for c in ct)
        cands.append((score_lm(pt0), bname, {s: bmp[s] for s in obs_syms}, pt0))
        for c_ov in obs_syms:
            for p_ov in AL26:
                if p_ov == bmp[c_ov]:
                    continue
                mp = dict(bmp)
                mp[c_ov] = p_ov
                pt = "".join(mp.get(c, c) for c in ct)
                cands.append((score_lm(pt), f"{bname}+{c_ov}->{p_ov}", {s: mp[s] for s in obs_syms}, pt))
    cands.sort(key=lambda x: x[0], reverse=True)
    return obs_syms, cands


def format_key(syms, mp):
    rows = [f"{c}\t{mp[c]}" for c in syms]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    obs_syms, cands = recover()
    best_sc, best_name, best_mp, best_pt = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(obs_syms, best_mp)
    print("Scorer: en-modern order-4 LM (spaced)")
    print(f"Best rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded:", best_pt)
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
