"""Derive key.tsv for bristoltimes1864 from ciphertext alone by exhaustive search over all
26-letter forward shifts and reversed-alphabet slides (Atbash family), followed by exhaustive
26-letter scoring of every non-alphabetic cipher symbol appearing inside cipher words ("1", "2"),
using the repository's general en-modern order-4 character language model (lang/lm.py).

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
DATES = ("1864-03-05", "1864-04-09", "1864-06-11")
AL26 = "abcdefghijklmnopqrstuvwxyz"

GENERIC_EN_BI = {
    "th", "he", "in", "er", "an", "re", "on", "at", "en", "nd",
    "ti", "es", "or", "te", "of", "ed", "is", "it", "al", "ar",
}


def load_ct():
    chunks = []
    for d in DATES:
        lines = [
            l.strip()
            for l in (H / f"transcription_{d}.txt").read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")
        ]
        s = re.sub(r"\{[^}]*\}", "", " ".join(lines))
        chunks.append(s.lower())
    return " ".join(chunks)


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
    # Stage 1: exhaustive search over 26-letter shifts and reversed slides (non-letter digits stripped)
    ct_alpha = re.sub(r"[0-9]", "", ct)
    cands = []
    for k in range(1, 26):
        mp = {AL26[i]: AL26[(i + k) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct_alpha)
        cands.append((score_fn(pt), f"shift_{k:+d}", mp))
    for k in range(26):
        mp = {AL26[i]: AL26[(k - i) % 26] for i in range(26)}
        pt = "".join(mp.get(c, c) for c in ct_alpha)
        tag = "atbash" if k == 25 else f"revslide_{k}"
        cands.append((score_fn(pt), tag, mp))
    cands.sort(reverse=True)
    best_sc, best_name, best_mp = cands[0]
    second_sc, second_name = cands[1][0], cands[1][1]

    # Stage 2: for each digit symbol in the ciphertext, test all 26 plain letters exhaustively
    extras = sorted(set(re.findall(r"[0-9]", ct)))
    extra_report = {}
    full_mp = dict(best_mp)
    for sym in extras:
        scores = []
        for cand_ch in AL26:
            trial = dict(full_mp)
            trial[sym] = cand_ch
            pt = "".join(trial.get(c, c) for c in ct if c not in extras or c == sym)
            scores.append((score_fn(pt), cand_ch))
        scores.sort(reverse=True)
        full_mp[sym] = scores[0][1]
        extra_report[sym] = (scores[0], scores[1])

    best_pt = "".join(full_mp.get(c, c) for c in ct)
    return scorer_name, best_name, best_sc, second_name, second_sc, full_mp, extra_report, best_pt


def format_key(mp):
    rows = [f"{c}\t{mp[c]}" for c in AL26]
    for sym in ("1", "2"):
        if sym in mp:
            rows.append(f"{sym}\t{mp[sym]}")
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    scorer_name, best_name, best_sc, second_name, second_sc, full_mp, extra_report, best_pt = recover()
    want = format_key(full_mp)
    print(f"Scorer: {scorer_name}")
    print(f"Best base rule: {best_name} (score {best_sc:.4f} vs runner-up {second_name} {second_sc:.4f})")
    for sym, (top1, top2) in extra_report.items():
        print(f"Extra symbol '{sym}': best '{top1[1]}' ({top1[0]:.4f}) vs runner-up '{top2[1]}' ({top2[0]:.4f})")
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
