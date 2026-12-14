"""Write validation.tsv (token TAB reading) from key.tsv and the three transcriptions, for docs/_validate.py.
Letters and letter groups as the key gives them. Run from the repository root:
python targets/sperling1678/mk_validation.py"""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    c, v, kind, _ = l.rstrip('\n').split('\t')
    K[c] = v.lower()
out = ['# model: sv-modern', '# source: transcription_5519.txt, transcription_5517.txt, transcription_5518.txt with key.tsv',
       '# note: letters and letter groups as the key gives them; codes 189, 207 and the figure 2000 left out']
for f in ('transcription_5519.txt', 'transcription_5517.txt', 'transcription_5518.txt'):
    for l in open(H / f, encoding='utf-8'):
        if l.startswith('#'): continue
        c = re.sub(r'\[[A-Z]+:[^\]]*\]', ' ', l.split('\t', 1)[1])
        for t in c.split():
            if t in K: out.append(f'{t}\t{K[t]}')
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
