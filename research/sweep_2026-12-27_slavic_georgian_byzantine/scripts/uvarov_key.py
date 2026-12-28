"""Check the published reading of GIM Uvarov 285 against the sign transcription.

The reading is N. V. Butskikh's no. V.24 (2024, pp. 73 and 344), credited there to Engovatov. The signs are the rough
transcription from Speranskij 1929, fig. 82, in ../../sweep_2026-12-27_unread_in_print/README.md.
The text is aligned to the signs, and the key is re-estimated from the alignment until it settles. One letter per sign is
expected if the reading is right. The control aligns the signs with the same letters in shuffled order.
Run: python -I scripts/uvarov_key.py
"""
import random
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf8")
SIGNS = """S i ю = ≠ j ⋮ ρ S ш' m O ≠ i
= ρ = ≠ ψ ь /// ï * ρ ï ⊙ ρ
† э ш' ь λ ж ï ξ ρ ~ m λ ю ш
≠ s д m ж ρ ρ x m¹ + ï s г
☺ ь s ï я = ≠ ï ∴ я s ш m
☺ ь # ï = ь = ≠ ψ ь m s ï
+ ь ф ? ⊙ λ m ж j ξ ь
~ ф χ ю ш' ï ≠ s = m ï
s ж m э' я λ я = m χ""".split()
TEXT = ("сиꙗ книга столника кнзь михаила петървича борꙗтинскова а пдписалъ сию книгу "
        "стольникъ кнзь осипъ федровичь борꙗтинскои своею рукою").replace(" ", "")
GAP = -1.5


def align(text, key):
    n, m = len(text), len(SIGNS)
    d = {(0, 0): (0, "")}
    for i in range(n + 1):
        for j in range(m + 1):
            if (i, j) == (0, 0):
                continue
            c = []
            if i and j:
                s = 0 if key is None else (1 if key.get(SIGNS[j - 1]) == text[i - 1] else -1)
                c.append((d[i - 1, j - 1][0] + s, "d"))
            if i:
                c.append((d[i - 1, j][0] + GAP, "u"))
            if j:
                c.append((d[i, j - 1][0] + GAP, "l"))
            d[i, j] = max(c)
    i, j, out = n, m, []
    while i or j:
        t = d[i, j][1]
        i, j = i - (t != "l"), j - (t != "u")
        out.append((text[i] if t != "l" else None, SIGNS[j] if t != "u" else None))
    return out[::-1]


def fit(text, rounds=12):
    key, best = None, None
    for _ in range(rounds):
        pairs = [(a, b) for a, b in align(text, key) if a and b]
        table = defaultdict(Counter)
        for a, b in pairs:
            table[b][a] += 1
        key = {b: c.most_common(1)[0][0] for b, c in table.items()}
        hits = sum(key[b] == a for a, b in pairs)
        if best is None or hits > best[0]:
            best = (hits, len(pairs), table)
    return best


hits, pairs, table = fit(TEXT)
print(f"letters {len(TEXT)}, signs {len(SIGNS)}, sign kinds {len(set(SIGNS))}")
print(f"aligned pairs {pairs}, agreeing with one key {hits}")
for b, c in sorted(table.items(), key=lambda x: -sum(x[1].values())):
    print(f"  {b:4} {dict(c)}")
rng = random.Random(1)
ctl = []
for _ in range(40):
    t = list(TEXT)
    rng.shuffle(t)
    ctl.append(fit("".join(t))[0])
print(f"control, 40 shuffled texts: mean {sum(ctl) / len(ctl):.1f}, highest {max(ctl)}")
