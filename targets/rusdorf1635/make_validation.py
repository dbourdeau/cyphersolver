"""validation.tsv: every spelled-out number of the frozen files with the frozen letter key ('-' null, '?' not in the key)."""
import re, pathlib
H = pathlib.Path(__file__).parent; F = H / 'verification/frozen'
L = {int(l.split('\t')[0]): l.split('\t')[1] for l in open(F / 'cle-lettres.tsv', encoding='utf-8') if l[0] != '#'}
t = re.sub(r'\n@v0451 f\.222\n', '', open(F / 'transcription-travail.txt', encoding='utf-8').read()) + open(F / 'copie-A.txt', encoding='utf-8').read()
o = ['# model: fr-1600-letters', '# source: verification/frozen/transcription-travail.txt and copie-A.txt with cle-lettres.tsv',
     '# note: views 445-507 are the text the key was made from; French, Latin and a little German; codes left out']
for m in re.findall(r'\{([\d.]+)\}', t):
    g = [int(x) for x in m.split('.') if x]
    if g and g[0] < 100: o += [f'{x}\t{L.get(x, "?")}' for x in g] + ['|\t?']
(H / 'validation.tsv').write_text('\n'.join(o) + '\n', encoding='utf-8')
