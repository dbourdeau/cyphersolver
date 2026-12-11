"""Reading aid, not a test: for each line of the Amherst letter, the best decode at each of the five phases and with one
phase change at any sign (a sign dropped or added), scored by letters covered by words of 3+ letters from
verification/wordlist.txt. Prints one line per cipher line; a change is shown only when it adds more than 3 letters.
This is how phases_amherst_1759-06-29.tsv was made (the per-line phases are test 2's variant V3; the one change inside
a line, page 458 line 4, was chosen here after the test).  Run: python -I targets/amherst1759/scripts/retry_phases.py"""
import sys
from pathlib import Path
T = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(T / 'scripts'))
from decode import A, DEC
WORDS = set((T / 'verification' / 'wordlist.txt').read_text().split())

def dec(s, ph): return ''.join(DEC.get(((k + ph) % 5, x), '?') for k, x in enumerate(s))

def cov(t):
    n = len(t); b = [0] * (n + 1)
    for i in range(1, n + 1):
        b[i] = b[i - 1]
        for L in range(3, min(16, i) + 1):
            if t[i - L:i] in WORDS: b[i] = max(b[i], b[i - L] + L)
    return b[n]

for pg in ('p0457', 'p0458'):
    for n, line in enumerate((T / 'transcriptions' / f'settled_{pg}.txt').read_text().splitlines(), 1):
        s = [x for x in line.split() if x in A]
        if not s: continue
        best = max((cov(dec(s, ph)), dec(s, ph), f'phase {ph}') for ph in range(5))
        for k in range(3, len(s) - 2):
            for p1 in range(5):
                for p2 in range(5):
                    if p1 == p2: continue
                    t = dec(s[:k], p1) + '|' + dec(s[k:], p2)
                    c = cov(t.replace('|', ''))
                    if c > best[0] + 3: best = (c, t, f'phases {p1}/{p2} at sign {k}')
        print(pg, n, best[2], best[1])
