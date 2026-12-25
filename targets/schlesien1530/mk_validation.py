"""Write validation.tsv for docs/_validate.py: one cipher letter per line with the value key.tsv gives it, from the
cipher words of text.txt in text order; letters of words left as holes in reading.md are written unread ('?').
Run from the repository root: python targets/schlesien1530/mk_validation.py"""
import os, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('d', os.path.join(HERE, 'decode.py')); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
K = d.key()
HOLES = {'gcb3', 'acwo98gaci', 'ig8', 'kgoct', 'zyyzeal', '7cn3', 'g3', 'fct', 'oy7gacng3', 'gacc3', 'wqt3', 'actnct'}
out = ['# model: de-1500s', '# source: text.txt (cipher words) + key.tsv', '# note: letters of the cipher words left as holes in reading.md are unread']
for lab, toks in d.lines():
    for k, v in toks:
        if k != 'c':
            continue
        hole = v in HOLES or any(ch not in K for ch in v)
        for ch in v:
            out.append(f"{ch}\t{'?' if hole or ch not in K else K[ch]}")
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 3, 'pairs')
