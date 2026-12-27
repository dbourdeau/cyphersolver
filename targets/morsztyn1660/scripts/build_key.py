#!/usr/bin/env python3
"""Build key/key.tsv for R7517 from the period glosses (transcription/glosses.tsv) and the order of the table.
Nothing is taken from any earlier key file. Run from the folder: python3 scripts/build_key.py"""
import os, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = 'a ą b c d e ę f g h i k l m n o p q r s t u w x y z'.split()
gl = collections.defaultdict(set)
for l in open(f'{H}/transcription/glosses.tsv', encoding='utf8'):
    if l.strip() and l[0] != '#':
        run, n, v = l.rstrip('\n').split('\t'); gl[n].add(v)
plain = {int(n): v.pop() for n, v in gl.items() if n.isdigit()}
fixed = {(n - 22) % 26: v for n, v in plain.items()}
rows = []
for n in range(22):
    rows.append((f'{n:02d}', '(null)', 'rule: 00-21 stand outside the three alphabets; the ones used (02 07 09 12 13 15 18 20 21) fall between words and give no letter'))
for n in range(22, 100):
    r = (n - 22) % 26; v = A[r]
    if n in plain: b = 'gloss' if plain[n] == v else f'gloss (written {plain[n]} for {v})'
    elif r in fixed: b = f'period: {v} glossed at ' + '/'.join(str(m) for m in sorted(plain) if (m - 22) % 26 == r)
    else: b = 'order alone (alphabet between glossed letters)'
    rows.append((f'{n:02d}', v, b))
SYL = [('"06', 'bo', 'gloss'), ('"07', 'bu', 'gloss'), ('"22', 'ci', 'order: co "23 glossed, c+i o u'),
       ('"23', 'co', 'gloss (half hidden)'), ('"24', 'cu', 'order: co "23 glossed, c+i o u'), ('"32', 'di', 'gloss'),
       ('"42', 'ko', 'order, loose (k+ vowels between di "32 and li "54), and context: przeciwko'),
       ('"47', 'kro', 'order, loose (kra kre kri kro after ko ku), and context: krola'),
       ('"52', 'la', 'order: li "54 and lu "56 glossed (la le li lo lu)'), ('"54', 'li', 'gloss'), ('"56', 'lu', 'gloss'),
       ('"57', 'ma', 'gloss'), ('"59', 'mi', 'gloss'), ('"61', 'mu', 'gloss'), ('"70', 'ni', 'gloss (also stands for nie)'),
       ('"71', 'no', 'order: ni "70 and nu "72 glossed'), ('"72', 'nu', 'gloss'), ('"79', 'pa', 'gloss'),
       ('"82', 'po', 'order: pa "79 glossed (pa pe pi po pu)'), ('"90', 'prze', 'gloss'),
       ('"96', 're', 'order, loose (r+ vowels after prze "90), and context: dissimulare'),
       ('-07', 'se', 'order: si -08 glossed'), ('-08', 'si', 'gloss'),
       ('-16', 'sobie', 'order, loose (between the s- and t- syllables), and context in two places: po sobie krola, sobie gwaltu'),
       ('-19', 'ta', 'order: to -22 and tu -23 glossed (ta te ti to tu)'),
       ('-20', 'te', 'order (ta te ti to tu); the glossator wrote ti here: against the gloss'),
       ('-21', 'ti', 'order: to -22 and tu -23 glossed'), ('-22', 'to', 'gloss'), ('-23', 'tu', 'gloss'),
       ('-36', 'wa', 'gloss (doubtful)'), ('-38', 'wie', 'gloss'), ('-48', 'za', 'gloss')]
rows += SYL
for p in ['o15', 'o21', 'o24', 'o37', 'o45', 'o84', 'o85', '-63', '-64', '-76', '-77']:
    rows.append((p, '', 'person (circle, or bar from 63 up); not read'))
rows.append(('o25', '', 'person; glossed "Królową" at run 2.7, but run 1.1 makes it masculine ("Powiadał mi °25, że go przestrzegał"): doubtful, counted as unread'))
with open(f'{H}/key/key.tsv', 'w', encoding='utf8') as f:
    f.write('number\tvalue\tbasis\n'); [f.write('\t'.join(r) + '\n') for r in rows]
print(len(rows), 'rows written to key/key.tsv')
