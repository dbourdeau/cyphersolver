# source.py : lecture mot par mot, premiere tranche (relevee) + suite. Usage : python3 -I -B outils/source.py ancien_source.txt > lecture/source.txt
import sys
PAR = "in the draft of 4 April 'que 788 lui donnat une occasion de lui parler' (254) stands for 'que le P. Eug: lui donnat une occasion de lui parler' (251, margin)"
EMP = "glossed l'E twice and l'Em? once in torring1721 (Wien 143, 063-064)"
print('# piece | numbers | reading | class (S sure, P probable, O open) | person | reason. "context only" = a name with no other ground.')
print('# L1 letter 11 Jan (090, 091); M1 minute 15 Apr (247, 248 left); L2 letter without date (043); E Elector 14 Apr (248 right-250 left); M2 minute 11 Apr (250 right); M3 minute 4 Apr (251-254); M4 minute 23 Mar (255-260); M5 draft not sent (261-264)')
N = {'750': ("l'Empereur", 'S', EMP), '788': ('Prince_Eugene', 'S', PAR), '762': ('le_Prince_Electoral', 'S', 'glossed P. E. in 1722'),
     '760': ("l'Electeur", 'P', 'context only; 733 of 1718 + 27'), '792': ('Althan', 'P', '765 of 1718 (worn gloss Alth...) + 27; see NOTES for the date of his death'),
     '802': ('Munic', 'P', '775 of 1718 (worn gloss) + 27'), '755': ("?", 'O', 'a princess offered to the Electoral Prince; left open after the second reader (728 of 1718 + 27 has no gloss)'),
     '797': ("d'Unertl", 'P', 'same story in the margin of 258: Mr [d\'Unertl], name read with doubt'),
     '715': ("l'Empereur", 'P', "not a number of the table; the drafts of 251 and 254 have the same sentence, l'Empereur in clear in one"),
     '725': ("l'Empereur", 'P', "figures settled on the image; the drafts of 251 and 254 have the same sentence, l'Empereur in clear in one"),
     '723': ("l'Empereur", 'P', "older number: glossed l'Emp. in torring1718; last figure settled on the image")}
def nom(p, n, settled=False):
    if n not in N: return f'{p} {n} ? O person not known'
    r, c, w = N[n]
    if settled and c == 'S': c, w = 'P', 'number settled on the image; ' + w
    return f'{p} {n} {r} {c} person {w}'
P2 = {}
def bloc(p, txt):
    for x in txt.split('\n'):
        x = x.strip()
        if not x: continue
        if ' ' not in x: P2.setdefault(p, []).append(nom(p, x.rstrip('!'), x.endswith('!')))
        else: P2.setdefault(p, []).append(p + ' ' + x)
bloc('L1', '''381 la S
385 lettre S
204 de S
159 change S
263 est S
244.631.414.233 entamée S''')
bloc('M1', '''404.592.597 maitresse S
204 de S
762
2__ [est] O - number blotted
246 encore S
50 à S
802
204 de S
380.239.474.314.255 l'eloigner P - 314 settled on the image; 239: elec in the table of 1707, el in 1718
762
270 etoit S
573 resolu P - number settled on the image (573 or 579)
204 de S
581.528 rompre P - spelling: Rome+pre in the table of 1707
97 avec S
240 elle S''')
bloc('L2', '''788
146 ce S
535 Prince S
796
264 estant S
91 assez S
65.642.235 alterée S
244 en S
146 ce S
429.565 ministre S''')
bloc('E', '''750
380.57 l'affaire S
232 du S
399.577.50.309 mariage S
204 de S
762
788
806
792
750
825
829
198.486.638.139.558.305 d'Ortenburg S
204 de S
746 cent S
747 mille S
291 florins S
750
806
381 la S
385 lettre S
204 de S
159 change S
724 six S
747 mille S
291 florins S
750
788
788
750
750
788''')
bloc('M2', '788\n723!\n788\n750\n788')
bloc('M3', '715\n792\n715\n715\n7_2\n806\n79_\n788\n725\n788\n755\n762\n816\n760\n715\n816\n788\n788\n788!\n715\n762\n762\n715\n715\n762\n792\n715\n788\n788\n725\n788')
bloc('M4', '792\n792\n792\n762\n792\n762\n833\n762\n762\n797\n762\n762\n792\n750!\n792\n792\n833\n792\n816\n762!')
bloc('M5', '792\n762')
old = {'A': [], 'B': []}
for l in open(sys.argv[1], encoding='utf-8'):
    if l[0] == '#': continue
    f = l.rstrip('\n').split(' ', 5)
    if f[1] in ('750', '788') and f[4] == 'person' and 'settled on the image' not in f[5]:
        f[3], f[5] = 'S', {'750': EMP, '788': PAR}[f[1]]
    if f[1] == '760': f[5] = 'context only; ' + f[5]
    if f[1] == '752': f[5] = "725 of 1718 (named in a clear reply) + 27; the minute of 4 April says in clear that the 21st is the Empress Amalia's birthday"
    old[f[0]].append(' '.join(f))
for p, L in (('L1', P2['L1'] + ['L1' + x[1:] for x in old['A']]), ('M1', ['M1' + x[1:] for x in old['B']] + P2['M1'])): print('\n'.join(L))
for p in ('L2', 'E', 'M2', 'M3', 'M4', 'M5'): print('\n'.join(P2[p]))
