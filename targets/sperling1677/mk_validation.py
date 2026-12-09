"""Write validation.tsv (token TAB reading) from key.tsv and the three transcriptions, for docs/_validate.py.
Nulls read '-', word codes their value, letters their letter. Run from the repository root:
python targets/sperling1677/mk_validation.py"""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    c, v, kind, _ = l.rstrip('\n').split('\t')
    K[c] = '-' if kind == 'null' else v.lower()
out = ['# model: sv-modern', '# source: transcription_5665.txt, transcription_5666.txt, transcription_5704.txt with key.tsv',
       '# note: nulls -, codes as their word, I = och; stray letters and struck groups left out']
for f in ('transcription_5665.txt', 'transcription_5666.txt', 'transcription_5704.txt'):
    for l in open(H / f, encoding='utf-8'):
        if l.startswith('#'): continue
        c = re.sub(r'\[[A-Z]+:[^\]]*\]', ' ', l.split('\t', 1)[1])
        for t in c.split():
            if t in K: out.append(f'{t}\t{K[t]}')
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
