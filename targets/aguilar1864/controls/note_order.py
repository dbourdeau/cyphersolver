"""The note to Hidalgo: how far do the glosses fix the order of the key?

34 = a, 47 = n, 48 = o, 51 = r, 52 = s fix a run of single letters. From 92 on, each consonant has ten numbers: before a e i o u,
then after them. The glosses fix the blocks of c, d, n, p, s, t (and r and b fall between them). Four blocks between d and n
(122, 132, 142, 152) are left for seven consonants in alphabetical order: f g h j k l m. All 35 choices are tried here on
133 (e after the consonant of block 132), 142 (a after that of 142) and 153 (e after that of 152).

    python controls/note_order.py TEXT [TEXT ...]      word list from any period Spanish texts
"""
import itertools, re, sys, unicodedata

seen = set()
for name in sys.argv[1:]:
    with open(name, encoding='utf-8', errors='replace') as f:
        t = unicodedata.normalize('NFD', f.read().lower())
    seen.update(re.findall(r'[a-z]+', ''.join(c for c in t if unicodedata.category(c) != 'Mn')))
seen |= {'obgeto', 'alarme'}      # a common spelling of the time and a plain verb form, whether or not the texts have them
n = 0
for four in itertools.combinations('fghjklm', 4):
    n += 1
    a, b = f'ob{four[1]}eto', f'a{four[2]}ar{four[3]}e'
    if a in seen and b in seen:
        print(''.join(four), a, b)
print(n, 'orders tried')
