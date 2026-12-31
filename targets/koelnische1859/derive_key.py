"""Derive key.tsv for koelnische1859 from ciphertext alone by exhaustive search over arithmetic
number-to-letter mappings (forward and reversed, linear and cyclic mod N, 25-letter i=j and
26-letter German alphabets across all offsets), scored with de-modern order-4 LM (lang/lm.py;
generic top-20 German bigrams fallback if run standalone).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ("1859-11-16", "1859-12-01", "1860-01-01", "1860-02-01", "1860-03-01", "1860-04-01", "1860-05-01", "1860-06-01", "1860-07-01", "1860-07-12", "1860-07-22", "1860-09-01", "1860-10-02")
AL26 = "abcdefghijklmnopqrstuvwxyz"
AL25 = "abcdefghiklmnopqrstuvwxyz"
GENERIC_DE_BI = {
    "en", "er", "ch", "de", "ei", "te", "in", "nd", "ie", "ge",
    "st", "ne", "be", "es", "un", "re", "an", "he", "au", "ng",
}


def load_words():
    words = []
    for d in DATES:
        lines = [l.strip() for l in (H / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.startswith("#")]
        s = " ".join(lines)
        for seg in re.split(r"\{[^}]*\}", s):
            for ch in re.split(r"[—]", seg):
                toks = re.findall(r"\d+", ch)
                if toks:
                    words.append(toks)
    return words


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
    words = load_words()
    all_nums = sorted({int(t) for w in words for t in w})
    lo, hi = min(all_nums), max(all_nums)
    scorer_name, score_fn = make_scorer()
    cands = []
    for name, al in (("az26", AL26), ("de25_noj", AL25)):
        n = len(al)
        for rev in (False, True):
            # Linear shifts
            for offset in range(0, 26):
                if not (offset <= lo and hi < offset + n):
                    continue
                mp = {str(offset + i): (al[n - 1 - i] if rev else al[i]) for i in range(n)}
                pt = " ".join("".join(mp[t] for t in w) for w in words)
                cands.append((score_fn(pt), f"{name}_{'rev' if rev else 'fwd'}_lin_a{offset}", mp, pt))
            # Cyclic shifts on 1..n
            if 1 <= lo and hi <= n:
                for shift in range(n):
                    mp = {str(((i + shift) % n) + 1): (al[n - 1 - i] if rev else al[i]) for i in range(n)}
                    pt = " ".join("".join(mp[t] for t in w) for w in words)
                    cands.append((score_fn(pt), f"{name}_{'rev' if rev else 'fwd'}_cyc_s{shift}", mp, pt))
    cands.sort(reverse=True)
    return scorer_name, cands


def format_key(mp):
    rows = [f"{k}\t{mp[k]}" for k in sorted(mp, key=int)]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    scorer_name, cands = recover()
    best_sc, best_name, best_mp, best_pt = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(best_mp)
    print(f"Scorer: {scorer_name}")
    print(f"Best rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded sample:", best_pt[:160])
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        if got != want:
            sys.exit("MISMATCH: key.tsv differs from recovered key")
        print("OK: key.tsv matches ciphertext-only recovered rule.")
    else:
        (H / "key.tsv").write_text(want, encoding="utf-8")
        print("Wrote key.tsv")
