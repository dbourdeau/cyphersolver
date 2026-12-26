"""K7 = K6 + words written above the numbers on Wien 245, image 253.
Usage: python3 -I -B batir_k7.py K6.tsv OUT.tsv
Token suffix: "=" two or more strokes under the FIRST figure (initial letters dropped); "_" stroke(s) under the LAST figure (final letters dropped)."""
import csv, os, sys

G = {  # value read above the number, both copies agree
 '19': 'd', '36': 'p', '40': 'r', '41': 's', '68': 'm', '78': 't', '165': 'ass', '210': 'barb', '213': 'bat', '284': 'ce', '308': 'ci',
 '346': 'conv', '382': 'de', '462': 'du', '501': 'en', '531': 'er', '536': 'et', '567': 'fai', '722': 'ir', '755': 'le', '758': 'les',
 '876': 'ne', '885': 'non', '898': 'ob', '932': 'ouv', '953': 'par', '968': 'perd', '1018': 'pour', '1085': 're', '1109': 'remo',
 '1157': 'sa', '1203': 'si', '1222': 'sou', '1255': 'ta', '1257': 'taie', '1272': 'ten', '1281': 'tie', '1423': 'am', '1861': 'lettre',
 '1886': 'mais', '1897': 'mal', '2053': 'Prince', '2080': 'qui', '3085': 'tant', '4005': 'tout', '4045': 'une', '4075': "j'ay",
 '4081': "j'avois", '4159': 'avoir', 'b12': "l'Empereur", 'b57': 'le comte Harrach', 'e32': 'notre Serme maitre',
 '1473': 'autrefois', '1473=': 'fois', '4080': 'ils ont', '4080=': 'ont', '4077=': 'a', '4083=': 'avoit', '4125=': 'auroit',
 '534_': 'es', '1828': 'inter', '64': 'ab'}
NUL = {'25': 'sûr', '26': 'sûr', '27': 'sûr', '28': 'sûr', '60': 'probable', '61': 'sûr', '63': 'sûr', '39': 'probable'}
P = {'4083': ('il avoit', 'the word "avoit" with two strokes under the first figure'),
     '4125': ('il auroit', 'the word "auroit" with two strokes under the first figure'),
     '4170=': ('est', 'same rule; K6 gives est'),
     '1858': ('lettre', 'written above: "le"; the sentence is "conformité de la … de V. Ex"')}


def serie(g):
    n = g.rstrip('=_')
    if not n.isdigit():
        return 'préfixe ' + n[0]
    n = int(n)
    for a, b in ((49, '10-49'), (99, '50-99'), (1399, '100-1399'), (1999, '1400-1999'), (2099, '2000-2099'), (3099, '3000-3099'), (4999, '4000-4999')):
        if n <= a:
            return b
    return '5000-7999'


rows = [r for r in csv.reader(open(sys.argv[1], encoding='utf-8'), delimiter='\t')]
head, body = rows[0], {r[0]: r for r in rows[1:] if len(r) >= 5}
new = chg = 0
for g, v in list(G.items()):
    old = body.get(g)
    new += old is None
    chg += old is not None and old[1] != v
    body[g] = [g, v, serie(g), 'G245', 'sûr', 'written above the number, Wien 245 image 253' + (f'; before: {old[1]} ({old[4]})' if old else ''), '']
for g, c in NUL.items():
    old = body.get(g)
    body[g] = [g, '(nulle)', serie(g), 'G245', c, 'underlined and left without a word, Wien 245 image 253' + (f'; before: {old[1]} ({old[4]})' if old else ''), '']
for g, (v, why) in P.items():
    body[g] = [g, v, serie(g), 'G245', 'probable', why, '']
if os.path.exists(sys.argv[2]):
    sys.exit('exists')
w = csv.writer(open(sys.argv[2], 'w', encoding='utf-8', newline=''), delimiter='\t', lineterminator='\n')
w.writerow(head)
w.writerows(body.values())
print('entries', len(body), 'new from glosses', new, 'changed', chg)
