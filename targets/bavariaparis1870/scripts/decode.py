"""Apply key.tsv to transcription.txt. The shift k is taken from the 7th group, which is the null (16 in the base table).
python -B scripts/decode.py            prints the raw output for 298 and 306
"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
K = {}
for l in open(R / 'key.tsv', encoding='utf-8'):
    if l[0].isdigit():
        a, v = l.split('\t')[:2]
        K[int(a)] = v
name = None
for l in open(R / 'transcription.txt', encoding='utf-8'):
    if l.startswith('=='):
        name = l[2:].strip()
    elif l[0].isdigit():
        g = [int(x) for x in l.split()]
        k = (16 - g[6]) % 90
        print(f'{name}: k = {k}, {len(g)} groups')
        print(' '.join(K[(x - 10 + k) % 90 + 10] for x in g))
