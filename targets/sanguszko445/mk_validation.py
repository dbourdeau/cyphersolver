"""Write validation.tsv (pairs file for docs/_validate.py) from transcription.tsv and key.tsv: one pair per line,
its key value, '-' for a null; stray digits in parentheses and clear words are left out. Run: python -I mk_validation.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
key = {}
for row in open(os.path.join(HERE, 'key.tsv'), encoding='utf8').read().splitlines()[1:]:
    p, v = row.split('\t')[:2]
    key[p] = '-' if v == 'null' else v
out = ['# model: pl-1790', '# source: transcription.tsv (annotated), key.tsv',
       "# note: Jakub Frackiewicz's key (issue #2710) applied unchanged; pairs across line ends; clear words and stray digits left out."]
pend = ''
for row in open(os.path.join(HERE, 'transcription.tsv'), encoding='utf8').read().splitlines()[1:]:
    ann = row.split('\t')[2]
    for tok in re.findall(r'\{[^}]*\}|\(\d\)|\[\d\]|\d', ann):
        if tok[0] in '{(':
            continue
        pend += tok.strip('[]')
        if len(pend) == 2:
            out.append(f'{pend}\t{key.get(pend, "?")}')
            pend = ''
open(os.path.join(HERE, 'validation.tsv'), 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
print(len(out) - 3, 'pairs')
