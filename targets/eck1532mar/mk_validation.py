"""Build validation.tsv for docs/_validate.py: each sign of transcription.txt with the value key.tsv gives it, as the
reading uses it. A sign inside a word that reading.md marks ([..] or [abc]) is '?', so the test sees only words the
reading takes as the key gives them; the null is '-'. Cipher words and reading words are aligned one to one per line."""
import os, re, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('rp', os.path.join(H, 'replay.py')); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
R = rp.reading()
out = ['# model: de-1500s', '# source: transcription.txt + key.tsv, words marked in reading.md left out; mk_validation.py',
       '# note: letters A (f.21r-22r) and B (f.20r-20v) of Eck\'s second key']
for lab, words in rp.mechanical():
    rw = R[lab].split()
    assert len(rw) == len(words), lab
    for w, r in zip(words, rw):
        for u, v in w:
            out.append(f"{u}\t{'?' if ('[' in r or v is None) else ('-' if v == '' else v)}")
open(os.path.join(H, 'validation.tsv'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(out) - 3, 'tokens')
