"""python compare_codes.py > compare_codes.txt. Is Davis's code one of the State Department codes whose tables are in this repository? For each table: how many
numbers it shares with key.tsv, how many of these have the same value, and the best count under any constant shift, up or down the table."""
import pathlib, re, sys
import replay
T = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else replay.HERE.parent  # the targets folder of a full checkout
F = ['jqa/code_table.tsv', 'pinckney1793/beling/round_2026-11-11/code16_key_v5.tsv', 'king1797/key.tsv', 'barlow1812/key.tsv', 'erving1807aug/key_pinckney.tsv',
     'jefferson1793/key.tsv', 'humphreys1799/key/table_frozen_v1.tsv', 'livingston1781/key.tsv', 'poinsett1813/key_1814.tsv']
fold = lambda s: re.sub(r'[^a-z]', '', s.lower())
K = {int(r[0]): fold(r[1]) for r in replay.rows() if r[2] == 'G'}
print('table\tits numbers\tshared\tsame value\tbest under a shift')
for f in F:
    p = T / f
    if not p.exists(): continue
    t = {}
    for l in p.read_text(encoding='utf-8', errors='ignore').splitlines():
        q = l.split('\t')
        if len(q) > 1 and q[0].strip().isdigit(): t[int(q[0])] = fold(q[1])
    if not t: continue
    sh = [n for n in K if n in t]
    best = max(sum(t.get(sg * n + k) == v for n, v in K.items()) for sg in (1, -1) for k in range(-1700, 3300))
    print(f'{f}\t{len(t)}\t{len(sh)}\t{sum(t[n] == K[n] for n in sh)}\t{best}')
