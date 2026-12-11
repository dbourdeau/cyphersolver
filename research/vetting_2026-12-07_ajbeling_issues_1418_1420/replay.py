"""Replays of the two readings filed in issues #1418 and #1419 (contributor's sign labels, no repair)."""

# 3811: Wolfenbuettel Cod. Guelf. 17.5 Aug. 4 deg, f. 91v. Digits are dot counts: 1 a, 2 e, 3 i, 4 o, 5 u.
VOW = {'1': 'a', '2': 'e', '3': 'i', '4': 'o', '5': 'u'}
signs = ['4 m n 3 1', 'd 1 t', 'd 4 m 3 n 5 s', 'n 4 n', 'h 1 b 2 t', '2 r g 4', 'm 3 n 5 s']
words = [''.join(VOW.get(t, t) for t in w.split()) for w in signs]
print(' '.join(words))
assert ' '.join(words) == 'omnia dat dominus non habet ergo minus'

# 3763: Gibney, UCD Franciscan MS A 40(a) p. 94 against the alphabet of part (c), p. 10.
route = 'ABCDEFGI' + 'LMNOPRST' + 'U'
alphabet_p10 = 'ABCDEFGILMNOPRSTU'
print(route, len(route), route == alphabet_p10)
