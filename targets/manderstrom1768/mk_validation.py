"""Write validation.tsv (token TAB reading) from key.tsv and transcription.txt for docs/_validate.py.
Separators read '-'; 507 takes the value the gloss shows (nn); 818 keeps its key value re; diacritics as the overmark gives.
Run from the repository root: python targets/manderstrom1768/mk_validation.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    c, v = l.rstrip('\n').split('\t')[:2]
    K[c] = v
K['507'] = 'nn'
DIA = {'817°': 'rå', '708¨': 'nä', '626¨': 'lö', '909¨': 'vä'}
out = ['# model: sv-modern', '# source: transcription.txt with key.tsv', '# note: separators -, person codes 121 C. and 125 B.H. read as c and bh']
for l in open(H / 'transcription.txt', encoding='utf-8'):
    if l.startswith('#'): continue
    for t in l.rstrip('\n').split('\t')[1].split():
        if t in ('000', '0x0', 'x0x', 'xxx'): out.append(f'{t}\t-')
        elif t in DIA: out.append(f'{t[:3]}\t{DIA[t]}')
        elif t.isdigit(): out.append(f'{t}\t{K[t].lower().replace(".", "").replace("*", "")}')
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
