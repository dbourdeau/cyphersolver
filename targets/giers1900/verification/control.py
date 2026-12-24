"""Descriptive control, written after the reading. It needs no corpus: only rounded general frequencies of Russian letters.

A. For each of the four turns, the 26 possible shifts are ranked by the mean log frequency of the letters they give.
B. The true key against 10,000 keys with the same shifts and the plain alphabet in random order.
C. A and B again on the 120 letters of image 650 that were kept out of the search (letters 139-258).
D. Image 650 with and without the three jumps of the key.
Image 675 is left out of A and B because it largely repeats 669.

It needs the five ciphertexts: see ../INPUTS.md.

    python verification/control.py
"""
import math, pathlib, random, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import decrypt as d

# й and ы are counted with и, ю with у, as in this cipher; ь, ъ, э and ё are left out
F = dict(zip('оиеантсрвлкумдпягзбчхжшцщф', (109.7, 104.6, 84.5, 80.1, 67, 62.6, 54.7, 47.3, 45.4, 44, 34.9, 32.6, 32.1, 29.8,
                                            28.1, 20.1, 17, 16.5, 15.9, 14.4, 9.7, 9.4, 7.3, 4.8, 3.6, 2.6)))
S = sum(F.values())
LOG = {k: math.log(v / S) for k, v in F.items()}


def letters(image):
    """(cipher letter, turn) for each letter."""
    out, turn, n = [], 0, 0
    for line in d.runs(image):
        for kind, text in line:
            if kind == 'clear': turn = 0; continue
            for c in text:
                n += 1; turn += d.SKIPS.get(image, {}).get(n, 0)
                out.append((d.CIPHER.index(c), turn % 4)); turn += 1
    return out


def mean(seq, plain=d.PLAIN, shifts=d.SHIFTS):
    return sum(LOG[plain[(c - shifts[t]) % 26]] for c, t in seq) / len(seq)


def report(name, seq):
    print(f'{name}: {len(seq)} letters, mean log frequency {mean(seq):.3f}')
    for t in range(4):
        one = [x for x in seq if x[1] == t]
        order = sorted(range(26), key=lambda s: -mean(one, shifts=(s,) * 4))
        print(f'  A. turn {t + 1}: shift {d.SHIFTS[t]} ranks {order.index(d.SHIFTS[t]) + 1} of 26 ({len(one)} letters)')
    rng = random.Random(1900)
    null = [mean(seq, plain=rng.sample(d.PLAIN, 26)) for _ in range(10000)]
    print(f'  B. best of 10,000 random orders {max(null):.3f}; as good or better than the key: {sum(x >= mean(seq) for x in null)}')


def main():
    report('Images 627, 650, 669, 684', [x for i in ('627', '650', '669', '684') for x in letters(i)])
    report('C. Image 650, letters 139-258', letters('650')[138:])
    for skips in (True, False):
        text = ''.join(''.join(r.split()) for r in d.decrypt('650', skips=skips))
        print(f'D. image 650, jumps {"applied" if skips else "ignored"}: mean log frequency {sum(LOG[c] for c in text) / len(text):.3f}')


if __name__ == '__main__':
    main()
