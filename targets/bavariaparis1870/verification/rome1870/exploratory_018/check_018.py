"""Image 018 against the 42-cell table, all 90 shifts. EXPLORATORY: not preregistered; pairs chosen by hand as clearly legible.
python -B verification/exploratory_018/check_018.py
"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
key = {int(l[:2]): l.split('\t')[1] for l in open(H.parent / 'measure3/cle-base.tsv', encoding='utf-8') if l[:2].isdigit()}
PAIRS = '''27 p|19 t|48 ge|19 t|32 n|61 ei|48 ge|32 n|47 h|32 n|73 d|57 en|79 b|57 en|32 n|86 a|29 o|36 l|13 un|73 d|43 i|36 l|47 h|48 ge|79 b|29 o|19 t|57 en'''
P = [(int(a), b) for a, b in (x.split() for x in PAIRS.split('|'))]
r = sorted(((sum(key.get((c - 10 + k) % 90 + 10) == v for c, v in P), k) for k in range(90)), reverse=True)
print(len(P), 'pairs,', len(set(P)), 'different; best (agreements, shift):', r[:4])
