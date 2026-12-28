"""Key test on three more letters of NA 1.01.02 inv. 6881 with clear copies (28 Dec 2026): 5 Jun, 13 Mar and 13 Feb 1755.

For each letter (source_<label>_cipher.txt, source_<label>_clear.txt), every group that key.tsv values from OTHER letters,
as it stood before this test (not letter-section groups, not doubtful shapes) is looked for in the clerk's copy near its place: the cipher position
mapped in proportion onto the clear words, +-20 words, one to three clear words, matched by rule 3 of the written test of
25 Dec 2026 (decode.given: spelling folded, stems of 4 letters or more). Control: the same values dealt out at random
among the same groups, 500 times (seed 1755). The rule is crude: it misses syllables (Man-der-in), inflections it does
not fold (schrijven/geschreven, werden/geworden) and spellings (order/ordre), so it under-counts; NOTES.md gives the
by-eye count for 5 June 1755 beside it. Standard library only.

    python key_test_1755.py            print the table
    python key_test_1755.py --check    exit 1 unless the figures are those in NOTES.md
"""
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as d  # noqa: E402
sys.path.remove(str(HERE))

LETTERS = ['1755jun05', '1755mar13', '1755feb13']
EXPECT = {'1755jun05': (50, 32), '1755mar13': (99, 94), '1755feb13': (369, 332)}   # (valued groups, matching)
W, SHUFFLES = 20, 500


def test(label):
    # values found in at least one other letter, leaving out the three read off these letters on 28 Dec 2026
    K = {g: v for g, v, f, src in d.key_rows(label) if '28 Dec 2026' not in src}
    toks = [t for l in (HERE / f'source_{label}_cipher.txt').read_text(encoding='utf-8').splitlines()
            if not l.startswith('#') for t in l.split() if not t.startswith('[')]
    clear = ' '.join(l.strip() for l in (HERE / f'source_{label}_clear.txt').read_text(encoding='utf-8').splitlines()
                     if not l.startswith('#'))
    cw = re.findall(r"[\w'ÿéë]+", clear)
    n, m = len(toks), len(cw)

    def val(t):
        g = d.bare(t)
        return None if '?' in t or d.is_letter(g) else K.get(g)

    def hit(v, i):
        c = int(i * m / n)
        return any(d.given([v], ' '.join(cw[j:j + k])) for j in range(max(0, c - W), min(m, c + W)) for k in (1, 2, 3))

    idx = [i for i, t in enumerate(toks) if val(t)]
    vals = [val(toks[i]) for i in idx]
    ok = sum(hit(v, i) for v, i in zip(vals, idx))
    rng = random.Random(1755)
    ctrl = []
    for _ in range(SHUFFLES):
        s = vals[:]
        rng.shuffle(s)
        ctrl.append(sum(hit(v, i) for v, i in zip(s, idx)))
    return n, m, len(idx), ok, sum(ctrl) / len(ctrl), max(ctrl)


def main():
    good = True
    print('letter     groups  clear words  valued  match   share  control mean  max')
    for L in LETTERS:
        n, m, k, ok, mean, mx = test(L)
        print(f'{L:10} {n:6} {m:12} {k:7} {ok:6} {ok / k:7.1%} {mean:13.1f} {mx:4}')
        good &= (k, ok) == EXPECT[L]
    if '--check' in sys.argv:
        print('as in NOTES.md:', good)
        return 0 if good else 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
