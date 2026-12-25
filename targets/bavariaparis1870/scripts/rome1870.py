"""Apply key.tsv to the four Rome sheets (verification/rome1870/measure4/sheets.txt) at the shift that measure 4 chose on the first
half of each sheet, and write texts/decryption_rome_*.txt and texts/clear_rome_*.txt.   python -B scripts/rome1870.py
"""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
K = {int(l.split('\t')[0]): l.split('\t')[1] for l in open(R / 'key.tsv', encoding='utf-8') if l[0].isdigit()}
SHIFT = {'016': 27, '017': 19, '019': 22, '020': 30}
D = {}
for l in open(R / 'verification/rome1870/measure4/sheets.txt', encoding='utf-8'):
    if l.startswith('== '):
        n = l.split()[1]; D[n] = []
    elif l.strip() and l[0] != '#':
        f, w = l.rstrip('\n').split('\t'); D[n].append((f.split(), w))
for n, L in D.items():
    k = SHIFT[n]
    out = [f'# Gesandtschaft Päpstlicher Stuhl 816, image {n}: key.tsv at shift {k}, group by group, nothing corrected; "/" = word border on the sheet, ? = doubtful figures']
    out.append(' / '.join(' '.join(K[(int(x[:2]) - 10 + k) % 90 + 10] + ('?' if len(x) > 2 else '') for x in f) for f, _ in L))
    open(R / f'texts/decryption_rome_{n}.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    c = f'# Gesandtschaft Päpstlicher Stuhl 816, image {n}: the clear text of the time under the figures; struck-out words and words without figures left out\n' + ' '.join(w for _, w in L)
    open(R / f'texts/clear_rome_{n}.txt', 'w', encoding='utf-8', newline='\n').write(c + '\n')
    print(n, 'k =', k, sum(len(f) for f, _ in L), 'groups', len({x for f, _ in L for x in f}), 'different')
