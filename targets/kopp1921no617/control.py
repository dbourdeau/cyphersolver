# ABOUTME: Matched control for no. 617: enciphers 131 letters with a line/variant/position key grid and measures the result.
# ABOUTME: Shows how many cells such a message reuses, which bounds what a ciphertext-only attack can learn at this length.
import collections
import random

# Russian letter frequencies per thousand (transliterated labels), used only to draw synthetic key lines and plaintext.
FREQ = {
    "o": 110,
    "e": 85,
    "a": 80,
    "i": 74,
    "n": 67,
    "t": 63,
    "s": 55,
    "r": 47,
    "v": 45,
    "l": 44,
    "k": 35,
    "m": 32,
    "d": 30,
    "p": 28,
    "u": 26,
    "ja": 20,
    "y": 19,
    "z": 17,
    "b": 16,
    "g": 17,
    "ch": 14,
    "j": 12,
    "h": 10,
    "zh": 9,
    "sh": 7,
    "ju": 6,
    "c": 5,
    "shch": 4,
    "eh": 3,
    "f": 3,
    "q": 17,
}
VARIANTS = (1, 2, 3, 5, 8)
LINES, WIDTH, LETTERS, TRIALS = 38, 28, 131, 500


def draw(rnd, n):
    return rnd.choices(list(FREQ), weights=list(FREQ.values()), k=n)


def encipher(rnd):
    grid = {(a, b): draw(rnd, WIDTH) for a in range(1, LINES + 1) for b in VARIANTS}
    line, out = rnd.randint(1, LINES), []
    for letter in draw(rnd, LETTERS):
        for attempt in range(10_000):
            # The clerk looks near the line last used, in any of the five variants, and takes the first hit;
            # after 40 misses nearby (a rare letter) the whole grid is searched.
            reach = 9 if attempt < 40 else LINES
            a = min(LINES, max(1, line + rnd.randint(-reach, reach)))
            b = rnd.choice(VARIANTS)
            if letter in grid[(a, b)]:
                out.append((a, b, grid[(a, b)].index(letter) + 1))
                line = a
                break
        else:
            raise RuntimeError(
                f"letter {letter!r} is absent from the synthetic key grid; rerun with another seed"
            )
    return out


def main():
    rnd = random.Random(617)
    distinct, low = [], []
    for _ in range(TRIALS):
        ct = encipher(rnd)
        c = collections.Counter(ct)
        distinct.append(len(c))
        low.append(sum(1 for _, _, p in ct if p <= 6) / len(ct))
    for name, v, real in (
        ("distinct cells of 131", distinct, 126),
        ("share of positions 01-06", low, 100 / 131),
    ):
        v = sorted(v)
        print(
            f"{name}: control median {v[len(v) // 2]:.2f}, 5%-95% {v[25]:.2f}-{v[475]:.2f}; no. 617 {real:.2f}"
        )


main()
