"""Apply the number keys that could be read in the open key records to the R4333 slip, at every shift from -30 to +30.

Tables as read on the DECODE images (6 Dec 2026); none of them decodes the slip.
  R4324  "Alphabet medh H. E. Rynings och Stralsunds, item medh Zobels Claijn": three numbers a letter, 33-104
  R4325  chancery key of about 1640, the alphabet headed "Resolutionis facilior apprehensio a 7 ad 102"
  R4326  Oxenstierna and Hofmarschall Falkenberg: three numbers a letter, 10-112
  R4328  a later archivist's reconstruction of the Oxenstierna-Rutgersius key of 1625
usage: python3 try_keys.py        (needs numpy and the repository's lang package)
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from lang import lm

HERE = pathlib.Path(__file__).resolve().parent
KEYS = {}

k = {}
for i, c in enumerate('agntbhoucipwdkqxelryfmsz'):
    k[c] = [33 + 3 * i, 34 + 3 * i, 35 + 3 * i]
KEYS['R4324 Ryning/Stralsund'] = k

KEYS['R4325 chancery c.1640, alphabet 7-102'] = {
    'a': [10, 41, 55, 83], 'b': [25, 34, 70, 91], 'c': [18, 53, 63, 95], 'd': [23, 40, 72, 102],
    'e': [16, 47, 61, 89], 'f': [8, 52, 64, 82], 'g': [26, 33, 69, 96], 'h': [11, 42, 56, 84],
    'i': [24, 35, 71, 92], 'k': [17, 46, 62, 90], 'l': [22, 39, 65, 81], 'm': [15, 48, 60, 88],
    'n': [19, 43, 73, 97], 'o': [27, 32, 68, 93], 'p': [12, 45, 57, 85], 'q': [21, 36, 66, 80],
    'r': [14, 49, 59, 87], 's': [30, 38, 74, 98], 't': [9, 31, 75, 94], 'u': [20, 44, 77, 100],
    'w': [28, 58, 67, 79], 'x': [13, 50, 86], 'y': [29, 37, 76, 101], 'z': [7, 51, 78, 99]}

KEYS['R4326 Oxenstierna-Falkenberg'] = {
    'a': [10, 12, 14], 'e': [34, 36, 39], 'i': [70, 74, 78], 'n': [11, 13, 15], 'r': [35, 37, 41], 'w': [73, 75, 79],
    'b': [16, 18, 20], 'f': [42, 45, 48], 'k': [82, 86, 90], 'o': [17, 19, 21], 's': [46, 47, 49], 'x': [84, 87, 89],
    'c': [22, 24, 26], 'g': [51, 54, 57], 'l': [94, 98, 99], 'p': [23, 25, 27], 't': [53, 55, 58], 'y': [91, 96, 97],
    'd': [28, 30, 32], 'h': [60, 63, 66], 'm': [102, 106, 110], 'q': [29, 31, 33], 'u': [61, 65, 67],
    'z': [104, 107, 112]}

k = {}
def row(letters, start, step):
    for i, c in enumerate(letters):
        k.setdefault(c, []).append(start + i * step)
row('abcdef', 3, 3); row('abcdef', 21, 3); row('ghiklm', 5, 3); row('ghiklm', 23, 3)
row('nopqrs', 7, 3); row('nopqr', 25, 3); k['s'].append(39)
row('tuwxyz', 41, 2); row('tuwxyz', 53, 2); row('tuwxyz', 65, 2)
row('abcdef', 40, 6); row('abcdef', 76, 6); row('ghiklm', 42, 6); row('ghiklm', 78, 6)
row('nopqrs', 44, 6); row('nopqrs', 80, 6)
KEYS['R4328 note: Oxenstierna-Rutgersius 1625'] = k

M = lm.load('de-1640s', order=4, spaces=False)
toks = re.findall(r'\[[^\]]*\]|\||\d+', open(HERE / 'slip.stream', encoding='utf8').read())
nums = [int(t) for t in toks if t.isdigit()]
for name, key in KEYS.items():
    inv = {n: c for c, ns in key.items() for n in ns}
    res = []
    for sh in range(-30, 31):
        s = ''.join(inv.get(n + sh, '') for n in nums)
        if len(s) >= 80:
            res.append((M.per_char(s), sh, len(s), s))
    res.sort(reverse=True)
    at0 = ''.join(inv.get(n, '_') for n in nums)
    print(f'{name}\n  as it stands: {at0[:70]}')
    for sc, sh, n, s in res[:2]:
        print(f'  best shift {sh:+d}: {sc:.2f} per letter, {n}/{len(nums)} numbers in the table: {s[:60]}')
print('\nFor comparison, a sample of German of this period scores about -1.7 per letter in this model (order 4); nonsense about -5 to -6.')
