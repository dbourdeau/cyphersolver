"""Control: is the degree pattern a chance fit? The reading rests on the repeated group O T D O ("or the degree of")
after F D, S D, T D, each followed by the initials of the next Odd Fellows virtue in order (F; B L; T). Shuffle the
26 letters into the same line lengths 20000 times and count lines that still fit the pattern: line 3 = F D O T D O F,
line 4 = S D O T D O B L, line 5 = T D O T D O T, plus the run O T D O at positions 3-6 of lines 3-5.
Run: python control.py"""
import random

lines = ["TUW", "I", "FDOTDOF", "SDOTDOBL", "TDOTDOT"]
want = {2: "FDOTDOF", 3: "SDOTDOBL", 4: "TDOTDOT"}


def score(ls):
    s = sum(ls[i] == w for i, w in want.items())
    s += sum(ls[i][2:6] == "OTDO" for i in want)
    return s


real = score(lines)
letters = list("".join(lines))
rng = random.Random(3643)
best = 0
counts = {}
for _ in range(20000):
    rng.shuffle(letters)
    out, p = [], 0
    for ln in lines:
        out.append("".join(letters[p:p + len(ln)]))
        p += len(ln)
    s = score(out)
    counts[s] = counts.get(s, 0) + 1
    best = max(best, s)
print(f"real text: {real} of 6 pattern parts; 20000 shuffles: best {best}, counts {dict(sorted(counts.items()))}")
