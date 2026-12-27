#!/usr/bin/env python3
"""No. 9 sheet: do the Army kana tables of 1877 turn the thin columns into the bold ones?
Usage: python3 -I -B pair_test.py PAIRS

Table n: plain iroha sign i <-> SEQ4[(i + 8 - 2n) mod 44] (rule published by S. Tomokiyo; as in targets/kagoshima1879).
Score: positions where table output = bold sign, voicing ignored, first choice of doubtful signs, @ left out.
"""
import pathlib, random, re, sys

IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス"
SEQ4 = "ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト"
MAP = {"ン": "ム", "オ": "ヲ", "ヰ": "イ", "ヱ": "エ"}
clean = lambda s: [MAP.get(c, c) for c in re.sub(r"\(\?[^)]*\)|[゛゜]", "", s)]
even = {n: (8 - 2 * n) % 44 for n in range(1, 23)}
copies = {}
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if l.startswith(("BLIND", "FIRST")):
        k, _, c, p = l.split("\t")
        c, p = clean(c), clean(p)
        assert len(c) == len(p), l
        copies.setdefault(k, []).extend((a, b) for a, b in zip(c, p) if "@" not in (a, b))
for k, pairs in copies.items():
    ci = [SEQ4.index(a) for a, _ in pairs]
    pl = [IROHA.index(b) for _, b in pairs]
    hit = lambda ix, sh: sum((x - sh) % 44 == y for x, y in zip(ix, pl))
    sc = sorted(((hit(ci, sh), n) for n, sh in even.items()), reverse=True)
    odd = max(hit(ci, sh) for sh in range(1, 44, 2))
    rng, null = random.Random(18770323), []
    for _ in range(5000):
        q = list(range(44))
        rng.shuffle(q)
        qi = [q[x] for x in ci]
        null.append(max(hit(qi, sh) for sh in even.values()))
    b = sc[0][0]
    print(f"{k}: best table {sc[0][1]} with {b}/{len(pairs)}; next table {sc[1][1]} with {sc[1][0]}; best odd shift {odd}; "
          f"best of 5,000 random alphabets {max(null)}; p = {(sum(x >= b for x in null) + 1) / 5001:.4f}")
    sh = even[sc[0][1]]
    for i, (x, y) in enumerate(zip(ci, pl), 1):
        if (x - sh) % 44 != y:
            print(f"  position {i}: cipher {SEQ4[x]}, table {IROHA[(x - sh) % 44]}, bold {IROHA[y]}")
