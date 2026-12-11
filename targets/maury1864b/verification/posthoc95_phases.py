"""Post-freeze check for item 95 (not the frozen test), added by the cold check of 9 Dec 2026.
1. For each of the 15 key phases: what do HCDIJ, JHYM, EAH give?  (Is the phase of the rule special?)
2. Exact chance that random cipher letters give number words at fixed phases (no simulation needed).
3. For EAH: at how many of the 15 phases does it give a number word (how much freedom the one skip adds).
Run from this folder: python3 posthoc95_phases.py > posthoc95_phases_v1.txt"""
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; K = 'COMPLETEVICTORY'
NUM = set('ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN FOURTEEN FIFTEEN SIXTEEN '
          'SEVENTEEN EIGHTEEN NINETEEN TWENTY THIRTY FORTY FIFTY SIXTY SEVENTY EIGHTY NINETY HUNDRED THOUSAND'.split())
def d(g, ph): return ''.join(A[(A.index(c) - A.index(K[(ph + i) % 15])) % 26] for i, c in enumerate(g))
print('phase  HCDIJ  JHYM  EAH')
for ph in range(15):
    a, b, c = d('HCDIJ', ph), d('JHYM', (ph + 5) % 15), d('EAH', ph)
    print('%5d  %s%s  %s%s  %s%s' % (ph, a, '*' if a in NUM else ' ', b, '*' if b in NUM else ' ', c, '*' if c in NUM else ' '))
n5 = sum(len(w) == 5 for w in NUM); n4 = sum(len(w) == 4 for w in NUM); n3 = sum(len(w) == 3 for w in NUM)
p = (n5 / 26**5) * (n4 / 26**4)
print('number words of length 5, 4, 3:', n5, n4, n3)
print('chance that 9 random cipher letters give a 5-letter and a 4-letter number word at the rule phase: %.1e' % p)
print('the same, allowing any of the 15 starting phases: %.1e' % (15 * p))
hits = [ph for ph in range(15) if d('EAH', ph) in NUM]
print('EAH gives a number word at phases', hits, '(strict rule phase 3; one skipped key letter = phase 4)')
print('chance that 3 random letters give a 3-letter number word at one fixed phase: %.4f; at any of 15: %.3f'
      % (n3 / 26**3, 1 - (1 - n3 / 26**3) ** 15))
