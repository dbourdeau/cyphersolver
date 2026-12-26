#!/usr/bin/env python3
"""Leona Vicario papers, leaf headed "Mexico 23 de Mayo de" (year struck out), Genaro Garcia, "Leona Vicario, heroina
insurgente" (1910), p. 109. Apply the unlabelled 11 + 12 sign row of p. 110 to the left column, for two readers.
The signs and their order are printed by Garcia; the LETTERS of this row are not printed, they are ours.
Self-contained: standard library only, key and transcriptions inline, no network. Run: python3 reproduce_post.py
Partial reading, Claude (Anthropic) agents for Andrew Sabo, 25 Dec 2026. Code MIT, text CC BY 4.0. No image is reproduced."""

# sign code : (letter, description). Order is the order of the row on p. 110.
KEY = {
    'v': ('a', 'small v, plain'),            'bb': ('b', 'upright, two crossbars, no dot seen'),
    'ci': ('c', 'inverted v, dot above'),    'dd': ('d', 'upright with a foot bar'),
    'vd': ('e', 'v, small dot'),             'q': ('f', 'q shape'),
    'p': ('g', 'p shape'),                   'h': ('h', 'h shape'),
    'y': ('i', 'y shape'),                   'j': ('j', 'j shape'),
    'l': ('l', 'plain upright'),             'w': ('m', 'v with a crossing stroke'),
    'H': ('n', 'box with tail'),             'v_': ('o', 'v, bar below'),
    'A': ('o', 'inverted v, bent left foot'),'qq': ('p', 'two crossbars, dot above'),
    'rr': ('q', 'two crossbars, dot below'), 'v.': ('r', 'v, dot below'),
    'T': ('s', 'inverted v, dot(s) below'),  't': ('t', 'upright, one crossbar (a cross)'),
    'x': ('x', 'x shape'),                   'vt': ('u', 'v with a tall tick'),
    'VA': ('z', 'two joined inverted v shapes'),
}
EXTRA = {'vo': 'vd'}                       # heavy blob in the v: the same letter as the small dot
NOLETTER = {'half': 'half a v', 'blot': 'blotted sign'}

# Aligned slot by slot: (first reader's sign, second reader's sign, first reader's letter taken, second's letter taken).
# '-' = that reader has no sign there. A taken letter that differs from the key's letter is a sign that does not fit.
# '.' = the reader takes no letter from the sign.
def line(first, second, take1, take2):
    a, b, c, d = first.split(), second.split(), take1.split(), take2.split()
    assert len(a) == len(b) == len(c) == len(d), (first, second)
    return list(zip(a, b, c, d))

LINES = [
 line('rr vt T  H  qq A  rr vt',
      'rr vt T  H  t  A  rr vt',
      'q  u  a  n  t  o  q  u',
      'q  u  a  n  t  o  q  u'),
 line('rr vt ci H  dd A  bb vt vd -    v. v. v  H',
      'rr vt ci H  l  A  rr vt vd blot v. v. v  H',
      'q  u  a  n  d  o  q  u  e  -    r  r  a  n',
      'q  u  i  n  l  o  q  u  e  .    r  r  a  n'),
 line('l  -    A  T  ci y  vd l  A  T',
      'l  half A  T  ci y  vd l  A  VA',
      'l  -    o  s  c  i  e  l  o  s',
      'l  .    o  s  c  i  e  l  o  s'),
 line('rr vt vd T  vd t  v. v  T  q  v_ v. w  vt H',
      'rr vt vd T  vd t  v. v  T  q  v_ v. w  vd H',
      'q  u  e  s  e  t  r  a  s  f  o  r  m  e  n',
      'q  u  e  s  e  t  r  a  s  f  o  r  m  e  n'),
 line('v_ dd v  T  w  y  T  vo T  qq vo v. v  H',
      'v_ dd v  T  w  y  T  vo T  qq vo v. v  H',
      'o  d  a  s  m  i  s  e  s  p  e  r  a  n',
      'o  l  a  s  m  i  s  e  s  p  e  r  a  n'),
 line('v  T  v  T  vo H  qq v_ T  vt T  y  v_ H  vo T',
      '-  VA v  T  vo H  qq v_ T  vd T  y  v_ H  vo T',
      '.  z  a  s  e  n  p  o  s  e  s  i  o  n  e  s',
      '-  z  a  s  e  n  p  o  s  e  s  i  o  n  e  s'),
 line('y  v_ ci v. vo v_ rr vt vd v  A  vt H',
      'y  v_ ci v. vd v_ rr vt vd v  H  vt H',
      'i  o  c  r  e  o  q  u  e  .  n  u  n',
      'i  o  c  r  e  o  q  u  e  .  n  u  n'),
 line('ci v', 'ci v', 'c a', 'c a'),
]

def letter(sign):
    if sign == '-': return ''
    if sign in NOLETTER: return '?'
    return KEY[EXTRA.get(sign, sign)][0]

print('KEY (p. 110 row, in order)')
print('  ' + '  '.join(f'{k}={v[0]}' for k, v in KEY.items()))

for who, i in (('FIRST READER', 0), ('SECOND READER', 1)):
    print(f'\n{who}: left column, key applied sign by sign')
    total = fit = 0
    for n, L in enumerate(LINES, 1):
        signs = [(s[i], s[i + 2]) for s in L if s[i] != '-']
        got = ''.join(letter(s) for s, _ in signs)
        bad = [(k, s, letter(s), t) for k, (s, t) in enumerate(signs, 1) if letter(s) != t]
        good = len(signs) - len(bad)
        total += len(signs); fit += good
        note = '; '.join(f'sign {k} {s}: key {g}, taken {t}' for k, s, g, t in bad)
        print(f'  L{n}  {got:17} signs {len(signs):2}  fit {good:2}  not fitting {len(bad)}  {note}')
    print(f'  all  signs {total}, fit {fit}, not fitting {total - fit}')

print('\nTWO READERS COMPARED (letter given by the key to the sign each one saw)')
tot = [0, 0, 0]
for n, L in enumerate(LINES, 1):
    same = sum(1 for a, b, _, _ in L if '-' not in (a, b) and letter(a) == letter(b))
    one = sum(1 for a, b, _, _ in L if '-' in (a, b))
    diff = len(L) - same - one
    tot = [tot[0] + same, tot[1] + diff, tot[2] + one]
    print(f'  L{n}  agreed {same:2}  differ {diff}  one reader only {one}')
unread = sum(1 for L in LINES for a, b, _, _ in L if a in NOLETTER or b in NOLETTER)
print(f'  all  agreed {tot[0]}, differ {tot[1]}, one reader only {tot[2]}; of those, signs with no letter: {unread}')

print('\nAGREED TEXT (lines 3 to 8; the first word of line 5 is in dispute)')
print('  ... los cielos, que se trasformen [..] mis esperanzas en posesiones, yo creo que nunca.')

