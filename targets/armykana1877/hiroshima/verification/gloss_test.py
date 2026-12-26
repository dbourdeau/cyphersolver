#!/usr/bin/env python3
"""Do the Army kana tables of 1877 turn the cipher signs into the small kana beside them?
Usage: python3 -I -B gloss_test.py TRANSCRIPTION

Table n: plain iroha sign i <-> SEQ4[(i + 8 - 2n) mod 44] (rule published by S. Tomokiyo; as in targets/kagoshima1879).
Score: positions where table output = gloss, voicing ignored, first choice of doubtful signs.
"""
import pathlib, random, re, sys

IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス"
SEQ4 = "ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト"
rows = {}
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if l and not l.startswith("#"):
        k, v = l.split("\t")
        rows.setdefault(k, []).append(v)
first = lambda s: [c for c in re.sub(r"\(\?[^)]*\)", "", s) if c in IROHA]
cipher = first(rows["CIPHER"][0])
idx = [SEQ4.index(c) for c in cipher]
out = lambda ix, sh: [IROHA[(x - sh) % 44] for x in ix]
even = {n: (8 - 2 * n) % 44 for n in range(1, 23)}

print("cipher signs", len(cipher))
print("table 1 output:", "".join(out(idx, even[1])))
for name in ("GLOSS2", "GLOSS1"):
    g = first(rows[name][0])
    assert len(g) == len(cipher), (name, len(g))
    hit = lambda ix, sh: sum(a == b for a, b in zip(out(ix, sh), g))
    sc = sorted(((hit(idx, sh), n) for n, sh in even.items()), reverse=True)
    odd = max(hit(idx, sh) for sh in range(1, 44, 2))
    rng = random.Random(18771216)
    null = []
    for _ in range(5000):
        p = list(range(44))
        rng.shuffle(p)
        pi = [p[x] for x in idx]
        null.append(max(hit(pi, sh) for sh in even.values()))
    best = sc[0][0]
    print(f"\n{name}: best table {sc[0][1]} with {best}/{len(g)}; next table {sc[1][1]} with {sc[1][0]}; "
          f"best odd shift {odd}; best of 5,000 random alphabets {max(null)}; "
          f"p = {(sum(x >= best for x in null) + 1) / 5001:.4f}")
    for i, (c, a, b) in enumerate(zip(cipher, out(idx, even[1]), g), 1):
        if a != b:
            print(f"  position {i}: cipher {c}, table 1 {a}, gloss {b}")
