"""Derive key.tsv for standard1890zit from ciphertext alone by exhaustive search over all
26 x 26 = 676 period-2 word-alternating shift pairs (s1, s2) (which includes all 26 period-1
monoalphabetic shifts where s1 == s2), scored with the repository's general en-modern order-4
character language model (lang/lm.py).

A generic 2-state Viterbi word-phase decoder (zero cost to alternate 1 <-> 2, fixed penalty to
repeat a phase when a compositor omits a space between two adjacent words) evaluates each pair
(s1, s2) without hardcoding any word position or crib.

    python derive_key.py           writes key.tsv and prints top candidates
    python derive_key.py --check   verifies key.tsv matches the top-scoring recovered rule"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[1]
AL26 = "abcdefghijklmnopqrstuvwxyz"
CLEAR_RE = re.compile(r"\{[^}]*\}")
WORD_RE = re.compile(r"[A-Za-z]+")
SKIP_PENALTY = 12.0


def load_words():
    lines = [
        l.strip()
        for l in (H / "transcription_1890-12-05.txt").read_text(encoding="utf-8").splitlines()
        if l.strip() and not l.startswith("#")
    ]
    s = CLEAR_RE.sub(" ", " ".join(lines))
    return [w.lower() for w in WORD_RE.findall(s)]


def shift_word(w, s):
    return "".join(AL26[(ord(c) - 97 + s) % 26] for c in w)


def viterbi_decode(m, words, s1, s2):
    shifts = (s1, s2)
    n = len(words)
    # Precompute word scores under each shift with surrounding spaces
    wsc = [[float(m.score(" " + shift_word(w, sh) + " ")) for sh in shifts] for w in words]
    dp = [[0.0, 0.0] for _ in range(n)]
    back = [[0, 0] for _ in range(n)]
    dp[0][0] = wsc[0][0]
    dp[0][1] = wsc[0][1] - SKIP_PENALTY  # prefer starting at phase 0
    for i in range(1, n):
        for cur in (0, 1):
            alt = 1 - cur
            cand_alt = dp[i - 1][alt] + wsc[i][cur]
            cand_same = dp[i - 1][cur] + wsc[i][cur] - SKIP_PENALTY
            if cand_alt >= cand_same:
                dp[i][cur] = cand_alt
                back[i][cur] = alt
            else:
                dp[i][cur] = cand_same
                back[i][cur] = cur
    state = 0 if dp[n - 1][0] >= dp[n - 1][1] else 1
    phases = [0] * n
    for i in range(n - 1, -1, -1):
        phases[i] = state
        state = back[i][state]
    dec_words = [shift_word(words[i], shifts[phases[i]]) for i in range(n)]
    full_score = float(m.score(" ".join(dec_words)))
    return full_score, phases, dec_words


def recover():
    sys.path.insert(0, str(ROOT))
    from lang import lm

    m = lm.load("en-modern", order=4)
    ws = load_words()
    # First screen all 676 pairs by strict alternation on the first half + full Viterbi on top 30
    quick = []
    for s1 in range(26):
        for s2 in range(26):
            dec = " ".join(shift_word(w, s1 if i % 2 == 0 else s2) for i, w in enumerate(ws))
            quick.append((float(m.score(dec)), s1, s2))
    quick.sort(reverse=True)
    # Full Viterbi evaluation on top 40 pairs (plus all 26 period-1 shifts)
    seen = set()
    cands = []
    for _, s1, s2 in quick[:40]:
        seen.add((s1, s2))
        sc, phases, dec_ws = viterbi_decode(m, ws, s1, s2)
        cands.append((sc, s1, s2, phases, " ".join(dec_ws)))
    for s in range(26):
        if (s, s) not in seen:
            sc, phases, dec_ws = viterbi_decode(m, ws, s, s)
            cands.append((sc, s, s, phases, " ".join(dec_ws)))
    cands.sort(key=lambda x: (round(x[0], 6), x[3][0] == 0, -x[1], -x[2]), reverse=True)
    return cands


def format_key(s1, s2):
    rows = []
    for phase, sh in ((1, s1), (2, s2)):
        for i, c in enumerate(AL26):
            rows.append(f"{phase}/{c}\t{AL26[(i + sh) % 26]}")
    return "cipher\tplain\n" + "\n".join(rows) + "\n"


if __name__ == "__main__":
    cands = recover()
    best_sc, s1, s2, phases, best_pt = cands[0]
    sec_sc, r1, r2 = cands[1][0], cands[1][1], cands[1][2]
    want = format_key(s1, s2)
    print("Scorer: en-modern order-4 LM (spaced)")
    print(f"Best rule: period-2 word shifts (+{s1}, +{s2}) (total {best_sc:.2f} vs runner-up (+{r1}, +{r2}) {sec_sc:.2f})")
    print("Decoded:", best_pt)
    if "--check" in sys.argv:
        got = (H / "key.tsv").read_text(encoding="utf-8")
        assert got == want, "key.tsv differs from derived key"
        print("key.tsv matches derived key.")
    else:
        with open(H / "key.tsv", "w", encoding="utf-8", newline="\n") as f:
            f.write(want)
