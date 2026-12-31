"""Every shift of the 25-letter (no w) and 26-letter alphabets: how many cipher words become French words?"""
import gzip, re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
from unicodedata import normalize, combining
V = set(''.join(c for c in normalize('NFD', w) if not combining(c)) for w in gzip.open(R/'scripts/words_fr.txt.gz','rt',encoding='utf-8').read().split())
T = [w for l in (R/'cipher.txt').read_text(encoding='utf-8').splitlines() for w in re.findall(r'[a-z0-9é]+', l.split('\t')[4].lower()) if len(w) > 3]
out = []
for P in ('abcdefghijklmnopqrstuvxyz', 'abcdefghijklmnopqrstuvwxyz'):
    n = len(P)
    for s in range(n):
        D = {P[(i+s) % n]: P[i] for i in range(n)}
        out.append((sum(''.join(D.get(c, c) for c in w) in V for w in T), n, s))
out.sort(reverse=True)
print(len(T), 'words of 4 letters or more')
for k, n, s in out[:6]: print(f'{k:3} words  alphabet of {n}, shift {s}')
