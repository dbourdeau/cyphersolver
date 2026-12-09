"""Write validation.tsv (token TAB reading) from key.tsv and the two transcriptions, for docs/_validate.py.
Nulls read '-', nomenclator codes their value, letters their letter. Run from the repository root:
python targets/fersen1677/mk_validation.py"""
import re, pathlib
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key.tsv', encoding='utf-8'):
    if l.startswith('#'): continue
    c, v, kind, _ = l.rstrip('\n').split('\t')
    K[c] = '-' if kind == 'null' else v.lower().replace('ß', 'ss')
out = ['# model: de-modern', '# source: transcription_5786.txt, transcription_5787.txt with key.tsv', '# note: nulls -, codes as their word']
for f in ('transcription_5786.txt', 'transcription_5787.txt'):
    for l in open(H / f, encoding='utf-8'):
        if l.startswith('#'): continue
        c = re.sub(r'\[PLAIN:[^\]]*\]', ' ', l.split('\t', 1)[1])
        for t in c.split():
            if t.isdigit(): out.append(f'{t}\t{K.get(str(int(t)), "?")}')
(H / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
