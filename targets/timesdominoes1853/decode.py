"""Apply the contributor's 22-symbol key to Clay 1881 No. 493 (Times, 23 Dec 1853, DOMINOES; issue #1405, Anton Zaytsev).
Own code of the review, round 20.   python decode.py > decode.out

Key (his): plain a b c d e f g h i l -> cipher z y x j h g f d c b (the consonants b c d f g h j x y z reversed);
plain m n o p r s t u w y -> the digits 0-9 in order; k stays k; cipher l is also n ('promenades', 'going').
Status per cipher word, set by hand against the printed key output: E = the output is his reading word; S = it differs
by one character (his list of writer's or printer's slips); D = he marks it doubtful ('learn that', 'on')."""
M = {}
for p, c in zip('abcdefghil', 'zyxjhgfdcb'): M[c] = p
for p, c in zip('mnopr' 'stuwy', '0123456789'): M[c] = p
M['k'] = 'k'; M['l'] = 'n'; M['o'] = 'm'   # cipher l also n; o written for the digit 0 (m): his slip 'iao'
CIPHER = "czo fbzj 62 bhz4 bhz6 9274 5c56h4 3420hlzh5 8c6d y27 c6 5d285 9274 z76d24c69 827bj 6dz6 c dzj z5 07xd 8cbb9 jc7h5 8cbd 0h 17 g4cjz9 dh 6zbk5 2g f2clf zy42zj".split()
STATUS = 'SEEDDEEESESEEEEEEEEEEESSEDEEEEE'
# positions: 1 iao S, 4-5 lear leat D, 8 promenaes S, 10 bou S, 22 diues S, 23 wilh S, 25 nu D
STATUS = ''.join({1:'S',4:'D',5:'D',8:'S',10:'S',22:'S',23:'S',25:'D'}.get(i, 'E') for i in range(1, 32))
assert len(CIPHER) == len(STATUS) == 31
tot = {'E': 0, 'S': 0, 'D': 0}
for t, s in zip(CIPHER, STATUS):
    print(f"  {s} {t:10} {''.join(M.get(ch, '?') for ch in t)}")
    tot[s] += 1
print(f"\nTOTAL {len(CIPHER)} cipher words: exact {tot['E']}, slip {tot['S']}, doubtful {tot['D']}; exact share {tot['E']/len(CIPHER):.3f}")
