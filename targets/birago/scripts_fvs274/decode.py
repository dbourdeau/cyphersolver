"""Decode Birago's number code (13 Nov 1571 and 8 Jan 1572) and test the key against scrambled keys.
Run:  python decode.py   (needs italian_4gram.npy: python italian_model.py)
The code is not self-separating (39 is m, but 3 then 9 is 'in'), so the split that reads best as Italian is chosen
with a 4-letter Italian model (italian_4gram.npy: Guicciardini's Storia d'Italia plus Birago's April 1571 letter)."""
import random, re, sys, textwrap
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
AL = "abcdefghilmnopqrstuz"; IX = {c: i for i, c in enumerate(AL)}
LM = np.load(HERE / "italian_4gram.npy")
LETTERS = {"a": "2", "e": "0", "i": "3", "o": "4", "n": "9", "r": "8", "u": "19", "s": "15", "t": "59", "c": "54", "f": "51",
           "h": "81", "p": "85", "g": "89", "d": "01", "q": "04", "l": "40", "b": "24", "m": "39", "z": "94"}
DOUBLES = {"a": "bb", "b": "cc", "c": "dd", "f": "ll", "g": "mm", "h": "nn", "l": "rr", "m": "ss", "n": "tt", "p": "pp"}
WORDS = {"[41]": "che", "[21]": "per", "[18]": "di", "[10]": "con", "[25]": "non"}        # two-figure groups with dots
FILLERS = {"÷", "76", "7", "6", "+"}                                                       # carry no letters
def read(name):
    t = "\n".join(l for l in (HERE / name).read_text().splitlines() if not l.startswith("#"))
    out = []
    for tok in re.findall(r"\{[^}]*\}|\S+", t): out.append(tok)
    return out
def best_split(run, lex):
    """run: list of single figures. Returns list of (figures, letters) reading best as Italian."""
    n = len(run); H = [dict() for _ in range(n + 1)]; H[0][()] = (0.0, ())
    for i in range(n):
        for ctx, (sc, seg) in sorted(H[i].items(), key=lambda x: -x[1][0])[:200]:
            for L in (1, 2):
                fig = "".join(run[i:i+L])
                if len(fig) < L or fig not in lex: continue
                s2, c2 = sc, ctx
                for ch in lex[fig]:
                    c3 = c2 + (IX[ch],); s2 += LM[c3[-4], c3[-3], c3[-2], c3[-1]] if len(c3) >= 4 else -2.6; c2 = c3[-3:]
                if c2 not in H[i+L] or s2 > H[i+L][c2][0]: H[i+L][c2] = (s2, seg + (lex[fig],))
            if run[i].isdigit() and (ctx not in H[i+1] or sc - 25 > H[i+1][ctx][0]): H[i+1][ctx] = (sc - 25, seg + ("?",))   # unreadable figure
    return max(H[n].values(), key=lambda x: x[0])
def decode(tokens, letters=LETTERS, show_unknown=True):
    """Returns (text, model score, letters scored). Stretches between unknown groups are split with the model."""
    lex = {v: k for k, v in letters.items()}
    out, run, pre, score, n = [], [], "", 0.0, 0
    def flush():
        nonlocal run, score, n
        if not run: return
        # letters already fixed (doubles, small words) travel inside the run as ready-made units
        figs, fixed = [], {}
        for x in run:
            if x.isdigit(): figs.append(x)
            else: key = chr(0xE000 + len(fixed)); fixed[key] = x; figs.append(key)
        lx = dict(lex); lx.update(fixed)
        sc, seg = best_split(figs, lx); out.append("".join(seg)); score += sc; n += sum(len(s) for s in seg); run = []
    for tok in tokens:
        if tok in FILLERS: continue
        if tok.isdigit(): run.append(tok)
        elif tok in DOUBLES: run.append(DOUBLES[tok])
        elif tok in WORDS: run.append(WORDS[tok])
        else:
            flush()
            if show_unknown: out.append(" " + tok + " ")
    flush()
    return "".join(out), score, n
def control(tokens, trials=300, seed=1):
    """Does the key beat keys in which the same figure-groups are dealt out to the letters at random?"""
    real = decode(tokens, show_unknown=False); r = real[1] / real[2]; rng = random.Random(seed); better = 0; scores = []
    ks, vs = list(LETTERS), list(LETTERS.values())
    for _ in range(trials):
        rng.shuffle(vs); t, s, n = decode(tokens, dict(zip(ks, vs)), show_unknown=False); scores.append(s / n); better += s / n >= r
    return r, sum(scores) / len(scores), max(scores), better, trials
if __name__ == "__main__":
    for name in ("november_cipher.txt", "january_cipher.txt"):
        toks = read(name); text, s, n = decode(toks)
        print(name); print(textwrap.fill(text, 110, initial_indent="   ", subsequent_indent="   "))
        if "--no-control" not in sys.argv:
            r, mean, best, better, trials = control(toks)
            print(f"   fit to Italian per letter: {r:.2f}   scrambled keys: average {mean:.2f}, best {best:.2f}; {better} of {trials} as good\n")
