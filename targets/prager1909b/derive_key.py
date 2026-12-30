"""Derive key.tsv for prager1909b from ciphertext alone by exhaustive search over arithmetic
number-to-letter mappings (forward and reversed 25- and 26-letter German alphabets across all
starting offsets 0..25), scored with the repository's general de-modern order-4 character
language model (lang/lm.py; generic top-20 German bigram fallback if run standalone).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ("1909-04-19", "1909-04-21", "1909-04-30", "1909-05-16", "1909-05-25", "1909-06-02", "1909-06-06", "1909-06-14a", "1909-06-14b", "1909-06-15", "1909-06-16", "1909-06-20", "1909-06-22", "1909-06-23", "1909-06-25", "1909-06-29", "1909-07-04", "1909-07-06", "1909-07-08", "1909-07-09", "1909-07-13a", "1909-07-13b", "1909-07-17a", "1909-07-17b", "1909-07-20", "1909-07-23")
AL26 = "abcdefghijklmnopqrstuvwxyz"
AL25 = "abcdefghiklmnopqrstuvwxyz"
GENERIC_DE_BI = {
    "en", "er", "ch", "de", "ei", "te", "in", "nd", "ie", "ge",
    "st", "ne", "be", "es", "un", "re", "an", "he", "au", "ng",
}


def load_runs():
    runs = []
    for d in DATES:
        lines = [l.strip() for l in (H / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines()
                 if l.strip() and not l.startswith("#")]
        s = " ".join(lines)
        for seg in re.split(r"\{[^}]*\}", s):
            toks = re.findall(r"\d+", seg)
            if toks:
                runs.append(toks)
    return runs


def make_scorer():
    if (ROOT / "lang" / "lm.py").exists():
        sys.path.insert(0, str(ROOT))
        from lang import lm
        spec = lm.registry()[0]["de-modern"]
        scheme = spec["norm"]
        m = lm.load("de-modern", order=4, spaces=False)

        def score_lm(pt, cov):
            arr = m.encode(lm.norm(pt, scheme, spaces=False))
            k = len(arr) - 3
            if k <= 0 or cov < 0.95:
                return float("-inf")
            return float(m.score_idx(arr)) / k

        return "de-modern order-4 LM", score_lm

    def score_bi(pt, cov):
        if cov < 0.95:
            return float("-inf")
        s = re.sub(r"[^a-z]", "", pt.lower())
        return sum(1 for i in range(len(s) - 1) if s[i:i+2] in GENERIC_DE_BI) / max(1, len(s) - 1)

    return "generic top-20 German bigrams", score_bi


def recover():
    runs = load_runs()
    total_tok = sum(len(r) for r in runs)
    scorer_name, score_fn = make_scorer()
    cands = []
    for name, al in (("az26", AL26), ("de25_noj", AL25)):
        n = len(al)
        for rev in (False, True):
            for offset in range(0, 26):
                mp = {str(offset + i): (al[n - 1 - i] if rev else al[i]) for i in range(n)}
                in_range = sum(1 for r in runs for t in r if t in mp)
                cov = in_range / total_tok
                if cov < 0.95:
                    continue
                pt = " ".join("".join(mp[t] for t in r if t in mp) for r in runs)
                tag = f"{name}_{'rev' if rev else 'fwd'}_a{offset}"
                cands.append((score_fn(pt, cov), tag, mp, pt, cov))
    cands.sort(reverse=True)
    return scorer_name, cands


def format_key(mp):
    rows = [f"{k}\t{mp[k]}" for k in sorted(mp, key=int)]
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    scorer_name, cands = recover()
    best_sc, best_name, best_mp, best_pt, best_cov = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]
    want = format_key(best_mp)
    print(f"Scorer: {scorer_name}")
    print(f"Best rule: {best_name} (score {best_sc:.4f}, cov {best_cov:.4f} vs runner-up {second_name} {second_sc:.4f})")
    print("Decoded sample:", best_pt[:160])
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
